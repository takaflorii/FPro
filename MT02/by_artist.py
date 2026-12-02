def titles_by_artist(songs, limit):
    resultado = {}
    for title, artist, seconds in songs:
        if artist not in resultado:
            resultado[artist] = set()
        if seconds > limit:
            resultado[artist].add(title)
    return resultado
