"""Database connection configuration for pgvector"""

import os
from typing import Optional
from dotenv import load_dotenv
from langchain_postgres import PGEngine

load_dotenv()


def get_connection_string() -> str:
    """Get PostgreSQL connection string from environment variables"""
    user = os.getenv("POSTGRES_USER", "langchain")
    password = os.getenv("POSTGRES_PASSWORD", "langchain")
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5432")
    db = os.getenv("POSTGRES_DB", "tabletop_rules")
    
    # Usando asyncpg como driver (recomendado para async)
    return f"postgresql+asyncpg://{user}:{password}@{host}:{port}/{db}"


def get_pg_engine() -> PGEngine:
    """Create and return a PGEngine instance"""
    connection_string = get_connection_string()
    return PGEngine.from_connection_string(url=connection_string)


def get_db_connection() -> str:
    """Get database connection string (legacy support)"""
    return get_connection_string()


def get_vector_table_name() -> str:
    """Get vector table name from environment"""
    return os.getenv("VECTOR_TABLE_NAME", "tabletop_rules_vectors")


def get_vector_size() -> int:
    """Get vector size from environment"""
    return int(os.getenv("VECTOR_SIZE", 1536))
