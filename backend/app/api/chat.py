from fastapi import APIRouter
from app.services.vector_service import query_documents
from app.services.llm_service import generate_answer

router = APIRouter()
@router.post("/")
def chat(question: str):
    docs = query_documents(question)

    prompt = f"""
    Answer in English clearly.
    Context:
    {docs}

    Question:
    {question}
    """

    answer = generate_answer(prompt)
    return {"answer": answer}