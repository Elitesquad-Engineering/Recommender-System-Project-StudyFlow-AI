"""Real, bounded computations for the classroom Algorithm Lab.
Experiments use explicitly labeled synthetic or historical data, never mutating live student records.
"""
from __future__ import annotations
import math, time
from collections import Counter
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA, TruncatedSVD
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.metrics import silhouette_score, f1_score, accuracy_score, confusion_matrix, mean_squared_error
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .seed import table

SPECS={
 'EDA':{'category':'dm','controls':{'feature_index':(0,0,5,1),'bins':(8,4,20,1)},'intro':'Explores distributions, missing values and numeric features without fitting a prediction model.'},
 'Preprocessing':{'category':'dm','controls':{'impute_with_mean':(0,0,1,1),'standardize':(1,0,1,1)},'intro':'Cleans missing numeric values and optionally standardizes numerical columns.'},
 'K-Means':{'category':'dm','controls':{'k':(3,2,8,1)},'intro':'Groups students by similarity in aggregated learning activity.'},
 'DBSCAN':{'category':'dm','controls':{'eps':(.7,.15,2.5,.05),'min_samples':(4,2,10,1)},'intro':'Finds dense groups and marks isolated points as noise.'},
 'PCA':{'category':'dm','controls':{'n_components':(2,1,6,1)},'intro':'Compresses correlated numeric features while retaining variance.'},
 'Isolation Forest':{'category':'dm','controls':{'contamination':(.1,.02,.3,.02)},'intro':'Identifies unusual student activity patterns in synthetic data.'},
 'Random Forest':{'category':'dm','controls':{'n_estimators':(80,10,200,10),'max_depth':(5,2,15,1)},'intro':'Uses multiple decision trees to predict a synthetic academic-risk proxy.'},
 'Logistic Regression':{'category':'dm','controls':{'C':(1,.1,5,.1)},'intro':'Fits a linear classifier to an academic-risk proxy.'},
 'Apriori':{'category':'dm','controls':{'min_support':(.075,.02,.4,.005),'min_confidence':(.3,.1,.9,.05),'min_lift':(1,.5,3,.1)},'intro':'Finds activity pairs or sets that co-occur frequently.'},
 'TF-IDF':{'category':'rs','controls':{'ngram_max':(2,1,2,1),'top_k':(5,1,10,1)},'intro':'Represents documents by the importance of their words.'},
 'Cosine Similarity':{'category':'rs','controls':{'top_k':(5,1,10,1)},'intro':'Ranks content by the angle between query and document vectors.'},
 'Content-Based':{'category':'rs','controls':{'top_k':(5,1,10,1)},'intro':'Ranks relevant resources by their content descriptions.'},
 'Collaborative SVD':{'category':'rs','controls':{'factors':(6,2,15,1),'top_k':(5,1,10,1)},'intro':'Uses a low-rank factorization of synthetic user-resource interactions.'},
 'Hybrid':{'category':'rs','controls':{'content_weight':(.5,0,1,.05),'collaborative_weight':(.28,0,1,.05),'top_k':(5,1,10,1)},'intro':'Blends content, collaborative and popularity ranking signals.'},
 'Next Best Action':{'category':'rs','controls':{'available_minutes':(45,0,240,5),'urgency_weight':(3,1,6,1),'weakness_weight':(2,0,6,1)},'intro':'Explainably ranks fictional study tasks within an available-time budget.'},
}

def spec_list():return SPECS

def parsed_params(name,raw):
    if name not in SPECS:raise ValueError('Unsupported interactive algorithm')
    out={}
    for key,(default,lo,hi,step) in SPECS[name]['controls'].items():
        try:value=float(raw.get(key,default))
        except (TypeError,ValueError):raise ValueError(f'{key} must be a number')
        if not math.isfinite(value) or not lo<=value<=hi:raise ValueError(f'{key} must be between {lo} and {hi}')
        out[key]=int(round(value)) if isinstance(default,int) else round(value,5)
    return out


