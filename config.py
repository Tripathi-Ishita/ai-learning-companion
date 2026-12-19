"""Central config: loads env, builds shared clients, holds all constants.
Everything else in the project imports from here — single source of truth."""

import os
from dotenv import load_dotenv
from functools import lru_cache
# Load .env FIRST — before anything tries to read a key.
load_dotenv()

# --- Constants (change them HERE, once, and the whole app follows) ---
# llama-3.1-8b-instant was shut down by Groq on 16 Aug 2026; this is Groq's
# recommended replacement (see console.groq.com/docs/deprecations).
GROQ_MODEL = "openai/gpt-oss-20b"
EMBED_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
PERSIST_DIR = "data/chroma_db"        # the ONE Chroma path — never hardcode elsewhere
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# --- Shared clients: built on FIRST USE, then reused (not at import time) ---
# Why: importing a module must stay cheap. Tests and CI import these modules
# without a Groq key and without downloading the embedding model.
@lru_cache(maxsize=1)                  # build once, hand back the same object after that
def get_llm():
    """The Groq chat model. Reads GROQ_API_KEY from env when first called."""
    from langchain_groq import ChatGroq            # imported here so `import config` stays light
    return ChatGroq(model=GROQ_MODEL)

@lru_cache(maxsize=1)
def get_embedding_model():
    """The embedding model (fastembed/ONNX, small install for free hosting).
    Loaded (and downloaded the first time ever) only when first called."""
    from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
    return FastEmbedEmbeddings(model_name=EMBED_MODEL)