"""Tiny supervised Transformers. Run from backend with python models/train.py."""
from pathlib import Path
import math, json, random
import torch
from torch import nn
from torch.nn.functional import cross_entropy

ROOT = Path(__file__).parent
torch.set_num_threads(2)
torch.manual_seed(12)
pairs = [
 ('medicines','verify prescription label','check the medicine label'),
 ('medicines','retain medication list','keep your medicine list'),
 ('diet','record fluid intake','write down what you drink'),
 ('diet','review dietary instructions','check your food instructions'),
 ('activity','avoid strenuous exertion','avoid hard exercise'),
 ('activity','restrict heavy lifting','do not lift heavy things'),
 ('follow_up','attend outpatient review','go to your clinic visit'),
 ('follow_up','confirm appointment date','check your visit date'),
 ('red_flags','report wound erythema','tell staff about wound redness'),
 ('red_flags','report increasing discomfort','tell staff about worsening pain')]
labels = list(dict.fromkeys(p[0] for p in pairs))
prefixes = [' '.join((a,b)) for a in ['clinic','hospital','ward','care','discharge']
            for b in ['plan','note','summary','instructions']]
random.Random(42).shuffle(prefixes)
def dataset(prefix):
    return [(p+' '+x,labels.index(c),'remember to '+y,y) for p in prefix for c,x,y in pairs]

train,valid,test = map(dataset,[prefixes[:16],prefixes[16:18],prefixes[18:]])
vocab = ['PAD','GO','END']+sorted(set(' '.join(x+' '+r for x,c,r,y in train).split()))
def ids(s):
    return [vocab.index(w) for w in s.split()]
def batch(rows,kind):
    inputs, targets = [], []
    for x,c,r,y in rows:
        if kind=='encoder':
            inputs.append(ids(x)); targets.append(c)
        elif kind=='decoder':
            inputs.append(ids(x)+[1]+ids(r)); targets.append([0]*len(ids(x))+ids(r)+[2])
        else:
            inputs.append([1]+ids(y)); targets.append(ids(y)+[2])
    def pad(a):
        return torch.tensor([s+[0]*(max(map(len,a))-len(s)) for s in a])
    return pad(inputs),torch.tensor(targets) if kind=='encoder' else pad(targets),pad([ids(row[0]) for row in rows])

class Model(nn.Module):
    def __init__(self,kind):
        super().__init__()
        self.kind=kind
        self.word=nn.Embedding(len(vocab),32)
        self.position=nn.Embedding(24,32)
        self.block=nn.TransformerEncoderLayer(32,2,64,dropout=0,batch_first=True)
        if kind=='seq2seq':
            self.decoder=nn.TransformerDecoderLayer(32,2,64,dropout=0,batch_first=True)
        self.head=nn.Linear(32,len(labels) if kind=='encoder' else len(vocab))

    def embed(self,t):
        return self.word(t)+self.position(torch.arange(t.size(1)))

    def forward(self,t,source):
        h=self.embed(t)
        mask=torch.ones(t.size(1),t.size(1),dtype=torch.bool).triu(1)
        if self.kind=='encoder':
            h=self.block(h,src_key_padding_mask=t==0)
            return self.head(h[:,2])
        if self.kind=='decoder':
            h=self.block(h,src_mask=mask)
        else:
            memory=self.block(self.embed(source),src_key_padding_mask=source==0)
            h=self.decoder(h,memory,tgt_mask=mask,memory_key_padding_mask=source==0)
        return self.head(h)

@torch.no_grad()
def generate(model,x,temp=0,k=0,p=1):
    src=torch.tensor([ids(x)])
    t=ids(x)+[1] if model.kind=='decoder' else [1]
    words=[]
    for _ in range(10):
        scores=model(torch.tensor([t]),src)[0,-1]
        if temp:
            probs,index=(scores/temp).softmax(0).sort(descending=True)
            probs[probs.cumsum(0)-probs>=p]=0
            if k: probs[k:]=0
            token=index[torch.multinomial(probs,1)].item()
        else: token=int(scores.argmax())
        if token==2: break
        words.append(vocab[token]); t.append(token)
    return ' '.join(words)

def fit(kind):
    net=Model(kind)
    opt=torch.optim.AdamW(net.parameters(),lr=.006)
    def loss(data):
        a,b,s=batch(data,kind)
        return cross_entropy(net(a,s).flatten(0,-2),b.flatten(),ignore_index=-100 if kind=='encoder' else 0)
    history=[]
    for epoch in range(20):
        random.shuffle(train)
        for i in range(0,len(train),32):
            value=loss(train[i:i+32])
            opt.zero_grad(); value.backward(); opt.step()
        with torch.no_grad():
            history.append([round(float(loss(d)),5) for d in (train,valid)])
    net.eval()
    examples=[]
    for x,c,r,y in test:
        if kind=='encoder':
            t=torch.tensor([ids(x)])
            prediction=labels[int(net(t,t).argmax())]
            expected=labels[c]
        else:
            prediction=generate(net,x)
            expected=r if kind=='decoder' else y
        examples.append(dict(note=x,expected=expected,output=prediction))
    results=dict(loss=history,exact=sum(a['expected']==a['output'] for a in examples)/len(test),examples=examples)
    if kind=='decoder':
        results['samples']=[dict(temperature=t,k=k,p=p,output=generate(net,test[0][0],t,k,p))
                            for t,k,p in [(.5,3,.8),(1,5,.95),(2,10,1)]]
    if kind=='encoder':
        z=net.embed(torch.tensor([ids(test[0][0])]))
        w=net.block.self_attn(z,z,z)[1][0,2]
        results['attention']=dict(zip(test[0][0].split(),w.detach().tolist()))
    torch.save(net.state_dict(),ROOT/(kind+'.pt'))
    print(kind,results['exact'],history[-1],flush=True)
    return results

if __name__=='__main__':
    report={kind:fit(kind) for kind in ['encoder','decoder','seq2seq']}
    (ROOT/'results.json').write_text(json.dumps(report,indent=2))

