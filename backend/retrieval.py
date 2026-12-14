"""Grounded owner-scoped retrieval. Similarity alone is not source evidence."""
import re
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STOPWORDS = set('a an the is are was were do does did have has had you your i me my we our what which where how why can could would should any please about related document documents file files lecture lectures slide slides material materials explain describe tell find show search get give using used and or to in on for of from with this that there into as it its them same topic topics concept concepts based'.split())
ALIASES = {
 'density based clustering': ['dbscan', 'density based spatial clustering'],
 'density based spatial clustering': ['dbscan', 'density based clustering'],
 'dbscan':['density based spatial clustering','density based clustering'],
 'retrieval augmented generation':['rag'],
 'rag':['retrieval augmented generation'],
 'collaborative filtering':['user item collaborative filtering'],
 'tf idf':['term frequency inverse document frequency'],
}

def query_terms(question):
    normalized=re.sub(r'[^a-z0-9]+',' ',question.lower()).strip()
    terms=[t for t in normalized.split() if len(t)>=2 and t not in STOPWORDS]
    expansions=[]
    for key, equivalent in ALIASES.items():
        if re.search(r'\b'+re.escape(key)+r'\b',normalized):
            for alternate in equivalent:
                expansions+= [t for t in alternate.split() if len(t)>=3 and t not in STOPWORDS]
    return list(dict.fromkeys(terms)), list(dict.fromkeys(expansions))

def document_intent(question):
    return bool(re.search(r'\b(?:document|file|slide|lecture|material|pdf|ppt|have any|uploaded|find me|locate)\b',question.lower()))

def matching_sections(conn,owner,subject,question,source_ids=None,limit=4):
    """Strong anchor term/synonym match required before cosine ranking.

    Search only the requested subject and owner, and only the latest version of
    each document family. Query-time FTS is not a security authority.
    """
    original,expansions=query_terms(question)
    if not original:return []
    from .db import rows
    candidates=rows(conn,'''SELECT se.id,se.document_id,se.section_no,se.title,se.content,
        d.title document_title,d.version,d.subject_id FROM sections se JOIN documents d
        ON d.id=se.document_id WHERE se.owner_id=? AND d.owner_id=? AND d.subject_id=?
        AND NOT EXISTS(SELECT 1 FROM documents newer WHERE newer.document_group_id=d.document_group_id
          AND newer.document_group_id IS NOT NULL AND newer.version>d.version)
        ORDER BY d.created_at DESC,se.section_no LIMIT 1500''',(owner,owner,subject))
    if source_ids is not None and len(source_ids)>0:
        allow=set(source_ids)
        candidates=[d for d in candidates if d['document_id'] in allow]
    if not candidates:return []
    tokens=set(original+expansions)
    def matches(doc):
        title=(doc['document_title']+' '+doc['title']).lower()
        body=doc['content'].lower()
        title_hits=sum(bool(re.search(r'(?<!\w)'+re.escape(t)+r'(?!\w)',title)) for t in tokens)
        body_hits=sum(bool(re.search(r'(?<!\w)'+re.escape(t)+r'(?!\w)',body)) for t in tokens)
        main_hits=sum(bool(re.search(r'(?<!\w)'+re.escape(t)+r'(?!\w)',title+' '+body)) for t in original)
        matched=title_hits+body_hits
        if matched==0:return None
        # Synonyms are allowed, but generic query words may not stand in for the concept.
        # For multiple central terms require a reasonable share of those terms.
        if main_hits==0 and not any(re.search(r'(?<!\w)'+re.escape(t)+r'(?!\w)',title+' '+body) for t in expansions):return None
        if len(original)>=2 and main_hits/len(original)<.55 and title_hits==0:return None
        return title_hits,body_hits,main_hits
    eligible=[(d,m) for d in candidates if (m:=matches(d)) is not None]
    if not eligible:return []
    try:
        corpus=[d['document_title']+' '+d['title']+' '+d['content'][:8000] for d,m in eligible]
        query=' '.join(original+expansions)
        tf=TfidfVectorizer(stop_words='english',ngram_range=(1,2),max_features=20000).fit_transform(corpus+[query])
        cos=cosine_similarity(tf[:-1],tf[-1:]).ravel()
    except ValueError:
        cos=[0]*len(eligible)
    found=[]
    for i,(doc,(th,bh,mh)) in enumerate(eligible):
        # Gate was applied prior to ranking. Prefer term-in-title, then semantic match.
        score=round(.68*float(cos[i])+.23*min(th,3)/3+.09*min(bh,4)/4,5)
        found.append({**doc,'relevance_score':score,'matched_terms':mh,'match_type':'lexical_and_tfidf'})
    found.sort(key=lambda d:(-d['relevance_score'],-d['matched_terms'],d['document_id'],d['section_no']))
    return found[:max(1,min(limit,12))]


def supporting_passages(conn,owner,subject,question,explanation,topic_name=None,source_ids=None,limit=3):
    """Suggest relevant reading without falsely certifying factual entailment."""
    # Concise question and topic, rather than answer-option labels, are retrieval anchors.
    concept=(topic_name or '').strip()
    query=' '.join(p for p in [concept,question] if p)
    results=matching_sections(conn,owner,subject,query,source_ids=source_ids,limit=limit)
    if not results and concept:
        results=matching_sections(conn,owner,subject,concept,source_ids=source_ids,limit=limit)
    return [{k:d[k] for k in ('document_id','document_title','version','section_no','title','relevance_score')}
            | {'excerpt':d['content'][:450], 'status':'suggested_relevant_reading_not_verified'} for d in results]
