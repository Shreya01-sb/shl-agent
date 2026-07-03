from rag.vector_store import vector_store

app = FastAPI(title="SHL Assessment Recommender")

vector_store.load_catalog()

app.include_router(router)