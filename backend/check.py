import json
from fastapi.testclient import TestClient
from main import app,sample
from unittest.mock import patch
from controller.explain import Note
client=TestClient(app)
info=client.get('/demo').json()
print(info['rag']['store'],sum(r['answered'] for r in info['rag']['rows']))
assert len(info['rag']['rows'])==20
assert client.post('/explain',json={'text':' '}).status_code==422
with patch('controller.explain.call',side_effect=OSError):
    assert client.post('/explain',json={'text':sample}).status_code==200
    assert client.post('/explain',json={'text':'unknown'}).status_code==503
with patch('controller.explain.call',return_value=(json.dumps({k:[v] for k,v in zip(Note.model_fields,sample.splitlines())}),45,60)):
    assert client.post('/explain',json={'text':sample}).json()['activity']==['Avoid hard exercise.']
assert client.post('/ask',json={'text':'What is the weather?'}).json()['mode']=='Declined'
assert all(len(x['examples'])==20 for x in info['models'].values())
print('Passed')

from controller.rag import notice
assert client.get('/').status_code==200
assert client.get('/docs').status_code==200
for path in ['/ask','/explain']:
    for text in ['', '   ', 'a'*1501]:
        assert client.post(path,json={'text':text}).status_code==422
for question in ['Where is the diet sheet price?', 'What medicine list dose should I take?', 'Who owns the shuttle pickup company?', 'What is the weather?', 'Where is my appointment password?']:
    response=client.post('/ask',json={'text':question}).json()
    assert response['mode']=='Declined',question
    assert response['answer'].endswith(notice)
with patch('controller.rag.call',return_value=('{"quote":"Unsupported answer"}',0,0)):
    for row in info['rag']['rows']:
        result=client.post('/ask',json={'text':row['question']}).json()
        assert len(result['chunks'])==5 and result['chunks'][0]['source']==row['expected']
        assert result['chunks'][0]['text'] in result['answer'] and result['answer'].endswith(notice)
with patch('controller.explain.call',return_value=('{}',0,0)):
    assert client.post('/explain',json={'text':'Review dietary instructions.'}).status_code==503
with patch('main.call',return_value=('{}',10,1)):
    assert len(client.get('/tokens').json())==3
for model in info['models'].values():
    assert len(model['loss'])==20
    assert sum(e['expected']==e['output'] for e in model['examples'])/20==model['exact']
print('All API and retrieval checks passed')
