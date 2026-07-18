from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Read PDF
pdf = PdfReader("pdfs/sam1.pdf")

text = ""

for page in pdf.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text

# Split text into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_text(text)

print("Number of chunks:", len(chunks))

# Create embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create FAISS database
vector_db = FAISS.from_texts(
    chunks,
    embeddings
)

# Save database
vector_db.save_local("faiss_index")

print("Vector database created successfully!")