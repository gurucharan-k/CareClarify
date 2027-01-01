# CareClarify | Review 1

Use synthetic text only. This classroom demo cannot verify a medical instruction.

## Open on this laptop

From a checkout, double-click Open.cmd to run here. Optionally run Install-on-D.cmd for a fresh copy on D. It copies the project into D:\# COLLEGE_prjcts\CareClarify and calls Open.cmd. If that directory exists it stops without overwriting anything. You can also skip installation and double-click Open.cmd from the extracted folder.

The launcher uses the Python interpreter in D:\GenAIS52\TutorAI\backend\.venv without installing packages there. Keep that environment in place. On a different computer without it, Open.cmd creates a local environment and installs requirements using internet access. Ollama with qwen3-vl:2b-instruct and MongoDB are separate programs. The launcher tries to start them if installed and not running. Keep the terminal open. Visit http://127.0.0.1:8765 if the browser does not open. Stop with Ctrl+C. To remove the installed copy, stop it and delete only the CareClarify folder.

## Three-minute walkthrough

1. Report explainer. Click Use sample, then Explain my note. Compare the original and simplified text, try Listen, then expand View response details. controller/explain.py asks Ollama to classify lines, validates the five lists using Pydantic and checks the original lines are unchanged before applying a small vocabulary glossary. Read the mode above the answer. If the model fails, only the exact built-in example has fixed categories. Other inputs return a JSON error. Verify all categories manually. Usage logs contain counts, latency and API fee, no note text. Token comparison uses three translated prompts including chat overhead. Optional OpenAI-compatible mode uses PROVIDER=chat, MODEL, CHAT_URL and optional CHAT_KEY in the environment. External fees are unknown and external mode transmits synthetic prompts to that provider.
2. Model details in the footer. Switch examples and model families. These are saved test predictions. The encoder reads both ways and classifies. The causal decoder predicts one token at a time. The encoder-decoder uses cross-attention to rewrite the input. Show the loss plot, attention and three sampling runs. The hottest sample mixed unrelated words, so greedy decoding is used for the test. Three samples do not establish a general optimum.
3. Ask a question in the top navigation. Ask where the diet sheet is. Expand source 1. Try the weather question to demonstrate refusal. The program cleans the ten invented FAQ records, upserts them in MongoDB when available and creates overlapping windows of 40 words with 8 repeated. Each short record fits one window, so no cross-topic mixing. Binary TF-IDF is small and easy to inspect. Chroma returns five cosine matches. Fallbacks are local files and exact cosine search. Ollama can select a verbatim sentence from the first source. Otherwise the answer quotes that entry. Weak matches are declined. Keyword overlap can still accept irrelevant questions or miss paraphrases.
4. Return to Model details and show the 20 golden questions under Test questions. Hit@5 counts matches in the first five and MRR averages reciprocal rank with zero for misses. Quote support checks literal containment for answered extractive cases only. It is not an independent clinical judgment or evaluation of generated answers. Questions share vocabulary with the synthetic sources and are excluded from the index.

## Training notes

Original synthetic English templates and FAQ text created for this demo. Dataset released under CC0 1.0. No patient data or nurse review. models/train.py combines ten normalized lower-case instructions with twenty two-word prefixes. Whitespace tokenization keeps the vocabulary transparent. Prefixes are shuffled with seed 42 and split 16/2/2, yielding 160/20/20 examples. The clinical phrases repeat across splits, so this tests memorization under prefix changes. The three .pt files contain learned weights. results.json contains actual predictions, per-epoch train and validation cross entropy and sampling tests.

One 32-wide block per stack with two heads of width 16, a 64-wide feed-forward layer and 24 positions fits the short sequences on CPU. No dropout for the small memorization exercise. AdamW at 0.006 with 32 examples per batch gives five updates per epoch, 100 over 20 epochs. Inspect validation loss rather than assuming generalization. Exact match is strict agreement with the expected label or complete sentence. To retrain with dependencies installed run python models/train.py from backend. To check API behavior run python check.py with httpx installed. FastAPI documentation is at /docs.

Scope is local CO1 to CO3 only. No patient records, authentication or public hosting. Do not expose this demo to a network.

## Verification and limits

Run python check.py from backend in the project environment. Tests cover the FastAPI routes, synthetic sample fallback, malformed model output, three saved prediction sets, 20 packet queries and five unsupported queries. Provider responses are mocked in the automated checks. For a live check, open View response details and look for the model name and token counts. The FAQ answer shows the active stores and whether the quote was selected by the model.

The FAQ deliberately declines many unfamiliar phrasings. It uses lexical overlap, so common synonyms may miss. The displayed quote support measures copying from the top source, not independent medical accuracy. The score on the 20 synthetic queries was Hit@5 1.00 and MRR 1.00. The FAQ corpus is fictional. The compact models illustrate the three transformer families with saved outputs and are separate from the Ollama report classifier. Browser speech depends on available voices.
