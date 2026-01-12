# RAG Tabletop - Consultor de Regras de Jogos de Tabletop

Sistema de consulta de regras de jogos de tabletop usando LangChain, pgvector e RAG (Retrieval-Augmented Generation).

## 📋 Descrição

Este projeto implementa um sistema completo para processar PDFs de regras de jogos de tabletop e responder perguntas sobre essas regras usando técnicas de RAG. O sistema é dividido em duas etapas principais:

1. **Processo de Vetorização**: Processa PDFs usando map reduce e armazena os embeddings no pgvector
2. **Agent de Consulta**: Responde perguntas sobre as regras usando os embeddings armazenados

## 🚀 Tecnologias

- **LangChain 1.2.0**: Framework para construção de aplicações LLM
- **pgvector**: Extensão PostgreSQL para busca vetorial
- **pypdf**: Processamento de PDFs
- **PostgreSQL**: Banco de dados com suporte a vetores

## 📦 Instalação

### Pré-requisitos

- Python 3.10+
- PostgreSQL 12+ com extensão pgvector
- Docker (opcional, para rodar PostgreSQL com pgvector)

### Setup do Banco de Dados

#### Opção 1: Docker (Recomendado)

```bash
docker run --name pgvector-container \
  -e POSTGRES_USER=langchain \
  -e POSTGRES_PASSWORD=langchain \
  -e POSTGRES_DB=tabletop_rules \
  -p 5432:5432 \
  -d pgvector/pgvector:pg16
```

#### Opção 2: Instalação Manual

Siga as instruções em [PGVector Installation](https://github.com/pgvector/pgvector#installation)

### Instalação das Dependências

```bash
pip install -r requirements.txt
```

### Configuração

1. Copie o arquivo `.env.example` para `.env`:
```bash
cp .env.example .env
```

2. Edite o arquivo `.env` com suas configurações:
```env
# Database
POSTGRES_USER=langchain
POSTGRES_PASSWORD=langchain
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=tabletop_rules

# OpenAI (para embeddings e LLM)
OPENAI_API_KEY=your_api_key_here

# Configurações do Vector Store
VECTOR_TABLE_NAME=tabletop_rules_vectors
VECTOR_SIZE=1536  # Tamanho do embedding (OpenAI text-embedding-3-small = 1536)
```

## 📖 Uso

### Step 1: Vetorização de PDFs

Processa um ou mais PDFs e armazena os embeddings no banco de dados:

```bash
python step1_vectorize_pdf.py --pdf_path "path/to/rules.pdf"
```

Ou para múltiplos PDFs:

```bash
python step1_vectorize_pdf.py --pdf_path "path/to/rules1.pdf" "path/to/rules2.pdf"
```

### Step 2: Consulta de Regras

Inicia o agent para responder perguntas sobre as regras:

```bash
python step2_query_agent.py
```

Ou com uma pergunta específica:

```bash
python step2_query_agent.py --query "Como funciona o sistema de combate?"
```

## 🏗️ Estrutura do Projeto

```
rag-tabletop/
├── src/
│   ├── __init__.py
│   ├── vectorization/
│   │   ├── __init__.py
│   │   ├── pdf_processor.py      # Processamento de PDFs
│   │   └── map_reduce.py         # Implementação do map reduce
│   ├── agent/
│   │   ├── __init__.py
│   │   └── rules_agent.py        # Agent para consulta de regras
│   └── database/
│       ├── __init__.py
│       └── connection.py         # Configuração do banco de dados
├── step1_vectorize_pdf.py        # Script principal para vetorização
├── step2_query_agent.py          # Script principal para consulta
├── requirements.txt
├── .env.example
└── README.md
```

## 🔧 Funcionalidades

### Processo de Vetorização (Map Reduce)

- Carrega PDFs e extrai texto
- Divide o texto em chunks otimizados
- Aplica map reduce para processar grandes documentos
- Gera embeddings usando modelos de embedding
- Armazena no pgvector com metadados

### Agent de Consulta

- Busca semântica nos embeddings armazenados
- Contexto relevante para o LLM
- Respostas baseadas nas regras do PDF
- Suporte a conversação com histórico

## 📝 Notas

- Certifique-se de ter uma API key válida do OpenAI (ou outro provedor de embeddings)
- O tamanho do embedding (`VECTOR_SIZE`) deve corresponder ao modelo escolhido
- Para grandes volumes de PDFs, considere processar em lotes

## 🤖 Auto-Commit & Merge Request (PRP)

O projeto inclui um sistema automatizado de commit e criação de merge requests baseado no padrão PRP, executado via Claude Code.

### Uso Rápido

No Claude Code, use o comando:
```
/prp-auto-commit
```

O sistema executará automaticamente:
- Detecção de mudanças
- Geração de mensagem de commit inteligente
- Criação de commit
- Gerenciamento de branch
- Push para remote
- Criação de MR/PR

Para mais detalhes, consulte [.claude/README.md](.claude/README.md).

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.
