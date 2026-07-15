from engines.parser.tokenizer import Tokenizer


def test_tokenizer():

    tokenizer = Tokenizer()

    result = tokenizer.tokenize("دخل سامي المصنع الساعة 7:30")

    assert len(result) == 5

    assert result.tokens[0].text == "دخل"

    assert result.tokens[1].text == "سامي"

    assert result.tokens[4].text == "7:30"