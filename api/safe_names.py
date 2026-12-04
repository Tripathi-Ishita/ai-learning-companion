import pathlib
def safe_filename(name:str):
    if "\\" in name:
        name=name.replace("\\","/")
    clean_name=pathlib.PurePosixPath(name).name
    
    if(clean_name=="" or clean_name==".."):
        raise ValueError("Invalid file") 
    return clean_name


