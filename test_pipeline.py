from engines.pipeline.pipeline import JusticePipeline


def test_pipeline():

    pipeline = JusticePipeline()

    result = pipeline.run(

        """

        دخل سامي المصنع الساعة 19:30.

        وقع انفجار.

        """

    )

    assert "entities" in result

    assert "events" in result

    assert "timeline" in result

    assert "graph" in result