def binge_watchers(logs, min_minutes):
    resultado = {}
    totais = {}
    for show, user, mins in logs:
        if show not in totais:
            totais[show] = {}
        if user not in totais[show]:
            totais[show][user] = 0
        totais[show][user] += mins
        if show not in resultado:
            resultado[show] = []
        if totais[show][user] >= min_minutes:
            resultado[show].append(user)
    return resultado