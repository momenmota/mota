from engines.parser.sentence_splitter import SentenceSplitter


def test_sentence_splitter():

    splitter = SentenceSplitter()

    text = """
    حضر المتهم إلى المصنع.
    شاهد الحارس السيارة.
    اندلع الحريق.
    """

    sentences = splitter.split(text)

    assert len(sentences) == 3

    assert sentences[0] == "حضر المتهم إلى المصنع"

    assert sentences[1] == "شاهد الحارس السيارة"

    assert sentences[2] == "اندلع الحريق"