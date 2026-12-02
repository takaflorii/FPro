def rank_by(rows, i):
    return sorted(rows, key=lambda row: row[i], reverse=True)