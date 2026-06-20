import PyPDF2
from langchain.text_splitter import RecursiveCharacterTextSplitter


def extract_text_from_pdfs(uploaded_files) -> str:
    """Extract text from multiple uploaded PDF files."""
    all_text = ""

    for uploaded_file in uploaded_files:
        try:
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            file_text = f"\n\n=== Document: {uploaded_file.name} ===\n\n"

            for page_num, page in enumerate(pdf_reader.pages):
                text = page.extract_text()
                if text:
                    file_text += f"\n[Page {page_num + 1}]\n{text}"

            all_text += file_text
        except Exception as e:
            print(f"Error reading {uploaded_file.name}: {e}")
            continue

    return all_text


def split_into_chunks(text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> list:
    """Split extracted text into smaller chunks for embedding."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = splitter.split_text(text)
    return chunks
