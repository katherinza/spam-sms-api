import pytest
from pydantic import ValidationError
from src.schemas import SMSRequest


def test_valid_request():
    # TODO: создайте SMSRequest с нормальным сообщением и проверьте поле message
    req = SMSRequest(message="Hello, are we meeting?")
    assert req.message == "Hello, are we meeting?"


@pytest.mark.parametrize('bad_data', [
    # TODO: добавьте 3 невалидных случая
    {"message": ""},
    {"message": "a" * 1001},
    {},
])
def test_invalid_request(bad_data):
    with pytest.raises(ValidationError):
        SMSRequest(**bad_data)
