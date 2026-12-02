def song_path(folder, title):
    for i in range(len(folder)):
        item = folder[i]
        
        if type(item) is list:
            sub_caminho = song_path(item, title)
            if sub_caminho is not None:
                return [i] + sub_caminho
        else:
            if item[0] == title:
                return [i]
                
    return None
