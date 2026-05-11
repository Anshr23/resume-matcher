import math

def cosine_similarity(vec1, vec2):
    dot_product = 0

    for i in range(len(vec1)):
        dot_product += vec1[i] * vec2[i]

    magnitude1 = math.sqrt(sum(x * x for x in vec1))
    magnitude2 = math.sqrt(sum(x * x for x in vec2))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (magnitude1 * magnitude2)