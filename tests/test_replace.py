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

# Case 3-uploading the same 3 chunks twice don't make 6
def test_upload_twice_leaves_same_chunks(tmp_path):
    # Arrange: upload same docs twice
    store=make_store(tmp_path)
    # create one and upload
    replace_document(store, "myfile.txt", [Document(f"myfile chunk {i}") for i in range(3)])
    # Act: upload again
    replace_document(store, "myfile.txt", [Document(f"myfile chunk {i}") for i in range(3)])
    # Assert: the chunk count is same
    got_myfile=store.get(where={"doc_id":"myfile.txt"})
    assert len(got_myfile["ids"])==3

# Case 4: an empty list changes nothing
def test_an_emptylist(tmp_path):
    # Arrange: upload 4 chunks
    store=make_store(tmp_path)
    replace_document(store, "a.txt", [Document(f"a chunk {i}") for i in range(4)])
    # Assert : function returns 0, store still has 4 chunks
    # replace with empty []
    result=replace_document(store, "a.txt", [])
    assert result ==0
    got_a=store.get(where={"doc_id":"a.txt"})
    assert len(got_a["ids"])==4

