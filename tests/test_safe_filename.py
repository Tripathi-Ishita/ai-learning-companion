import pytest
from api.safe_names import  safe_filename
def test_normal_name():
    assert safe_filename("report.pdf")=="report.pdf"
def test_forward_slash():
    assert safe_filename("../../config.py")=="config.py"
def test_backward_slash():
    assert safe_filename(r"..\..\x.pdf")=="x.pdf"
def test_empty_name():
    with pytest.raises(ValueError): #pass only if code inside raise valerr
        safe_filename("")
def test_filename_with_space():
    assert safe_filename("my notes.pdf")=="my notes.pdf"
def test_an_absolute_path():
    assert safe_filename("/etc/passwd")=="passwd"
def test_bare_dots():
    with pytest.raises(ValueError):
        safe_filename("..")
