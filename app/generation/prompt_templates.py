RAG_PROMPT_TEMPLATE = """Aşağıdakı mətn parçalarına əsaslanaraq suala cavab ver.
Yalnız verilən məlumatdan istifadə et, əgər cavab mətndə yoxdursa, bunu bildir.

Kontekst:
{context}

Sual: {question}

Cavab:"""


def build_rag_prompt(context: str, question: str) -> str:
    return RAG_PROMPT_TEMPLATE.format(context=context, question=question)