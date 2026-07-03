from rag.vector_store import vector_store


def retrieve_assessments(query):

    return vector_store.search(query, top_k=5)