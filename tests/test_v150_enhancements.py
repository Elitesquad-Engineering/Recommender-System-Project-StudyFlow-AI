"""v1.5 release QA. Tests use temporary SQLite; no real user data touched."""
import pytest
from fastapi.testclient import TestClient
from backend import db
from backend.main import app

@pytest.fixture
def client(tmp_path,monkeypatch):
    monkeypatch.setattr(db,'DB_PATH',tmp_path/'test_release.db')
    with TestClient(app) as c: yield c

def account(c,name):
    x=c.post('/api/auth/register',json={'email':f'{name}@example.com','password':'StrongPassword123!','name':name})
    assert x.status_code==200,x.text
    return {'Authorization':'Bearer '+x.json()['access_token']}

def add_subject(c,h,code='DM'):
    x=c.post('/api/subjects',headers=h,json={'name':'Data Mining' if code=='DM' else 'Recommender Systems','code':code})
    assert x.status_code==200,x.text
    return x.json()['id']

def upload(c,h,subject,title,text):
    result=c.post('/api/documents/upload',headers=h,data={'subject_id':subject,'document_type':'lecture'},files={'file':(title,text.encode(),'text/markdown')})
    assert result.status_code==200,result.text
    return result.json()

def test_dbscan_does_not_cite_unrelated_rag_or_generic_match(client):
    h=account(client,'student1');sid=add_subject(client,h,code='RS')
    upload(client,h,sid,'RAG.md','# RAG\nRAG retrieves knowledge and combines it with generated answers.\nSearch uses document context to find relevant passages.')
    for q in ['DBSCAN','What is DBSCAN?','Do you have any document related to DBSCAN?']:
        res=client.post('/api/tutor/ask',headers=h,json={'subject_id':sid,'message':q})
        assert res.status_code==200,res.text
        assert res.json()['citations']==[]
        assert res.json()['mode']=='no_source'
    correct=client.post('/api/tutor/ask',headers=h,json={'subject_id':sid,'message':'Explain RAG'})
    assert correct.json()['mode']=='retrieval'
    assert correct.json()['citations']

def test_selected_subject_owner_and_synonym_match(client):
    owner=account(client,'own');other=account(client,'other')
    dm=add_subject(client,owner,'DM');rs=add_subject(client,owner,'RS')
    upload(client,owner,dm,'density.md','# DBSCAN\nDBSCAN is a density based clustering algorithm. It discovers clusters with noisy points.\nEpsilon controls radius.')
    upload(client,owner,rs,'rag.md','# RAG\nRAG uses retrieval to ground answers.\nThis topic is about retrieval augmented generation.')
    q=client.post('/api/tutor/ask',headers=owner,json={'subject_id':dm,'message':'Explain density-based clustering'})
    assert q.status_code==200 and q.json()['citations']
    bad=client.post('/api/tutor/ask',headers=owner,json={'subject_id':rs,'message':'DBSCAN'})
    assert bad.json()['mode']=='no_source'
    denied=client.post('/api/tutor/ask',headers=other,json={'subject_id':dm,'message':'DBSCAN'})
    assert denied.status_code==404

def test_evidence_owner_scoping_and_no_original_citation_replacement(client):
    h=account(client,'review');other=account(client,'outsider');sid=add_subject(client,h)
    topics=[('DBSCAN','DBSCAN finds dense clusters of data.'),('Apriori','Apriori finds frequent itemsets.'),('PCA','PCA reduces features.'),('K-Means','K Means groups data.')]
    for name,desc in topics:
        assert client.post(f'/api/subjects/{sid}/topics',headers=h,json={'name':name,'description':desc+' Important details of this algorithm support clear academic explanations.'}).status_code==200
    upload(client,h,sid,'lecture.md','# DBSCAN\nDBSCAN is a density based clustering algorithm.\n# Apriori\nApriori uses support, confidence and lift in frequent-pattern mining.')
    started=client.post('/api/quiz/start',headers=h,json={'subject_id':sid,'count':1,'format':'single_choice'}).json()
    aid=started['attempt_id']
    assert client.get(f'/api/quiz/attempts/{aid}/evidence',headers=h).status_code==403
    assert client.post(f'/api/quiz/attempts/{aid}/submit',headers=h,json={'answers':{}}).status_code==200
    res=client.get(f'/api/quiz/attempts/{aid}/evidence',headers=h)
    assert res.status_code==200,res.text
    assert len(res.json()['evidence'])==1
    assert res.json()['evidence'][0]['verification']=='suggested_reading_not_fact_checked'
    assert client.get(f'/api/quiz/attempts/{aid}/evidence',headers=other).status_code==404
    # The historical citation in the saved attempt remains unchanged.
    review=client.get(f'/api/quiz/attempts/{aid}',headers=h).json()
    assert review['questions'][0]['id']==started['questions'][0]['id']

