# Guia de Uso - RAG Tabletop

Este guia fornece exemplos práticos de como usar o sistema.

## Pré-requisitos

1. **PostgreSQL com pgvector rodando**
   ```bash
   docker run --name pgvector-container \
     -e POSTGRES_USER=langchain \
     -e POSTGRES_PASSWORD=langchain \
     -e POSTGRES_DB=tabletop_rules \
     -p 5432:5432 \
     -d pgvector/pgvector:pg16
   ```

2. **Configurar variáveis de ambiente**
   ```bash
   cp env.example .env
   # Edite o .env com suas configurações
   ```

3. **Instalar dependências**
   ```bash
   pip install -r requirements.txt
   ```

## Step 1: Vetorização de PDFs

### Exemplo Básico

Vetorizar um único PDF:

```bash
python step1_vectorize_pdf.py --pdf_path "regras_dnd.pdf"
```

### Múltiplos PDFs

Vetorizar vários PDFs de uma vez:

```bash
python step1_vectorize_pdf.py --pdf_path "regras_dnd.pdf" "suplemento.pdf" "guia_mestre.pdf"
```

### Opções Avançadas

```bash
python step1_vectorize_pdf.py \
  --pdf_path "regras.pdf" \
  --chunk_size 1500 \
  --chunk_overlap 300 \
  --batch_size 50
```

**Parâmetros:**
- `--chunk_size`: Tamanho dos chunks de texto (padrão: 1000)
- `--chunk_overlap`: Sobreposição entre chunks (padrão: 200)
- `--batch_size`: Tamanho do lote para processamento (padrão: 100)

## Step 2: Consulta de Regras

### Modo Interativo

Inicia uma sessão interativa onde você pode fazer múltiplas perguntas:

```bash
python step2_query_agent.py
```

Exemplo de uso:
```
❓ Sua pergunta: Como funciona o sistema de combate?
💬 Resposta: [resposta baseada nas regras]

❓ Sua pergunta: Quais são as classes disponíveis?
💬 Resposta: [resposta baseada nas regras]

❓ Sua pergunta: sair
👋 Até logo!
```

### Modo de Consulta Única

Fazer uma pergunta específica:

```bash
python step2_query_agent.py --query "Como funciona o sistema de combate?"
```

### Opções Avançadas

```bash
python step2_query_agent.py \
  --query "Sua pergunta aqui" \
  --k 6
```

**Parâmetros:**
- `--query`: Pergunta a ser respondida (se não fornecido, entra em modo interativo)
- `--k`: Número de documentos relevantes a recuperar (padrão: 4)

## Exemplos de Perguntas

Algumas perguntas que você pode fazer:

- "Como funciona o sistema de combate?"
- "Quais são as regras para criar um personagem?"
- "Explique o sistema de magia"
- "Como calcular o dano de uma arma?"
- "Quais são as ações disponíveis em combate?"

## Troubleshooting

### Erro: "OPENAI_API_KEY not found"
- Certifique-se de ter criado o arquivo `.env` e configurado sua chave da API

### Erro: "Connection refused" ou erro de conexão com banco
- Verifique se o PostgreSQL está rodando
- Verifique as credenciais no arquivo `.env`
- Teste a conexão: `psql -h localhost -U langchain -d tabletop_rules`

### Erro: "Table does not exist"
- Execute o Step 1 primeiro para criar a tabela e vetorizar os PDFs

### Performance lenta
- Reduza o `--batch_size` no Step 1
- Reduza o `--k` no Step 2
- Considere usar um modelo de embedding menor

## Dicas

1. **Chunk Size**: Para documentos técnicos, use chunks maiores (1500-2000)
2. **Overlap**: Aumente o overlap para melhorar o contexto entre chunks
3. **K Value**: Aumente `k` para perguntas complexas que precisam de mais contexto
4. **Múltiplos PDFs**: Você pode vetorizar PDFs de diferentes jogos na mesma base
