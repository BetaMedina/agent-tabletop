"""PDF processing utilities"""

from pathlib import Path
from typing import List, Optional
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class PDFProcessor:
    """Process PDF files and split them into chunks"""
    
    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        separators: Optional[List[str]] = None
    ):
        """
        Initialize PDF processor
        
        Args:
            chunk_size: Size of each text chunk
            chunk_overlap: Overlap between chunks
            separators: Custom separators for text splitting
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        
        if separators is None:
            separators = ["\n\n", "\n", ". ", " ", ""]
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=separators,
            length_function=len,

        )
    
    def load_pdf(self, pdf_path: str) -> List[Document]:
        """
        Load PDF file and return documents
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            List of Document objects
        """
        pdf_path = Path(pdf_path)
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        loader = PyPDFLoader(str(pdf_path))
        documents = loader.load()
        
        # Add metadata about source file
        for doc in documents:
            category = doc.metadata.get("category", "")
            
            if "source" not in doc.metadata:
                doc.metadata["source"] = str(pdf_path)
            doc.metadata["file_name"] = pdf_path.name
        
        return documents
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into chunks
        
        Args:
            documents: List of Document objects
            
        Returns:
            List of split Document objects
        """
        return self.text_splitter.split_documents(documents)
    
    def process_pdf(self, pdf_path: str) -> List[Document]:
        """
        Load and split PDF in one step
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            List of split Document objects
        """
        documents = self.load_pdf(pdf_path)
        return self.split_documents(documents)
