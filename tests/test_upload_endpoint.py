from fastapi.testclient import TestClient
from api.main import api
from api.main import MAX_UPLOAD_BYTES
client=TestClient(api)
# 400- wrong type
# 413- too big file
# 200- ok
# 422-unprocessable content even if structurally right
def test_uploading_an_exe():
    r=client.post("/upload", files={"file":("abc.exe", b"MZ\x90\x00")})
    assert r.status_code==400
    assert r.json()["detail"]=="Invalid file"

def test_uploading_big_file():
    r=client.post("/upload", files={"file": ("a.txt", b"C"*(MAX_UPLOAD_BYTES +1) )})
    assert r.status_code==413
    assert r.json()["detail"]=="content too large(max 10 MB)"

def test_uploading_renamed_file():
    r=client.post("/upload", files={"file":("x.pdf", b"But i am a text file")})
    assert r.status_code==400
    assert r.json()["detail"]=="Invalid file"

def test_uploading_unsafe_file():
    r=client.post("/upload", files={"file":("..", b"Hey" )})
    assert r.status_code==400
    assert r.json()["detail"]=="Invalid filename"

def test_file_exactly_at_limit_is_not_too_large():
    r=client.post("/upload", files={"file":("a.zip", b"C"*(MAX_UPLOAD_BYTES) )})
    assert r.status_code==400
    assert r.json()["detail"]=="Invalid file"


def test_empty_file_is_rejected():
    r=client.post("/upload", files={"file":("empty.txt", b"")})
    assert r.status_code==400
    assert r.json()["detail"]=="Invalid file"