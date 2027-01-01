"""Run from backend to inspect saved predictions without retraining."""
import json
from pathlib import Path
results=json.loads(Path(__file__).with_name('results.json').read_text())
for name,model in results.items():
    cases=model['examples']
    errors=[r for r in cases if r['output']!=r['expected']]
    print(name, len(cases)-len(errors),'correct out of',len(cases))
    for row in errors:
        print(row)
    best=min(range(len(model['loss'])),key=lambda i:model['loss'][i][1])
    print('Lowest validation loss at epoch',best+1,model['loss'][best][1])
print('Sampling on the first test example')
print('Expected:',results['decoder']['examples'][0]['expected'])
for run in results['decoder']['samples']:
    print('Temperature',run['temperature'],'top-k',run['k'],'top-p',run['p'],run['output'])
