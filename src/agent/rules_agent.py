"""Agent for answering questions about tabletop game rules"""

import asyncio
from typing import List, Optional
from langchain_core.embeddings import Embeddings
from langchain_core.language_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_postgres import PGVectorStore, PGEngine


class RulesAgent:
    """Agent that answers questions about tabletop game rules using RAG"""
    
    def __init__(
        self,
        llm: BaseChatModel,
        embedding_service: Embeddings,
        pg_engine: PGEngine,
        table_name: str,
        vector_size: int,
        k: int = 3
    ):
        """
        Initialize RulesAgent
        
        Args:
            llm: Language model for generating answers
            embedding_service: Embedding service for vector search
            pg_engine: PostgreSQL engine with pgvector
            table_name: Name of the vector store table
            vector_size: Size of embedding vectors
            k: Number of documents to retrieve for context
        """
        self.llm = llm
        self.embedding_service = embedding_service
        self.pg_engine = pg_engine
        self.table_name = table_name
        self.vector_size = vector_size
        self.k = k
        self.vector_store: Optional[PGVectorStore] = None
        self.retriever = None
        self.chain = None
    
    async def initialize(self):
        """Initialize the vector store and create the RAG chain"""
        # Create vector store instance
        self.vector_store = await PGVectorStore.create(
            engine=self.pg_engine,
            table_name=self.table_name,
            embedding_service=self.embedding_service,
        )
        
        # Create retriever
        self.retriever = self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": self.k}
        )
        
        # Create prompt template
        prompt = ChatPromptTemplate.from_messages([
            ("system", """Você é um assistente especializado em regras de jogo e especializado em Mansions of Madness.
Sua função é responder perguntas sobre as regras dos jogos baseando-se APENAS no contexto fornecido, caso o contexto não seja suficiente, diga que não tem certeza e sugira consultar o manual completo.
Caso a regra não esteja no contexto, diga que não tem certeza e sugira consultar o manual completo.
Contexto das regras:
{context}

Use o contexto acima para responder a pergunta do usuário de forma clara e precisa."""),
            ("human", "{question}")
        ])
        # Create RAG chain
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        self.chain = (
            {
                "context": self.retriever | format_docs,
                "question": RunnablePassthrough(),
            }
            | prompt
            # | print_prompt	
            | self.llm
            | StrOutputParser()
        )
    
    async def answer_question(self, question: str) -> str:
        """
        Answer a question about game rules
        
        Args:
            question: The question to answer
            
        Returns:
            Answer to the question
        """
        if self.chain is None:
            await self.initialize()
        

        docs = await self.retriever.ainvoke(question)
        print(docs)

        # DEBUG: Coloque breakpoint aqui para inspecionar a pergunta
        # e ver o que será passado para a chain
        result = await self.chain.ainvoke(question)

        # DEBUG: Coloque breakpoint aqui para ver a resposta gerada
        return result
    
    def answer_question_sync(self, question: str) -> str:
        """
        Synchronous wrapper for answer_question
        
        Args:
            question: The question to answer
            
        Returns:
            Answer to the question
        """
        return asyncio.run(self.answer_question(question))
    
    async def get_relevant_documents(self, question: str) -> List:
        """
        Get relevant documents for a question without generating an answer
        
        Args:
            question: The question to search for
            
        Returns:
            List of relevant documents
        """
        if self.retriever is None:
            await self.initialize()
        
        return await self.retriever.ainvoke(question)
