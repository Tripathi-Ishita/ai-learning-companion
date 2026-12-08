
from rag.citations import format_citation
def test_pdf_page0():
    assert format_citation({"source":"abc.pdf", "type":"pdf", "page":0})=="abc.pdf, page 1"    
def test_normal_pdf():
    assert format_citation({"source":"clean.pdf", "type":"pdf", "page":7})=="clean.pdf, page 8"
def test_windows_path():
    assert format_citation({"source":r"data/uploads\notes.pdf", "type":"pdf", "page":2})=="notes.pdf, page 3"
def test_pdf_with_no_page():
    assert format_citation({"source":"d.pdf", "type":"pdf"})=="d.pdf"
def test_notes():
    assert format_citation({"source":"claude.txt", "type":"notes"})=="claude.txt"
def test_web_url():
    assert format_citation({"source":"https://www.ibm.com/think/topics/quantum-computing", "type":"web"})=="https://www.ibm.com/think/topics/quantum-computing"
def test_youtube():
    assert format_citation({"source":"https://www.youtube.com/shorts/CM1jkwZ5r5M", "type":"youtube"})=="https://www.youtube.com/shorts/CM1jkwZ5r5M"
def test_missing_source():
    assert format_citation({"type":"notes"})=="unknown source"
def test_empty_source():
    assert format_citation({"source": "", "type": "pdf", "page": 0})=="unknown source"