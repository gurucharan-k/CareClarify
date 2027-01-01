# CareClarify

## 1. How to run it on Windows

1. Click **Code → Download ZIP** on GitHub and extract the ZIP.
2. Open the extracted folder and double-click **Open.cmd**. Keep the terminal window open. The first run may take a few minutes to install dependencies.
3. If the browser doesn’t open, visit [http://127.0.0.1:8765](http://127.0.0.1:8765).
4. Click **Use sample → Explain my note** to see the original and simpler wording side by side.

To stop the app, press **Ctrl+C** in the terminal. Next time, just double-click **Open.cmd**.

**On a new computer**, install Python and connect to the internet for the first run. The built-in sample works without an AI model. For custom notes, install Ollama and run `ollama pull qwen3-vl:2b-instruct` in a terminal. MongoDB is optional for the demo.

## 2. Team contributions

| Teammate | Work |
| --- | --- |
| [Kondaveti Guru Charan](https://github.com/gurucharan-k) · Team lead | Integrated the discharge note explainer, FastAPI backend and website. Published the project and merged both module reviews. |
| [Mulamreddy Venkata Jeswanth Reddy](https://github.com/jeshureddy40-cloud) · Module 2 | Added calculations for training loss reduction, the gap between training and validation loss, and exact-match scores for all three transformers. [Review #4](https://github.com/gurucharan-k/CareClarify/pull/4) |
| [Chaava Ram Sri Charan](https://github.com/RamSriCharan007) · Module 3 | Added five tests to check whether the chatbot finds the right source or declines an unsupported question. Added a pass-rate summary. [Review #5](https://github.com/gurucharan-k/CareClarify/pull/5) |

## 3. What is CareClarify?

CareClarify helps patients and caregivers understand written instructions after a hospital visit. For example, “Avoid strenuous exertion” becomes “Avoid hard exercise.”

- **Report explainer** groups instructions into medicines, diet, activity, follow-up visits and warning signs. Select **Listen** to hear the explanation.
- **Ask a question** searches a fictional hospital guide and shows the sources behind its answer. It does not read your pasted note.
- **Model details** shows saved examples and training results for three small transformer models.

Use fictional notes only. CareClarify does not diagnose illness or recommend treatment. Ask your doctor about unclear instructions.
