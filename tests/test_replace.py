from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding
from rag.replace import replace_document
def make_store(tmp_path):
    # a fresh folder per test, so tests can't see each other's chunks
    return Chroma(collection_name="test_docs",
                  embedding_function=DeterministicFakeEmbedding(size=8),
                  persist_directory=str(tmp_path))
def test_replace_with_shorter_version(tmp_path):
    #Arrange: upload v1(10 chunks), same way as app
    store=make_store(tmp_path)
    replace_document(store, "notes.txt",[Document(f"v1 chunk {i}") for i in range(10)])
    # Act:re-upload a shorter version
    replace_document(store,"notes.txt",[Document(f"v2 chunk {i}") for i in range(6)])
    # Assert: only v2 is left
    got=store.get(where={"doc_id":"notes.txt"})
    assert len(got["ids"])==6
    assert all(text.startswith("v2") for text in got["documents"])

# Case 2-one doc replaced doesn't touch others
def test_replace_leaves_other_documents_alone(tmp_path):
    # Arrange: two diff documents in the store
    store=make_store(tmp_path)
    replace_document(store, "a.txt", [Document(f"a chunk {i}") for i in range(10)])
    replace_document(store, "b.txt", [Document(f"b chunk {i}") for i in range(8)])
    # Act:re-upload only a.txt
    replace_document(store, "a.txt", [Document("a new")])
    # Assert b.txt wasn't touched
    got_b=store.get(where={"doc_id":"b.txt"})
    assert len(got_b["ids"])==8