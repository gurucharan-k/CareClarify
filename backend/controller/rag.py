from database.store import retrieve,questions,status,words
from controller.explain import call
import json

notice='Please consult your doctor.'
def ask(q,live=True):
    hits=retrieve(q)
    best=hits[0]
    mode='Declined'
    text='The sample sources do not answer this question.'
    shared=words(q)&words(best['source']+' '+best['text'])
    # Require the packet to cover the specific terms of the question.
    extra=words(q)-shared-set('my our me we your find get need needs listed request has have show tell please should containing does located about access there which who can how'.split())
    if best['score']>=.20 and len(shared)>=2 and not extra:
        text=best['text']
        mode='Extractive'
        if live:
            try:
                prompt='Select the most relevant complete sentence verbatim from source 1. Return JSON with key quote. Question: '+q+' Sources: '+json.dumps(hits)
                raw,_,_=call(prompt,{'type':'object','properties':{'quote':{'type':'string'}},'required':['quote']})
                quote=json.loads(raw)['quote']
                if shared & words(quote) and quote in [s+'.' for s in text.rstrip('.').split('. ')]:
                    text=quote
                    mode='Model-selected quote'
            except Exception:
                pass
        text+=' [1]'
    return dict(answer=text+' '+notice,chunks=hits,mode=mode,store=status)

def evaluate():
    rows=[]
    for q,title in questions:
        r=ask(q,False)
        rank=next((i for i,d in enumerate(r['chunks'],1) if d['source']==title),0)
        rows.append(dict(question=q,expected=title,rank=rank,answered=r['mode']!='Declined',
                         supported=r['chunks'][0]['text'] in r['answer']))
    n=len(rows)
    return dict(store=status,n=n,hit=sum(bool(x['rank']) for x in rows)/n,
                mrr=sum(1/x['rank'] for x in rows if x['rank'])/n,
                quote_support=sum(x['supported'] for x in rows)/max(1,sum(x['answered'] for x in rows)),rows=rows)

