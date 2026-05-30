Overview

The Document Q&A Agent is an AI-powered command-line application that allows users to ask questions from a document and receive context-aware answers. The system processes document text, converts it into embeddings, stores semantic vectors using FAISS, retrieves the most relevant chunks, and generates intelligent responses using a transformer-based language model.

This project demonstrates practical implementation of:

NLP
Semantic Search
Vector Databases
Retrieval-Augmented Generation (RAG)
Transformer Models

Features
 -  Reads and processes document text
 -  Ask natural language questions
 -  Context-aware AI-generated answers
 -  Semantic similarity search using embeddings
 -  Fast retrieval with FAISS
 -  Offline/local execution
 -  Logging system for tracking queries and responses

Tech Stack

1. AI / NLP
  Sentence Transformers
  Hugging Face Transformers
  Google FLAN-T5 Base
  Retrieval-Augmented Generation (RAG)
2. Vector Search
  FAISS (Facebook AI Similarity Search)
3. Backend
  Python
  PyTorch
4. Development Tools
  Visual Studio Code

Project Flow

 1.Document Loading
   The application loads a text document from the data folder
 2.Text Chunking
   Document is divided into smaller chunks for efficient retrieval
 3.Embedding Generation
   Sentence Transformer model converts chunks into vector embeddings
 4.Vector Store Creation
   FAISS index is built using generated embeddings
 5.User Query
   User asks a question through command line interface
 6.Semantic Retrieval
   Most relevant chunks are retrieved using vector similarity search
 7.Context Building
   Retrieved chunks are combined into contextual information
 8.Answer Generation
   FLAN-T5 model generates intelligent answer based on context
 9.Logging
   Queries and answers are stored in log file


Models Used

Purpose	                    Model
Embeddings	                sentence-transformers/all-MiniLM-L6-v2
Text Generation	            google/flan-t5-base

System Configuration

Configuration	            Value
Chunk Size	                200
Top Retrieved Chunks	    3
Embedding Framework	        Sentence Transformers
Vector Database	            FAISS
Generation Framework	    Transformers + PyTorch

Logging System

The project includes a custom logging system that:

 - Tracks user queries
 - Stores generated answers
 - Logs application events and errors
 - Saves logs in app.log

Future Improvements
 - PDF document support
 - Multi-document querying
 - Chat memory
 - Advanced LLM support



 Author
 
Romaisa Tahir
AI / ML Developer
(Python | NLP | AI Agents | Machine Learning)