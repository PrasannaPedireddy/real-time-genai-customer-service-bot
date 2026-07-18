# 🤖 Multi-Modal AI Chatbot

A Streamlit-based Multi-Modal AI Chatbot that combines **PDF Question Answering**, **Image Captioning**, **Sentiment Analysis**, and **Multilingual Support** into a single application.

---

## 📌 Features

### 📄 PDF Question Answering
- Upload PDF documents.
- Extract text from PDFs.
- Create a FAISS vector database.
- Ask questions related to the uploaded PDF.
- Retrieve the most relevant information.

### 🖼️ Image Captioning
- Upload an image.
- Generate captions using the BLIP Image Captioning model.

### 😊 Sentiment Analysis
- Detects user sentiment as:
  - Positive
  - Negative
  - Neutral
- Provides appropriate responses based on detected sentiment.

### 🌍 Multilingual Support
- Automatically detects the user's language.
- Translates user queries to English for processing.
- Translates chatbot responses back to the user's language.
- Supports multiple languages including:
  - English
  - Hindi
  - Telugu
  - Spanish

---

## 🛠️ Technologies Used

- Python 3.x
- Streamlit
- LangChain
- FAISS
- Hugging Face Transformers
- BLIP Image Captioning Model
- Sentence Transformers
- PyPDF
- Pillow (PIL)
- LangDetect
- Deep Translator

---

## 📂 Project Structure

```text
ChatBot/
│── app.py
│── create_vector_db.py
│── image_caption.py
│── sentiment_analysis.py
│── language_utils.py
│── read_pdf.py
│── search_db.py
│── update_kb.py
│── requirements.txt
│── pdfs/
│── image_uploads/
│── faiss_index/
│── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd ChatBot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open automatically in your web browser.

---

## 🚀 How to Use

### PDF Question Answering

1. Upload a PDF document.
2. Wait until processing is complete.
3. Enter your question.
4. Click **Submit**.
5. View the generated answer.

---

### Image Captioning

1. Upload an image.
2. Click **Submit**.
3. View the generated image caption.

---

### Sentiment Analysis

Enter a message such as:

```
Thank you! This chatbot is amazing.
```

The chatbot detects the sentiment and displays an appropriate response.

---

### Multilingual Support

Ask questions in supported languages.

Examples:

**English**

```
What is Artificial Intelligence?
```

**Hindi**

```
कृत्रिम बुद्धिमत्ता क्या है?
```

**Telugu**

```
కృత్రిమ మేధస్సు అంటే ఏమిటి?
```

**Spanish**

```
¿Qué es la inteligencia artificial?
```

The chatbot automatically detects the language and responds accordingly.

---

## 📷 Sample Screenshots

Add screenshots of your application here.

Example:

```
screenshots/

Home_Page.png
PDF_QA.png
Image_Caption.png
Sentiment_Analysis.png
Multilingual_Response.png
```

---

## 📈 Future Enhancements

- Voice Input and Output
- OCR Support for Scanned PDFs
- Text-to-Image Generation
- Chat History
- User Authentication
- Cloud Deployment

---

## 👨‍💻 Developed By

**Pedireddy Siva Gangadhar**

Internship Project – Multi-Modal AI Chatbot

---

## 📄 License

This project is developed for educational and internship purposes.