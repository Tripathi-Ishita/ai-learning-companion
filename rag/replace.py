# Swap the old version of the file with the new version.

def replace_document(store, doc_id: str, chunks: list) -> int:
    # doc_id is the name of the whole file, for example "KoreanPhrases.pdf"
    # chunks is a list because that one document was cut into many chunks.
    
    # adding an empty list raises an error as in add_documents give ValueError.
    # a failed re-fetch must not erase the old version, it also gets 0 chunks
    if not chunks:
        return 0
 
    # label every new chunk with the doc_id
    ids=[]
    for i, chunk in enumerate(chunks):
        chunk.metadata["doc_id"]=doc_id
        ids.append(f"{doc_id}::{i}")

    # delete the old chunks for this doc_id, as we are replacing it 
    store.delete(where={"doc_id":doc_id})

    store.add_documents(chunks, ids=ids)

    return len(chunks)

  
