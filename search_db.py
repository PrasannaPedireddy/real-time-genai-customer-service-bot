from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS database
db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

query = input("Ask a question: ")

docs = db.similarity_search(query, k=3)

print("\nRelevant Information:\n")

for doc in docs:
    print(doc.page_content)
    print("\n-----------------\n")