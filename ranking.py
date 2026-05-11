from cosine_similarity import cosine_similarity

def rank_candidates(tfidf_vectors, jd_vectors):
    rankings = {}

    for jd_id, jd_vector in jd_vectors.items():
        scores = []

        for candidate, tfidf_vector in tfidf_vectors.items():
            score = cosine_similarity(tfidf_vector, jd_vector)

            scores.append((candidate, round(score, 2)))

        scores.sort(key=lambda x: (-x[1], x[0]))

        rankings[jd_id] = scores[:3]

    return rankings