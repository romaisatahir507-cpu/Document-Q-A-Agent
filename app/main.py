# Main Application

from app.logger import setup_logger
from app.ingestion.loader import load_document, chunk_text
from app.retrieval.vector_store import VectorStore
from app.agent.qa_agent import QAAgent
from app.config import CHUNK_SIZE, TOP_K

def main():
    logger = setup_logger()

    try:
        logger.info("Loading document...")
        text = load_document("data/document.txt")

        logger.info("Chunking text...")
        chunks = chunk_text(text, CHUNK_SIZE)

        logger.info("Building vector store...")
        store = VectorStore()
        store.build_index(chunks)

        logger.info("Initializing QA agent...")
        agent = QAAgent()

        while True:
            query = input("\nAsk a question (or 'exit'): ")

            if query.lower() == "exit":
                break

            logger.info(f"User Query: {query}")

            retrieved_chunks = store.search(query, TOP_K)
            context = " ".join(retrieved_chunks)

            answer = agent.generate_answer(context, query)

            print("\nAnswer:", answer)
            logger.info(f"Answer : {answer}")

    except Exception as e:
        logger.error(f"Error Occurred: {e}")


if __name__ == "__main__":
    main()