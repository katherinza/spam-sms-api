from fastapi import FastAPI
from src.schemas import SMSRequest, SMSResponse
from src.pipeline import preprocess_message

app = FastAPI(title='SMS Classifier')

THRESHOLD = 0.5
SPAM_WORDS = {'win', 'prize', 'free', 'winner', 'claim', 'cash'}


def _predict_proba(text: str) -> float:
    """Заглушка вместо реальной модели."""
    words = set(text.lower().split())
    return 0.9 if words & SPAM_WORDS else 0.1


@app.get('/health')
def health():
    # TODO: верните {"status": "ok"}
    return {"status": "ok"}


@app.post('/classify', response_model=SMSResponse)
def classify(req: SMSRequest):
    # TODO: нормализуйте текст, получите вероятность, верните SMSResponse
    normalized = preprocess_message(req.message)
    proba = _predict_proba(normalized)
    return SMSResponse(
        is_spam=proba >= THRESHOLD,
        probability=proba,
        threshold=THRESHOLD,
    )
