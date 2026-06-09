import pytest
from fastapi.testclient import TestClient


EDGE_CASES = [
    # TODO: добавьте 4 граничных случая (строки SMS)
    "ok",                     
    "WIN NOW!!!",             
    "  free  money  ",       
    "a" * 501, 
]


def test_health(client):
    # TODO: GET /health → 200, body == {"status": "ok"}
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_classify_spam(client):
    r = client.post('/classify', json={'message': 'WINNER!!! Claim your free prize now!'})
    # TODO: проверьте статус, is_spam, probability
    assert r.status_code == 200
    body = r.json()
    assert body["is_spam"] is True
    assert body["probability"] >= 0.5
    assert body["threshold"] == 0.5


def test_classify_ham(client):
    r = client.post('/classify', json={'message': 'Hey, are we still meeting at 6?'})
    # TODO: проверьте статус, is_spam==False
    assert r.status_code == 200
    body = r.json()
    assert body["is_spam"] is False
    assert body["probability"] < 0.5


@pytest.mark.parametrize('message', EDGE_CASES)
def test_classify_edge_cases(client, message):
    r = client.post('/classify', json={'message': message})
    assert r.status_code == 200
    body = r.json()
    # TODO: проверьте probability в [0, 1], threshold == 0.5, согласованность is_spam
    proba = body["probability"]
    assert 0.0 <= proba <= 1.0
    assert body["threshold"] == 0.5
    if proba >= 0.5:
        assert body["is_spam"] is True
    else:
        assert body["is_spam"] is False
