import math,re,os
from pathlib import Path
os.environ['ANONYMIZED_TELEMETRY']='False'
stop=set('what who is on at in a an of to for where does do the can how are i my when and with it'.split())
def words(s):
    return set(re.findall('[a-z]+',s.lower()))-stop

def load():
    docs=[]
    questions=[]
    for line in Path('uploads/faq.txt').read_text(encoding='utf8').splitlines():
        title,body,*tests=line.split('|')
        questions.extend((q,title) for q in tests)
        docs.append(dict(title=title,body=' '.join(body.split())))
    status='Local FAQ'
    try:
        from pymongo import MongoClient
        client=MongoClient('mongodb://127.0.0.1:27017',serverSelectionTimeoutMS=800)
        collection=client.careclarify_review1.synthetic_faq
        for item in docs:
            collection.replace_one({'_id':item['title']},item,upsert=True)
        docs=[collection.find_one({'_id':d['title']}) for d in docs]
        status='MongoDB'
    except Exception as exc:
        print('Using files:',type(exc).__name__)
    chunks=[]
    for doc in docs:
        tokens=doc['body'].split()
        for i in range(0,len(tokens),32):
            chunks.append(dict(source=doc['title'],text=' '.join(tokens[i:i+40])))
            if i+40>=len(tokens): break
    return chunks,questions,status

chunks,questions,status=load()
terms=[words(d['source']+' '+d['text']) for d in chunks]
vocab=sorted(set.union(*terms))
idf={w:1+math.log((1+len(terms))/(1+sum(w in t for t in terms))) for w in vocab}
def embed(t):
    v=[idf[w] if w in t else 0 for w in vocab]
    length=math.sqrt(sum(x*x for x in v)) or 1
    return [x/length for x in v]
vectors=list(map(embed,terms))
index=None
try:
    import chromadb
    db=chromadb.PersistentClient(path='chroma_db')
    col=db.get_or_create_collection('care_review_v1',embedding_function=None,metadata={'hnsw:space':'cosine'})
    col.upsert(ids=list(map(str,range(len(chunks)))),embeddings=vectors,
               documents=[d['text'] for d in chunks],metadatas=[{'source':d['source']} for d in chunks])
    index=col
    status+=' + Chroma'
except Exception as exc:
    print('Using exact search:',str(exc)[:160])
    status+=' + exact cosine'

def retrieve(q):
    v=embed(words(q))
    if index is not None and any(v):
        result=index.query(query_embeddings=[v],n_results=5)
        order=[int(x) for x in result['ids'][0]]
    else:
        order=list(range(len(chunks)))
    scores=[sum(a*b for a,b in zip(v,row)) for row in vectors]
    return [dict(**chunks[i],score=round(scores[i],3)) for i in sorted(order,key=lambda i:-scores[i])[:5]]

