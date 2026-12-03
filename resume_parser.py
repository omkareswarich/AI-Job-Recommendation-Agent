from pypdf import PdfReader
def extract_text_from_pdf(pdf_path):

    # Open the PDF file
    reader = PdfReader(pdf_path)

    # Store extracted text from all pages
    extracted_text = ""

    # Read each page
    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    # Check whether text was extracted
    if not extracted_text.strip():
        raise ValueError(
            "No readable text found in the PDF. "
            "The file may be scanned or image-based."
        )

    return extracted_text

if __name__ == "__main__":

    pdf_path = input("Enter the PDF resume path: ")

    try:
        resume_text = extract_text_from_pdf(pdf_path)

        print("\n========== EXTRACTED RESUME TEXT ==========\n")
        print(resume_text)

        print("\n===========================================")
        print("Resume text extracted successfully!")

    except Exception as error:
        print("Error:", error)