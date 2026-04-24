

def normalize_url(url):
    if url.endswith('/'):
        url = url[:-1]
    return url

