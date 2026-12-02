def all_scores(movies, tastes):
    people = list(zip(*tastes))
    return [
        [sum(t * m for t, m in zip(person, movie)) for person in people]
        for movie in movies
    ]