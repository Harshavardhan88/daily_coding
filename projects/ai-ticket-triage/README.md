# AI support-ticket triage

A practice project for routing short support messages to billing, account, or technical queues. When the model is unsure, a person should review the ticket.

## Try it without installing anything

- [Live interactive classifier](https://harsha-ai-ticket-triage.poeticvanilla4.chatgpt.site/) · [21-second walkthrough](https://harsha-ai-ticket-triage.poeticvanilla4.chatgpt.site/demo.mp4)
- [Billing screenshot](https://harsha-ai-ticket-triage.poeticvanilla4.chatgpt.site/billing-route.jpg) · [Manual review screenshot](https://harsha-ai-ticket-triage.poeticvanilla4.chatgpt.site/manual-review.jpg)

The JS implementation in `web/` runs the same TF-IDF features and logistic-regression coefficients exported from the Python model. It does not send ticket text to a server. To preview it locally, run `python -m http.server 8001 --directory web`, then open http://localhost:8001. To regenerate the model with the Python dependencies installed, run `python export_model.py` from this project folder.

## Run the Python API

Use Python 3.12 from this folder.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app
```

Open http://127.0.0.1:8000/docs. Submit `{"text":"duplicate charge on invoice"}` to `POST /triage`. Copy the returned `id` to `GET /triage/{decision_id}` to retrieve the decision. Try `{"text":"flamingo quasar bluegrass"}` to see the manual-review route. Only decision metadata is stored in SQLite; no ticket text is written to the database.

## How it works

1. FastAPI validates the JSON and the length of the message.
2. TF-IDF turns word and two-word counts into features. Multinomial logistic regression scores the three classes.
3. The highest score determines a suggested label. Below 0.55, the route is `manual_review`, while the suggestion and its score remain visible.
4. SQLite persists the generated ID, suggested label, score and destination. The GET endpoint uses a parameterized lookup.

There are 18 synthetic samples and no external AI service or key. Training happens at startup. The integration test's billing input is a training example, so it does not establish accuracy on production data. Scores are not calibrated. The FastAPI service is not deployed publicly. The browser demo runs locally in the visitor’s browser and does not call that API. Neither version claims production readiness or real-world model accuracy. No authentication, rate limiting or live helpdesk integration is provided. The Dockerfile provides a packaging example; its image was not tested here.

## Tests

Run `python -m unittest -v test_app`. Four tests passed in Python 3.12: health, routing and persistence, low-score abstention, and invalid input/missing record. The live HTTP smoke check also passed locally.

## Interview notes

- **Why TF-IDF and logistic regression?** It's a fast, inspectable baseline. Compare it with a retrieval or LLM approach only after creating a reliable held-out evaluation set.
- **Why abstain?** A wrong queue has a cost. Tune the threshold on held-out data using per-class precision, recall and the share routed to manual review.
- **Why SQLite?** The example runs without a separate database. Multiple replicas or heavily concurrent writes would call for a shared store, migrations and deployment tests.
- **What would you improve?** Add a held-out dataset, measure routing on realistic unseen tickets, track class errors, calibrate scores and build a path for human corrections.

## Make it your own

Start by adding a fourth category or a small holdout set, run the tests, and record the error cases you observe. This initial implementation and test suite were created by Rocket as a practice project for Harsha. It is not a claim of independent implementation or production experience.
