"""Run from backend to check rejection and grounding on additional questions."""
from controller.rag import ask,notice
cases=[
    ('Where is shuttle pickup?', 'Transport desk'),
    ('Where is the diet sheet?', 'Meal plan'),
    ('What is the shuttle pickup price?', None),
    ('Who owns the transport desk?', None),
    ('What is the clinic appointment fee?', None),
]
for question,source in cases:
    result=ask(question,live=False)
    first=result['chunks'][0]
    assert result['answer'].endswith(notice)
    if source is None:
        assert result['mode']=='Declined',question
    else:
        assert first['source']==source and first['text'] in result['answer'],question
    print('PASS',question,result['mode'])
