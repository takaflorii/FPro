def summary(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        linhas = len(lines)
        palavras = sum(len(line.split()) for line in lines)
        caracteres = sum(len(palavra) for line in lines for palavra in line.split())
        return((linhas, palavras, caracteres))