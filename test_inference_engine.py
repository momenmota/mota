from engines.reasoning.inference_engine import InferenceEngine


def test_inference():

    state = {

        "entities": {

            "سامي": {

                "inside": True,

                "location": "المصنع",

                "alive": True,

            }

        }

    }

    result = InferenceEngine().infer(state)

    assert len(result) == 1

    assert result[0] == "سامي كان داخل المصنع"