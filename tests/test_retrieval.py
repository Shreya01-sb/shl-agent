from rag.retriever import retrieve_assessments


def test_retrieval():

    results = retrieve_assessments(
        "Java Developer"
    )

    assert len(results) > 0

    for item in results:

        assert "name" in item
        assert "url" in item