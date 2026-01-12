"""Step 1: Vectorize PDF files using map reduce"""

import argparse
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

from src.database import get_pg_engine, get_vector_table_name, get_vector_size
from src.vectorization import PDFProcessor, MapReduceVectorizer

load_dotenv()


async def main():
    """
    Main function to vectorize PDF files
    """
    parser = argparse.ArgumentParser(
        description="Vectorize PDF files for tabletop game rules"
    )
    parser.add_argument(
        "--pdf_path",
        type=str,
        nargs="+",
        required=True,
        help="Path(s) to PDF file(s) to vectorize"
    )
    parser.add_argument(
        "--chunk_size",
        type=int,
        default=500,
        help="Size of text chunks (default: 1000)"
    )
    parser.add_argument(
        "--chunk_overlap",
        type=int,
        default=100,
        help="Overlap between chunks (default: 200)"
    )
    parser.add_argument(
        "--batch_size",
        type=int,
        default=100,
        help="Batch size for map reduce (default: 100)"
    )
    
    args = parser.parse_args()
    
    # Check OpenAI API key

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY not found in environment variables. "
            "Please set it in your .env file."
        )
    
    # Get embedding model
    embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
    embeddings = OpenAIEmbeddings(model=embedding_model)
    
    # Get database configuration
    pg_engine = get_pg_engine()
    table_name = get_vector_table_name()
    vector_size = get_vector_size()
    
    # Initialize PDF processor
    pdf_processor = PDFProcessor(
        chunk_size=args.chunk_size,
        chunk_overlap=args.chunk_overlap,
    )
    
    # Initialize vectorizer
    vectorizer = MapReduceVectorizer(
        embedding_service=embeddings,
        pg_engine=pg_engine,
        table_name=table_name,
        vector_size=vector_size,
        batch_size=args.batch_size
    )
    
    # Process all PDFs
    all_documents = []
    for pdf_path in args.pdf_path:
        pdf_path_obj = Path(pdf_path)
        if not pdf_path_obj.exists():
            print(f"Warning: PDF not found: {pdf_path}")
            continue
        
        print(f"\nProcessing PDF: {pdf_path}")
        documents = pdf_processor.process_pdf(pdf_path)
        print(f"Extracted {len(documents)} chunks from {pdf_path}")
        all_documents.extend(documents)
    
    if not all_documents:
        print("No documents to vectorize!")
        return
    
    print(f"\nTotal documents to vectorize: {len(all_documents)}")
    
    # Vectorize all documents
    await vectorizer.vectorize_documents(all_documents, show_progress=True)
    
    print("\n✅ Vectorization complete!")


if __name__ == "__main__":
    asyncio.run(main())
