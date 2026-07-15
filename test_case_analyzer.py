from engines.analyzer.case_analyzer import CaseAnalyzer


def test_case_analyzer():

    analyzer = CaseAnalyzer()

    result = analyzer.analyze(

        """
        دخل سامي المصنع.
        شاهد أحمد سيارة سوداء.
        خرج سامي.
        """

    )

    assert len(result["events"]) >= 2

    assert len(result["graph"].nodes) >= 2