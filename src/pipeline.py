"""Препроцессинг и вспомогательные функции для SMS-классификатора."""
import re


def preprocess_message(text: str) -> str:
    """Нормализует входящий текст SMS."""
    # TODO: strip → lower → убрать двойные пробелы
    text = text.strip()
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    return text