def experiment(name,raw,dm,rec,dataset='synthetic'):
    if dataset not in {'synthetic','oulad','coursera'}:raise ValueError('Unknown dataset')
    if dataset=='oulad' and SPECS[name]['category']!='dm':raise ValueError('OULAD sample is available for Data Mining experiments only')
    if dataset=='oulad' and name=='Apriori':raise ValueError('Apriori requires student-week baskets. The OULAD studentInfo sample does not contain weekly transactions.')
    if dataset=='coursera' and name not in {'TF-IDF','Cosine Similarity','Content-Based'}:
        raise ValueError('Coursera contains item metadata only. It cannot train a collaborative or hybrid user-item model or a Data Mining lab.')
    start=time.perf_counter();p=parsed_params(name,raw)
    result={'algorithm':name,'params':p,'source':'Synthetic StudyFlow demo data - 48 fictional students','seed':42,
      'warning':'Educational experiment only; not a model fitted on real student learning outcomes.',
      'metrics':{},'rows':[],'points':[],'dataset_preview':[],
      'explanation':SPECS[name]['intro'],'feature_names':[]}
    if SPECS[name]['category']=='dm':
        if dataset=='oulad':
            from .db import ROOT
            frame=pd.read_csv(ROOT/'academic'/'data'/'OULAD_studentInfo_1500_sample.csv')
            # Course context is known before the final outcome. No outcome fields or
            # protected demographics are inputs to the predictive model.
            values=pd.DataFrame({'num_of_prev_attempts':pd.to_numeric(frame.num_of_prev_attempts,errors='coerce'),
                                 'studied_credits':pd.to_numeric(frame.studied_credits,errors='coerce'),
                                 'presentation_year':pd.to_numeric(frame.code_presentation.str[:4],errors='coerce')})
            modules=pd.get_dummies(frame.code_module,prefix='module',dtype=float)
            df=pd.concat([values,modules],axis=1)
            df['at_risk']=frame.final_result.isin(['Fail','Withdrawn']).astype(int)
            df['student_id']=['OULAD enrollment '+str(i+1) for i in range(len(df))]
            features=list(values.columns)+list(modules.columns)
            result['source']='Real historical OULAD studentInfo sample (1500 course enrolments) - not current student data'
            result['warning']='Historical OULAD labels and metadata only. No live StudyFlow prediction and no protected demographic features used.'
        else:
            df=dm['features'].copy()
            features=['total_clicks','active_days','activity_events','early_assessment_score','activity_diversity','weekly_click_std','weekly_click_trend','clicks_per_active_day']
            features=[f for f in features if f in df]
        X=df[features].apply(pd.to_numeric,errors='coerce').fillna(df[features].median(numeric_only=True)).fillna(0)
        result['feature_names']=features
        result['dataset_preview']=df[['student_id']+features[:4]].head(5).replace({np.nan:None}).to_dict('records')
        result['records']=len(df)
        scaled=StandardScaler().fit_transform(X)
        if name=='EDA':
            feature=features[min(p['feature_index'],len(features)-1)]
            column=pd.to_numeric(df[feature],errors='coerce')
            counts,edges=np.histogram(column.dropna(),bins=p['bins'])
            result['metrics']={'records':len(df),'numeric_features':len(features),'missing_selected_feature':int(column.isna().sum()),'mean':round(float(column.mean()),3)}
            result['rows']=[{'range':f'{a:.2f} to {b:.2f}','count':int(c)} for a,b,c in zip(edges[:-1],edges[1:],counts)]
            result['explanation']+=f' Distribution for {feature} using {p["bins"]} bins, based on actual input values.'
        elif name=='Preprocessing':
            raw_numeric=df[features].apply(pd.to_numeric,errors='coerce')
            missing=int(raw_numeric.isna().sum().sum())
            strategy='mean' if p['impute_with_mean'] else 'median'
            computed=raw_numeric.fillna(raw_numeric.mean() if strategy=='mean' else raw_numeric.median()).fillna(0)
            if p['standardize']:
                computed=pd.DataFrame(StandardScaler().fit_transform(computed),columns=features)
            result['metrics']={'missing_before':missing,'missing_after':int(computed.isna().sum().sum()),'transformed_features':len(features)}
            result['rows']=computed[features[:5]].head(8).round(4).to_dict('records')
            result['explanation']+=f' Missing values replaced with the {strategy}; standardization {"enabled" if p["standardize"] else "disabled"}.'
        elif name=='K-Means':
            km=KMeans(n_clusters=p['k'],random_state=42,n_init=10).fit(scaled)
            result['metrics']={'clusters':p['k'],'inertia':round(float(km.inertia_),3),'silhouette':round(float(silhouette_score(scaled,km.labels_)),4)}
            result['points']=[{'x':round(float(a),3),'y':round(float(b),3),'cluster':int(k)} for (a,b),k in zip(PCA(2).fit_transform(scaled),km.labels_)]
            result['explanation']+=f" K={p['k']} gives {p['k']} clusters; inertia measures within-group distances."
        elif name=='DBSCAN':
            labels=DBSCAN(eps=p['eps'],min_samples=p['min_samples']).fit_predict(scaled)
            mask=labels!=-1;num=len(set(labels))-(1 if -1 in labels else 0)
            result['metrics']={'clusters':num,'noise_points':int((~mask).sum()),'silhouette':round(float(silhouette_score(scaled[mask],labels[mask])),4) if len(set(labels[mask]))>1 and sum(mask)>len(set(labels[mask])) else None}
            result['points']=[{'x':round(float(a),3),'y':round(float(b),3),'cluster':int(k)} for (a,b),k in zip(PCA(2).fit_transform(scaled),labels)]
            result['explanation']+=' A noise label (-1) means the point did not join a dense group.'
        elif name=='PCA':
            model=PCA(n_components=p['n_components'],random_state=42).fit(scaled)
            result['metrics']={'components':p['n_components'],'total_variance_pct':round(float(model.explained_variance_ratio_.sum()*100),2)}
            result['rows']=[{'component':i+1,'variance_pct':round(float(v*100),2)} for i,v in enumerate(model.explained_variance_ratio_)]
        elif name=='Isolation Forest':
            model=IsolationForest(contamination=p['contamination'],n_estimators=90,random_state=42)
            pred=model.fit_predict(X)
            result['metrics']={'anomalies':int(sum(pred==-1)),'total_students':len(df)}
            result['rows']=[{'student_id':s,'anomaly':bool(label==-1)} for s,label in zip(df['student_id'],pred)][:24]
        elif name in ('Random Forest','Logistic Regression'):
            y=df['at_risk'].astype(int)
            idx_train,idx_test=train_test_split(np.arange(len(df)),test_size=.25,random_state=42,stratify=y)
            clf=RandomForestClassifier(n_estimators=p['n_estimators'],max_depth=p['max_depth'],min_samples_leaf=2,random_state=42) if name=='Random Forest' else LogisticRegression(C=p['C'],max_iter=900,random_state=42)
            model=make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),clf)
            # Synthetic target was derived from quiz scores. Remove that proxy feature
            # to prevent a trivial target-leakage demonstration.
            x_clf=X.drop(columns=['early_assessment_score'],errors='ignore')
            model.fit(x_clf.iloc[idx_train],y.iloc[idx_train]); pred=model.predict(x_clf.iloc[idx_test])
            result['metrics']={'holdout_accuracy':round(float(accuracy_score(y.iloc[idx_test],pred)),3),'holdout_f1':round(float(f1_score(y.iloc[idx_test],pred,zero_division=0)),3),'test_records':len(idx_test)}
            result['rows']=[{'actual':int(a),'predicted':int(b)} for a,b in zip(y.iloc[idx_test],pred)]
            result['explanation']+=' We evaluate on a separate held-out student split. Target is a synthetic proxy, not real academic risk.'
        elif name=='Apriori':
            from .legacy_research_adapter import student_week_events
            from . import db
            from studyflow.mining import activity_rules
            events=student_week_events()
            txn=events.groupby(['student_id','week'])['activity_type'].agg(lambda v:set(v))
            rules=activity_rules(events,min_support=p['min_support'])
            rules=rules[(rules.confidence>=p['min_confidence'])&(rules.lift>=p['min_lift'])]
            result['metrics']={'students':len(set(events.student_id)),'transactions':len(txn),'rules':len(rules),'minimum_support':p['min_support']}
            result['records']=len(txn)
            result['dataset_preview']=[{'student_id':s,'week':int(w),'items':', '.join(sorted(items))} for (s,w),items in txn.head(5).items()]
            result['rows']=rules.head(20).to_dict('records')
            result['explanation']+=f" Support divides matching student-week baskets by all {len(txn)} baskets; the data contains repeated weeks per student."
    else:
        if dataset=='coursera':
            from .db import ROOT
            catalog=pd.read_csv(ROOT/'academic'/'data'/'Coursera.csv').head(500).fillna('')
            resources=pd.DataFrame({'title':catalog['Course Name'], 'description':catalog['Course Description'],
                'topics':catalog['Skills'], 'level':catalog['Difficulty Level']})
            result['source']='Real Coursera public course metadata sample (first 500 rows; no user-item interactions)'
            result['warning']='Coursera metadata gives content features only; no cross-dataset student identities or collaborative labels.'
        else:
            resources=rec.resources.copy()
        result['records']=len(resources)
        result['dataset_preview']=resources[['title','description','topics']].head(5).fillna('').to_dict('records')
        result['feature_names']=['title','description','topics','level']
        goal='data mining Apriori clustering and learning'
        if name in ('TF-IDF','Cosine Similarity'):
            docs=resources[['title','description','topics','level']].fillna('').astype(str).agg(' '.join,axis=1).tolist()
            vec=TfidfVectorizer(stop_words='english',ngram_range=(1,p.get('ngram_max',2)))
            mat=vec.fit_transform(docs+[goal]);scores=cosine_similarity(mat[:-1],mat[-1:]).ravel()
            order=np.argsort(scores)[::-1][:p['top_k']]
            result['metrics']={'vocabulary_terms':len(vec.vocabulary_),'resources':len(docs),'best_cosine':round(float(max(scores)),4)}
            result['rows']=[{'title':resources.iloc[i].title,'similarity':round(float(scores[i]),4)} for i in order]
            result['explanation']+=' Cosine similarity is a relevance measure, not a probability of factual correctness.'
        elif name=='Collaborative SVD':
            from scipy.sparse import csr_matrix
            pairs=rec.interactions.groupby(['student_id','resource_id'],as_index=False).rating.max()
            users=sorted(pairs.student_id.unique());uindex={s:i for i,s in enumerate(users)}
            matrix=csr_matrix((pairs.rating.to_numpy(float),([uindex[s] for s in pairs.student_id],[rec.iidx[s] for s in pairs.resource_id])),shape=(len(users),len(rec.ids)))
            factors=min(p['factors'],min(matrix.shape)-1)
            model=TruncatedSVD(n_components=factors,random_state=42)
            reconstructed=model.fit_transform(matrix) @ model.components_
            first=reconstructed[uindex.get('U001',0)]; top=np.argsort(first)[::-1][:p['top_k']]
            result['metrics']={'requested_factors':p['factors'],'used_factors':factors,'explained_variance_pct':round(float(model.explained_variance_ratio_.sum()*100),2)}
            result['rows']=[{'title':resources.iloc[i].title,'predicted_preference':round(float(first[i]),3)} for i in top]
            result['explanation']+=' The reconstructed interaction values are not calibrated probabilities; demo uses one synthetic user-item catalog.'
        elif name=='Content-Based' and dataset=='coursera':
            docs=resources[['title','description','topics','level']].fillna('').astype(str).agg(' '.join,axis=1).tolist()
            tf=TfidfVectorizer(stop_words='english',ngram_range=(1,2),max_features=12000).fit_transform(docs+[goal])
            scores=cosine_similarity(tf[:-1],tf[-1:]).ravel()
            order=np.argsort(scores)[::-1][:p['top_k']]
            result['metrics']={'resources':len(resources),'best_cosine':round(float(max(scores)),4)}
            result['rows']=[{'title':resources.iloc[i].title,'content_similarity':round(float(scores[i]),4)} for i in order]
        elif name in ('Content-Based','Hybrid'):
            ranked=rec.recommend(goal,student_id='U001',method='hybrid',top_k=len(rec.ids),hide_seen=False)
            if name=='Hybrid':
                cw=p['content_weight'];collw=p['collaborative_weight'];pw=max(0,1-cw-collw)
                total=cw+collw+pw
                if total==0:raise ValueError('At least one ranking weight must be positive')
                ranked['score']= (cw*ranked.content_score+collw*ranked.collab_score+pw*ranked.popularity_score)/total
                result['metrics']={'content_weight_normalized':round(cw/total,3),'collaborative_weight_normalized':round(collw/total,3),'popularity_weight_normalized':round(pw/total,3)}
            else:
                ranked['score']=ranked.content_score
                result['metrics']={'resources':len(resources),'method':'content_similarity'}
            ranked=ranked.sort_values(['score','title'],ascending=[False,True]).head(p['top_k'])
            result['rows']=[{'title':r.title,'score':round(float(r.score),4),'content':round(float(r.content_score),4),'collaborative':round(float(r.collab_score),4)} for r in ranked.itertuples()]
        elif name=='Next Best Action':
            tasks=[('Overdue assignment',30,10,0),('Review weak topic',20,0,3),('Upcoming quiz',35,5,1),('Read lecture',25,1,0)]
            scored=sorted([(p['urgency_weight']*urgency+p['weakness_weight']*wrong,name,minutes,urgency,wrong) for name,minutes,urgency,wrong in tasks],reverse=True)
            remain=p['available_minutes'];out=[]
            for score,name,duration,urgency,wrong in scored:
                allocate=min(remain,duration)
                out.append({'task':name,'priority_score':score,'scheduled_minutes':allocate,'remaining_minutes':duration-allocate,'reason':f'urgency {urgency}, topic mistakes {wrong}'})
                remain-=allocate
            result['metrics']={'available_minutes':p['available_minutes'],'scheduled_minutes':p['available_minutes']-remain,'unallocated_minutes':remain}
            result['rows']=out
            result['explanation']+=' This is a synthetic, isolated scheduling simulation and does not change a real student plan.'
    result['execution_ms']=round((time.perf_counter()-start)*1000,1)
    return result