def test_interactive_algorithms_change_real_computation(client):
    h=account(client,'lab')
    specs=client.get('/api/lab/interactive/specs',headers=h)
    assert specs.status_code==200
    assert all(x in specs.json() for x in ['Apriori','K-Means','DBSCAN','TF-IDF','Hybrid','Next Best Action'])
    def run(name,params):
        r=client.post('/api/lab/interactive/run',headers=h,json={'algorithm':name,'params':params})
        assert r.status_code==200,r.text
        return r.json()
    a=run('K-Means',{'k':2});b=run('K-Means',{'k':5})
    assert a['metrics']['clusters']==2 and b['metrics']['clusters']==5
    assert a['metrics']['inertia']!=b['metrics']['inertia']
    a=run('Apriori',{'min_support':0.075});b=run('Apriori',{'min_support':0.3})
    assert a['metrics']['transactions']==461
    assert b['metrics']['rules']<=a['metrics']['rules']
    a=run('Next Best Action',{'available_minutes':0});b=run('Next Best Action',{'available_minutes':45})
    assert a['metrics']['scheduled_minutes']==0 and b['metrics']['scheduled_minutes']==45
    assert all('source' in a for a in [run('Hybrid',{}),run('TF-IDF',{})])
    assert client.post('/api/lab/interactive/run',headers=h,json={'algorithm':'K-Means','params':{'k':999}}).status_code==422

def test_lab_tutor_context_fallback_and_api_auth(client):
    h=account(client,'tutor')
    inp={'algorithm':'Apriori','question':'Why does the rule count change?','params':{'min_support':0.075}}
    r=client.post('/api/lab/context-tutor',headers=h,json=inp)
    assert r.status_code==200,r.text
    assert 'Current experiment:' in r.json()['answer']
    assert r.json()['origin']=='local_deterministic_context'
    assert 'Offline' in r.json()['retrieval_status']
    assert client.post('/api/lab/context-tutor',json=inp).status_code==401

def test_lab_tutor_preserves_selected_real_dataset_context(client):
    h=account(client,'dataset_tutor')
    payload={'algorithm':'EDA','dataset':'oulad','question':'Explain the current OULAD experiment','params':{'feature_index':1}}
    r=client.post('/api/lab/context-tutor',headers=h,json=payload)
    assert r.status_code==200,r.text
    assert r.json()['dataset']=='oulad'
    assert 'Real historical OULAD' in r.json()['dataset_source']
    assert 'Dataset: Real historical OULAD' in r.json()['answer']
    bad=client.post('/api/lab/context-tutor',headers=h,json={**payload,'algorithm':'Collaborative SVD','dataset':'coursera'})
    assert bad.status_code==422

def test_apriori_real_transaction_denominator(client):
    h=account(client,'patterns')
    r=client.get('/api/lab/experiment?category=dm&algorithm=Apriori',headers=h)
    assert r.status_code==200,r.text
    values=r.json()
    assert values['transactions']==461 and values['unique_students']==48
    assert len(values['transaction_preview'])==5
    assert values['min_support']==0.075

def test_plan_explains_zero_remaining_capacity(client):
    h=account(client,'scheduler');sid=add_subject(client,h)
    task=client.post('/api/planner/tasks',headers=h,json={'subject_id':sid,'title':'Important overdue assessment','task_type':'assignment','planned_minutes':60})
    assert task.status_code==200
    days={str(i):0 for i in range(7)}
    assert client.put('/api/planner/availability',headers=h,json={'days':days}).status_code==200
    r=client.get('/api/planner/plan?subject_id='+sid,headers=h)
    assert r.status_code==200
    assert not r.json()['suggestions']
    assert 'capacity' in r.json()['explanation'].lower()
    assert len(client.get('/api/planner/tasks?subject_id='+sid,headers=h).json())==1


def test_real_historical_dataset_provenance_and_no_fake_collaborative(client):
    h=account(client,'datasets')
    oulad=client.post('/api/lab/interactive/run',headers=h,json={'algorithm':'EDA','dataset':'oulad','params':{'feature_index':1}})
    assert oulad.status_code==200,oulad.text
    assert oulad.json()['records']==1500
    assert 'Real historical OULAD' in oulad.json()['source']
    rf=client.post('/api/lab/interactive/run',headers=h,json={'algorithm':'Random Forest','dataset':'oulad','params':{'n_estimators':10}})
    assert rf.status_code==200,rf.text
    assert 0<=rf.json()['metrics']['holdout_f1']<=1
    coursera=client.post('/api/lab/interactive/run',headers=h,json={'algorithm':'TF-IDF','dataset':'coursera','params':{'top_k':3}})
    assert coursera.status_code==200,coursera.text
    assert 'Real Coursera' in coursera.json()['source']
    assert len(coursera.json()['rows'])==3
    disallowed=client.post('/api/lab/interactive/run',headers=h,json={'algorithm':'Collaborative SVD','dataset':'coursera'})
    assert disallowed.status_code==422

def test_planner_partial_blocks_do_not_overallocate(client):
    h=account(client,'partload');sid=add_subject(client,h)
    task=client.post('/api/planner/tasks',headers=h,json={'subject_id':sid,'title':'Long overdue revision','planned_minutes':120})
    assert task.status_code==200
    from datetime import datetime
    from zoneinfo import ZoneInfo
    weekday=datetime.now(ZoneInfo('America/Los_Angeles')).weekday()
    assert client.put('/api/planner/availability',headers=h,json={'days':{str(weekday):15}}).status_code==200
    plan=client.get('/api/planner/plan?subject_id='+sid,headers=h).json()
    assert sum(x['recommended_block_minutes'] for x in plan['suggestions'])<=plan['remaining_capacity_minutes']
    assert plan['suggestions'][0]['is_partial_block']
    assert plan['suggestions'][0]['recommended_block_minutes']<=15
    assert client.get('/api/planner/tasks?subject_id='+sid,headers=h).json()[0]['status']!='completed'
