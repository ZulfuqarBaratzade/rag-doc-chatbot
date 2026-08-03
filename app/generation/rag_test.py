from app.services.rag_pipeline import answer_question

result = answer_question("dialektikada zərurət və təsadüf əlaqəsi nədir?")

print("Cavab:", result["answer"])
print("\nMənbələr:")
for s in result["sources"]:
    print(f"  - Səhifə {s['page']}")