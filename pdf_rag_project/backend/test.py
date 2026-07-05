from pdf_loader import extract_text

from chunker import create_chunks

from vectordb import store_chunks

from vectordb import retrieve_chunks

from llm import ask_llm


text = extract_text(
    "data/uploads/python.pdf"
)

chunks = create_chunks(text)

store_chunks(chunks)

question = input("Ask question: ")

results = retrieve_chunks(question)

if results is None:
    print("I could not find this information in the uploaded document.")
    exit()

context = "\n".join(results)

answer = ask_llm(question, context)

print(answer)