from engines.parser.parser import Parser


def test_parser():

    parser = Parser()

    text = """
    حضر المتهم إلى المصنع.
    شاهد الحارس سيارة سوداء.
    اندلع الحريق.
    """

    result = parser.parse(text)

    # ثلاث جمل
    assert len(result) == 3

    # الجملة الأولى
    assert result[0].tokens[0].text == "حضر"
    assert result[0].tokens[1].text == "المتهم"
    assert result[0].tokens[2].text == "الي"
    assert result[0].tokens[3].text == "المصنع"

    # الجملة الثانية
    assert result[1].tokens[0].text == "شاهد"
    assert result[1].tokens[1].text == "الحارس"

    # الجملة الثالثة
    assert result[2].tokens[0].text == "اندلع"
    assert result[2].tokens[1].text == "الحريق"