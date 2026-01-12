"""Step 2: Query agent for tabletop game rules"""

import argparse
import asyncio
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from src.database import get_pg_engine, get_vector_table_name, get_vector_size
from src.agent import RulesAgent

load_dotenv()


async def interactive_mode(agent: RulesAgent):
    """Run agent in interactive mode"""
    print("\n" + "="*60)
    print("🤖 Consultor de Regras de Tabletop")
    print("="*60)
    print("Digite suas perguntas sobre as regras do jogo.")
    print("Digite 'sair' ou 'quit' para encerrar.\n")
    
    while True:
        try:
            question = input("❓ Sua pergunta: ").strip()
            
            if question.lower() in ["sair", "quit", "exit"]:
                print("\n👋 Até logo!")
                break
            
            if not question:
                continue
            
            print("\n🔍 Buscando informações...")
            answer = await agent.answer_question(question)
            print(f"\n💬 Resposta:\n{answer}\n")
            print("-" * 60 + "\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Até logo!")
            break
        except Exception as e:
            print(f"\n❌ Erro: {e}\n")


async def main():
    """
    Main function to run the query agent
    
    DEBUG: Coloque breakpoints aqui para entender o fluxo:
    - Linha ~50: Após inicialização do LLM e embeddings
    - Linha ~65: Após criação do RulesAgent
    - Linha ~70: Antes de agent.initialize()
    - Linha ~75: Antes de answer_question() ou interactive_mode()
    """
    parser = argparse.ArgumentParser(
        description="Query agent for tabletop game rules"
    )
    parser.add_argument(
        "--query",
        type=str,
        help="Single question to answer (if not provided, runs in interactive mode)"
    )
    parser.add_argument(
        "--k",
        type=int,
        default=4,
        help="Number of documents to retrieve (default: 4)"
    )
    
    args = parser.parse_args()
    
    # Check OpenAI API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY not found in environment variables. "
            "Please set it in your .env file."
        )
    
    # Get models
    llm_model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
    
    llm = ChatOpenAI(model=llm_model, temperature=0)
    embeddings = OpenAIEmbeddings(model=embedding_model)
    
    # Get database configuration
    pg_engine = get_pg_engine()
    table_name = get_vector_table_name()
    vector_size = get_vector_size()
    
    # Initialize agent
    print("🚀 Inicializando agente...")
    agent = RulesAgent(
        llm=llm,
        embedding_service=embeddings,
        pg_engine=pg_engine,
        table_name=table_name,
        vector_size=vector_size,
        k=args.k
    )
    
    await agent.initialize()
    print("✅ Agente inicializado!\n")
    
    # Run in single query mode or interactive mode
    if args.query:
        print(f"❓ Pergunta: {args.query}\n")
        print("🔍 Buscando informações...")
        answer = await agent.answer_question(args.query)
        print(f"\n💬 Resposta:\n{answer}\n")
    else:
        await interactive_mode(agent)


if __name__ == "__main__":
    asyncio.run(main())
