import pathlib
# The citations shall be shown clean
def format_citation(metadata: dict)->str:
    # get source, type, page
    source = metadata.get("source")
    #  a chunk without a source must not crash the search tool
    if not source:
            return "unknown source"
    sourcetype=metadata.get("type")
    page=metadata.get("page")

    # store the rawsource for web and youtube
    rawsource=source
    # loader stores a server path (with \ on Windows); users need only the file name
    source=source.replace("\\","/")
    source=pathlib.PurePosixPath(source).name
    
    if sourcetype=="pdf" and isinstance(page, int):
            return f"{source}, page {page+1}"
    # for web/youtube the URL is the citation; .name would cut it down
    elif sourcetype=="web" or sourcetype=="youtube":
        return rawsource
    else:
        return source


