import urllib.request
import urllib.error

def download(url, filename):
    try:
        with urllib.request.urlopen(url) as response:
            text = response.read().decode("utf-8")
    except urllib.error.URLError:
        return "URL not found."
    with open(filename, "w+") as f:
        f.write(text)
        f.seek(0)
        linhas = f.readlines()
        n_linhas = len(linhas)
    return f"File with {n_linhas} lines written successfully."