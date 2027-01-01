from fastapi import FastAPI,Response
from fastapi.responses import FileResponse,JSONResponse
from pydantic import BaseModel,Field
from controller.explain import Note,explain,sample,call
from controller.rag import ask,evaluate
import json

app=FastAPI(title='CareClarify • Review 1')
class Input(BaseModel):
    text:str=Field(min_length=1,max_length=1500,pattern=r'\S')

@app.get('/')
def page():
    return FileResponse('index.html')

@app.get('/demo')
def demo():
    return {'sample':sample,'models':json.load(open('models/results.json')),'rag':evaluate()}

@app.post('/explain',response_model=Note)
def group(body:Input,response:Response):
    try:
        data,stats=explain(body.text)
        response.headers['X-Usage']=json.dumps(stats)
        return data
    except ValueError as exc:
        return JSONResponse({'error':str(exc)},503)

@app.post('/ask')
def question(body:Input):
    return ask(body.text)

@app.get('/tokens')
def tokens():
    results={}
    for phrase in ['Check your visit date','మీ సందర్శన తేదీని తనిఖీ చేయండి','अपनी मुलाकात की तारीख जाँचें']:
        try:
            _,count,_=call(phrase,{'type':'object'},1)
            results[phrase]=count
        except Exception:
            return JSONResponse({'error':'Start Ollama to compare prompt tokens.'},503)
    return results

