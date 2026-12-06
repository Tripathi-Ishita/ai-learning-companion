# The file checks if the uploaded file is only pdf or text
from pathlib import Path
PDF_SIGNATURE= b"%PDF-"

def is_allowed_file(filename:str, data:bytes)->bool:
    # check empty
    # check if pdf or txt
    if(data==b""):# Nothing to check in an empty file-no chunk
        return False
    filetype=Path(filename).suffix.lower()
    if(filetype!=".pdf" and filetype!=".txt"):
        return False
    elif(filetype==".txt"):
        try:
            data.decode("utf-8")
            return True
        except(UnicodeDecodeError):
            return False
    else:
        # pdf 
        return data.startswith(PDF_SIGNATURE)

