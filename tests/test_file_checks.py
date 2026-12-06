
from api.file_checks import is_allowed_file
def test_realpdf():
    assert is_allowed_file("pointers.pdf", b"%PDF-1.7 rest of file") is True
def test_file_with_block_letters():
    assert is_allowed_file("REPORT.PDF", b"%PDF- I AM BLOCK")is True
def test_a_text_named_to_pdf():
    assert is_allowed_file("textFile.pdf", b"Careful, i am changed") is False
def test_zip_file():
    assert is_allowed_file("GKS.zip", b"PK\x03\x04") is False
def test_file_with_no_extension():
    assert is_allowed_file("abc", b"i am extensionless") is False
def test_invalid_bytes():
    assert is_allowed_file("corrupt.txt" , b"\xff\xfe\x00") is False
def test_empty_file():
    assert is_allowed_file("empty.txt", b"") is False
def test_good_textfile():
    assert is_allowed_file("good.txt", b"Hello Ishu") is True


