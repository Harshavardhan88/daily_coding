from contextlib import closing
import os
from pathlib import Path
import sqlite3
from uuid import uuid4
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

SAMPLES = {
    "billing": ["duplicate charge on invoice", "refund for a card charge",
                "incorrect amount on invoice", "charged twice for payment",
                "subscription billing error", "receipt for monthly payment"],
    "account": ["reset account password", "cannot log in to account",
                "locked out after password change", "update profile email address",
                "two factor login does not work", "account login failed"],
    "technical": ["application crashes on startup", "page fails to load",
                  "slow performance on dashboard", "app freezes during upload",
                  "server error while loading page", "blank screen in mobile app"],
}
examples = [(text, label) for label, rows in SAMPLES.items() for text in rows]
model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression(random_state=7))
model.fit([text for text, _ in examples], [label for _, label in examples])

class Ticket(BaseModel):
    text: str = Field(min_length=8, max_length=500)

def create_app(db_path: str | Path, threshold: float = 0.55) -> FastAPI:
    if not 0 < threshold <= 1:
        raise ValueError("threshold must be in (0, 1]")
    api = FastAPI(title="Ticket Triage")
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS decisions "
                   "(id TEXT PRIMARY KEY, label TEXT, score REAL, route TEXT)")

    @api.get("/health")
    def health():
        return {"status": "ok"}

    @api.post("/triage", status_code=201)
    def triage(ticket: Ticket):
        text = ticket.text.strip()
        if len(text) < 8:
            raise HTTPException(422, "Ticket text is too short after trimming")
        scores = model.predict_proba([text])[0]
        index = int(scores.argmax())
        label, score = str(model.classes_[index]), float(scores[index])
        route = label if score >= threshold else "manual_review"
        record = {"id": uuid4().hex, "label": label, "score": round(score, 4), "route": route}
        with closing(sqlite3.connect(db_path)) as db, db:
            db.execute("INSERT INTO decisions VALUES (:id, :label, :score, :route)", record)
        return record

    @api.get("/triage/{decision_id}")
    def decision(decision_id: str):
        with closing(sqlite3.connect(db_path)) as db:
            db.row_factory = sqlite3.Row
            row = db.execute("SELECT * FROM decisions WHERE id = ?", (decision_id,)).fetchone()
        if row is None:
            raise HTTPException(404, "Decision not found")
        return dict(row)

    return api

app = create_app(os.environ.get("TRIAGE_DB", "triage.db"))
