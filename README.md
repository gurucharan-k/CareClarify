# CareClarify

Patient-friendly discharge note explainer | Problem 12 | Review 1

Planning stage. Use synthetic examples only. The application will explain supplied instructions and will not diagnose or prescribe.

## Planned responsibilities

| Owner | Branch | Review evidence |
| --- | --- | --- |
| Gurucharan | feature/ai-explainer | FastAPI and React integration, text extraction, JSON and error tests |
| Jaswant Reddy (pending) | feature/custom-transformers | Dataset split, three transformer architectures, training logs and metrics |
| Ram Sri Charan | feature/rag-assistant | Source ingestion, retrieval, cited answers and evaluation |

## Integration checklist

- [ ] POST /api/v1/explain returns medicines, diet, activity, follow_up and red_flags as arrays. Test missing instructions and invalid input.
- [ ] POST /api/v1/ask returns an answer ending with a doctor consultation notice, retrieved chunks and sources. Retrieve five by default. Test unsupported questions and report hit rate and faithfulness on 20 questions.
- [ ] Reserve /api/v1/classify, /api/v1/reminder and /api/v1/simplify for the transformer work.
- [ ] Each contributor opens a pull request from their own account with test evidence and a short demo description. Another member reviews before merge.

Voice, image, video, offline fine-tuning, authentication and deployment are outside this review. Keep the demo local.
