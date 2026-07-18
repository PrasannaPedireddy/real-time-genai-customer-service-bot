from pypdf import PdfReader

pdf = PdfReader("pdfs/sam1.pdf")

print("Number of pages:", len(pdf.pages))

for i, page in enumerate(pdf.pages):
    text = page.extract_text()

    print(f"\n--- PAGE {i+1} ---")

    if text:
        print(text[:1000])
    else:
        print("No text found on this page")