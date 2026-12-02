def scores(movies, taste):
    results = []
    for movie in movies:
        total = 0
        for t, m in zip(taste, movie):
            total += t * m
        results.append(total)
    return results