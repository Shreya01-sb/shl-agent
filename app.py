from fastapi import FastAPI
from api.routes import router
from rag.vector_store import vector_store

app = FastAPI(title="SHL Assessment Recommender")

# Do NOT load the catalog here.
# It will be loaded automatically on the first search request.

app.include_router(router)