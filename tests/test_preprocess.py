import pytest
from src.pipeline import preprocess_message


def test_preprocess_strip():
    # TODO: проверьте, что '  hello  ' → 'hello'
    assert preprocess_message('    hello  ') == 'hello'
    assert preprocess_message('\t  hello \n') == 'hello'


def test_preprocess_lower():
    # TODO: проверьте, что 'HELLO World' → 'hello world'
    assert preprocess_message('HELLO World') == 'hello world'


def test_preprocess_spaces():
    # TODO: проверьте, что 'hello   world' → 'hello world'
    assert preprocess_message('hello    world') == 'hello world'


@pytest.mark.parametrize('inp,expected', [
    # TODO: добавьте 3+ пары (вход, ожидаемый выход)
    ('   HELLO  WORLD     ', 'hello world'),
    ('\tWINNER   \n  YOU WON!!', 'winner you won!!'),
    ('  HeLlO  ', 'hello')
])
def test_preprocess_parametrize(inp, expected):
    assert preprocess_message(inp) == expected
