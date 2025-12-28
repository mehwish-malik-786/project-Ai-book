import PyPDF2
from docx import Document
import docx2txt
from typing import BinaryIO
import tempfile
import os


class FileParser:
    @staticmethod
    def parse_pdf(file_path: str) -> str:
        """Parse text from a PDF file."""
        text = ""
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text

    @staticmethod
    def parse_docx(file_path: str) -> str:
        """Parse text from a DOCX file."""
        text = docx2txt.process(file_path)
        return text

    @staticmethod
    def parse_doc(file_path: str) -> str:
        """Parse text from a DOC file."""
        text = docx2txt.process(file_path)
        return text

    @staticmethod
    def parse_txt(file_path: str) -> str:
        """Parse text from a TXT file."""
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
        return text

    @staticmethod
    def parse_file(file_path: str, file_format: str) -> str:
        """Parse text from a file based on its format."""
        if file_format.lower() == ".pdf":
            return FileParser.parse_pdf(file_path)
        elif file_format.lower() == ".docx":
            return FileParser.parse_docx(file_path)
        elif file_format.lower() == ".doc":
            return FileParser.parse_doc(file_path)
        elif file_format.lower() == ".txt":
            return FileParser.parse_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_format}")

    @staticmethod
    def save_uploaded_file(uploaded_file, destination: str):
        """Save an uploaded file to the specified destination."""
        with open(destination, "wb") as f:
            f.write(uploaded_file.file.read())

    @staticmethod
    def validate_file_size(file_path: str, max_size: int) -> bool:
        """Validate that the file size is within the allowed limit."""
        file_size = os.path.getsize(file_path)
        return file_size <= max_size

    @staticmethod
    def validate_file_extension(file_name: str, allowed_extensions: list) -> bool:
        """Validate that the file extension is in the allowed list."""
        _, ext = os.path.splitext(file_name)
        return ext.lower() in allowed_extensions