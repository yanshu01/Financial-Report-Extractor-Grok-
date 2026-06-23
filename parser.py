import pymupdf as fitz

def extract_pdf_text(file_path):
    doc = fitz.open(file_path)
    text = ""

    for page_num in range(len(doc)):
        page_text = doc[page_num].get_text("text")

        if any(word in page_text.lower() for word in [
            "annual report",
            "fiscal year",
            "consolidated statements",
            "consolidated balance sheets",
            "total net sales",
            "net income",
            "total assets",
            "total liabilities"
        ]):
            text += page_text + "\n"

    print("===== PARSER TEXT =====")
    print(text[:5000])
    print("===== END PARSER TEXT =====")

    return text