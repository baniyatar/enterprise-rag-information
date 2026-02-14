from fastapi import FastAPI
from app.api import auth
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Enterprise Multilingual RAG Platform")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
# Chat and Documents routers depend on optional heavy deps (chromadb). Import lazily.
for name, prefix, tag in (("chat", "/chat", "Chat"), ("documents", "/docs", "Documents")):
	try:
		module = __import__(f"app.api.{name}", fromlist=["router"])
		app.include_router(module.router, prefix=prefix, tags=[tag])
	except ModuleNotFoundError:
		pass