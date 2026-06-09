markdown
# SMS Spam Classifier

Классификация SMS (спам/ham) с MLflow-трекингом, тестами и CI/CD.

---

## Быстрый старт

```bash
# Установка
conda create -n sms python=3.11 -y && conda activate sms
pip install -r requirements.txt

# Запуск API
uvicorn src.api:app --reload --port 8000
MLflow эксперименты
Модель	F1-spam
LogReg + TF-IDF	0.896
CatBoost (текст)	0.932
CatBoost + мета-признаки	0.956
bash
mlflow ui --port 5000  # http://localhost:5000
Лучшая модель зарегистрирована как sms-spam-clf в Production.

Тесты
bash
pytest -v              # 17 тестов
pytest --cov=src       # покрытие 100%
API
Эндпоинт	Метод	Что делает
/health	GET	Проверка сервиса → {"status": "ok"}
/classify	POST	Классификация SMS
Пример:

bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"message": "WINNER!!! You won $1000"}'
Ответ: {"is_spam": true, "probability": 0.9, "threshold": 0.5}

Docker
bash
docker build -t sms-classifier .
docker run -p 8000:8000 sms-classifier
CI/CD (GitHub Actions)
При пуше в main:

Запускаются тесты

Собирается Docker-образ

Образ публикуется в GHCR

bash
docker pull ghcr.io/your-username/project-using-mlflow:latest
Структура
text
├── src/
│   ├── api.py          # FastAPI
│   ├── pipeline.py     # Препроцессинг
│   └── schemas.py      # Pydantic
├── tests/              # 17 тестов
├── .github/workflows/  # CI/CD
└── 01_mlflow.ipynb     # Эксперименты
Результаты
Лучшая модель: CatBoost + мета-признаки (длина, CAPS ratio, ! ratio, цифры)

F1-spam: 0.956, ROC-AUC: 0.991

Тесты: 17/17, покрытие 100%

CI/CD настроен, образ в GHCR