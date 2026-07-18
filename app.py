import streamlit as st
from sentiment_analysis import detect_sentiment
from pypdf import PdfReader
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from language_utils import (
    detect_language,
    translate_to_english,
    translate_from_english
)
# Page Settings
st.set_page_config(page_title="Multi-Modal Chatbot", page_icon="🤖")

st.title("🤖 Multi-Modal AI Chatbot")

st.markdown(
    "Upload a **PDF** to ask questions or upload an **image** to generate a caption."
)

# Sidebar
st.sidebar.title("🤖 Multi-Modal AI Chatbot")

st.sidebar.markdown("""
### Features
- 📄 PDF Question Answering
- 🖼️ Image Captioning
- 😊 Sentiment Analysis
- 🌍 Multilingual Support

---
**Internship Project**
""")

def read_pdf(uploaded_pdf):

    pdf = PdfReader(uploaded_pdf)

    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


def split_text(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_text(text)

    return chunks


def create_vector_store(chunks):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_db = FAISS.from_texts(
        chunks,
        embeddings
    )

    return vector_db

@st.cache_resource
def load_blip():

    processor = BlipProcessor.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    model = BlipForConditionalGeneration.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    return processor, model

def generate_caption(image_file):

    image = Image.open(image_file).convert("RGB")

    processor, model = load_blip()

    inputs = processor(images=image, return_tensors="pt")

    output = model.generate(**inputs)

    caption = processor.decode(output[0], skip_special_tokens=True)

    return caption

# Upload PDF
st.header("📄 PDF Document")
pdf_file = st.file_uploader("Choose a PDF", type=["pdf"])

if pdf_file is not None:

    with st.spinner("Processing PDF..."):

        text = read_pdf(pdf_file)
        if not text.strip():
            st.error("No readable text found in the PDF.")
            st.stop()

        chunks = split_text(text)

        db = create_vector_store(chunks)
    st.success("PDF uploaded successfully!")

# Upload Image
st.header("🖼️ Image Upload")
image_file = st.file_uploader(
    "Choose an Image",
    type=["jpg", "jpeg", "png"]
)

# Ask Question
st.header("❓ Ask a Question")
question = st.text_input("Enter your question")

# Submit Button
if st.button("Submit"):

    # Detect language and translate question
    user_language = detect_language(question)
    st.write(f"🌍 Detected Language: {user_language}")
    english_question = translate_to_english(question)

    # ---------- IMAGE ----------
    if image_file is not None:

        st.header("🖼️ Image Caption")

        with st.spinner("Generating image caption..."):
            caption = generate_caption(image_file)

        st.success(f"**Image Caption:** {caption}")

    # ---------- PDF ----------
    elif pdf_file is not None:

        if question.strip() == "":
            st.warning("Please enter a question.")

        else:

            with st.spinner("Searching PDF..."):

                # Detect sentiment
                sentiment = detect_sentiment(english_question)

                st.write(f"😊 Detected Sentiment: {sentiment}")

                if sentiment == "POSITIVE":
                    st.success("😊 I'm glad you're having a positive experience!")

                elif sentiment == "NEGATIVE":
                    st.warning("😔 I'm sorry you're having a frustrating experience. I'll do my best to help you.")

                else:
                    st.info("😐 Thanks for your question. Let me help you.")

                # Search PDF
                docs = db.similarity_search(english_question, k=3)

            st.header("📄 Answer")

            if not docs:
                st.write("No answer found.")

            else:
                for doc in docs:

                    translated_answer = translate_from_english(
                        doc.page_content,
                        user_language
                    )

                    st.info(translated_answer)

    else:
        st.warning("Please upload a PDF or an Image.")