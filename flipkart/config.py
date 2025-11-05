# # flipkart/config.py

# import os
# from dotenv import load_dotenv
# from pathlib import Path  # Import the Path object

# # Go up two levels from this file (config.py -> flipkart -> project root)
# env_path = Path(__file__).resolve().parent.parent / "secrets.env"
# load_dotenv(dotenv_path=env_path)

# class Config:
#     ASTRA_DB_API_ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
#     ASTRA_DB_APPLICATION_TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
#     ASTRA_DB_KEYSPACE = os.getenv("ASTRA_DB_KEYSPACE")
#     GROQ_API_KEY = os.getenv("GROQ_API_KEY")
#     EMBEDDING_MODEL = "BAAI/bge-base-en-v1.5"
#     RAG_MODEL = "llama-3.1-8b-instant"

# # Optional but recommended: Add a check to fail fast
# if not Config.ASTRA_DB_API_ENDPOINT:
#     raise ValueError("ASTRA_DB_API_ENDPOINT not found. Check your secrets.env file and path.")
