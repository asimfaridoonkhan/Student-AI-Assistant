
import importlib
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET


try:
    fitz = importlib.import_module("fitz")
except ImportError:
    try:
        fitz = importlib.import_module("pymupdf")
    except ImportError as exc:
        raise ImportError(
            "PyMuPDF is required for PDF processing. Install it with 'pip install pymupdf'."
        ) from exc


WORD_NAMESPACE = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def extract_pdf_text(file_path):
    text = ""

    with fitz.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text() + "\n"

    return text


def extract_docx_text(file_path):
    with ZipFile(file_path) as document:
        xml_content = document.read("word/document.xml")

    root = ET.fromstring(xml_content)
    paragraphs = root.iter(f"{WORD_NAMESPACE}p")
    return "".join(
        "".join(
            node.text or ""
            for node in paragraph.iter(f"{WORD_NAMESPACE}t")
        )
        + "\n"
        for paragraph in paragraphs
    )


def extract_text(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    elif extension == ".docx":
        return extract_docx_text(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")
