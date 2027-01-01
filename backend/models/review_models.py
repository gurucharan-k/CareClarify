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

# Transformer Performance Analysis
print("\n--- Model Performance Analysis ---")
for name, model in results.items():
    losses = model["loss"]
    initial_loss = losses[0][0]
    final_loss = losses[-1][0]
    validation_loss = losses[-1][1]
    reduction = (
        (initial_loss - final_loss) / initial_loss
    ) * 100 if initial_loss else 0
    gap = validation_loss - final_loss
    print(f"\nModel: {name.upper()}")
    print(f"Initial Training Loss: {initial_loss:.5f}")
    print(f"Final Training Loss: {final_loss:.5f}")
    print(f"Validation Loss: {validation_loss:.5f}")
    print(f"Loss Reduction: {reduction:.2f}%")
    print(f"Generalization Gap: {gap:.5f}")
    print(f"Exact Match: {model['exact'] * 100:.2f}%")
