from pydantic import BaseModel, Field


class SMSRequest(BaseModel):
    # TODO: поле message с ограничениями min_length=1, max_length=1000
    message: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description='Текст SMS-сообщения для классификации',
    )


class SMSResponse(BaseModel):
    # TODO: поля is_spam, probability, threshold
    is_spam: bool = Field(
        ...,
        description='Признак спама (T/F)'
    )
    probability: float = Field(
        ...,
        ge=0.0, 
        le=1.0,
        description='Вероятность спама'
    )
    threshold: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description='Порог, по которому принималось решение'
    )
