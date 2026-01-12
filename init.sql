-- Script de inicialização do banco PostgreSQL com pgvector
-- Este script é executado automaticamente na primeira inicialização
-- Criar extensão pgvector
CREATE EXTENSION IF NOT EXISTS vector;
-- Criar schema para organizar as tabelas
CREATE SCHEMA IF NOT EXISTS rag;
