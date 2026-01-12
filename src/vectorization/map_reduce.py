"""Map reduce implementation for vectorization"""

import asyncio
from typing import List, Optional
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_postgres import PGVectorStore, PGEngine


class MapReduceVectorizer:
    """Vectorize documents using map reduce pattern"""
    
    def __init__(
        self,
        embedding_service: Embeddings,
        pg_engine: PGEngine,
        table_name: str,
        vector_size: int,
        batch_size: int = 100
    ):
        """
        Initialize MapReduceVectorizer
        
        Args:
            embedding_service: Embedding model service
            pg_engine: PostgreSQL engine with pgvector
            table_name: Name of the vector store table
            vector_size: Size of embedding vectors
            batch_size: Number of documents to process in each batch
        """
        self.embedding_service = embedding_service
        self.pg_engine = pg_engine
        self.table_name = table_name
        self.vector_size = vector_size
        self.batch_size = batch_size
        self.vector_store: Optional[PGVectorStore] = None
    
    async def initialize_vector_store(self, create_table: bool = False):
        """Initialize the vector store table and connection"""
        # Initialize table if it doesn't exist
        if create_table:
            await self.pg_engine.ainit_vectorstore_table(
                table_name=self.table_name,
                vector_size=self.vector_size,
            )
        
        # Create vector store instance
        self.vector_store = await PGVectorStore.create(
            engine=self.pg_engine,
            table_name=self.table_name,
            embedding_service=self.embedding_service,
        )
    
    
    async def _map_batch(self, documents: List[Document]) -> List[Document]:
        """
        Map function: Process a batch of documents
        
        Args:
            documents: Batch of documents to process
            
        Returns:
            Processed documents with embeddings ready
        """
        # Documents are already split, just need to add them to vector store
        # The vector store will handle embedding generation
        return documents
    
    async def _reduce_batch(self, documents: List[Document]):
        """
        Reduce function: Store a batch of documents in vector store
        
        Args:
            documents: Batch of documents to store
        """
        if self.vector_store is None:
            await self.initialize_vector_store()
        
        await self.vector_store.aadd_documents(documents)
    
    async def vectorize_documents(
        self,
        documents: List[Document],
        show_progress: bool = True,
        create_table: bool = False
    ):
        """
        Vectorize documents using map reduce pattern
        Args:
            documents: List of documents to vectorize
            show_progress: Whether to show progress
            create_table: Whether to create the table if it doesn't exist
        """
        if create_table:
            await self.initialize_vector_store()
        else:
            if self.vector_store is None:
                await self.initialize_vector_store()
        
        total_docs = len(documents)
        num_batches = (total_docs + self.batch_size - 1) // self.batch_size
        
        if show_progress:
            print(f"Processing {total_docs} documents in {num_batches} batches...")
        
        # Process documents in batches (map reduce)
        for i in range(0, total_docs, self.batch_size):
            batch = documents[i:i + self.batch_size]
            batch_num = (i // self.batch_size) + 1
            
            if show_progress:
                print(f"Processing batch {batch_num}/{num_batches} ({len(batch)} documents)...")
            
            # Map: Process batch
            processed_batch = await self._map_batch(batch)
            
            # Reduce: Store batch
            await self._reduce_batch(processed_batch)
            
            if show_progress:
                print(f"Batch {batch_num} completed!")
        
        if show_progress:
            print(f"Vectorization complete! {total_docs} documents stored.")
    
    def vectorize_documents_sync(
        self,
        documents: List[Document],
        show_progress: bool = True
    ):
        """
        Synchronous wrapper for vectorize_documents
        
        Args:
            documents: List of documents to vectorize
            show_progress: Whether to show progress
        """
        asyncio.run(self.vectorize_documents(documents, show_progress))
