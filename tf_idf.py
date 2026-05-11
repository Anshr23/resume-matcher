import math

def build_vocabulary(resumes):
    vocab = set()

    for resume in resumes:
        for skill in resume["normalized_skills"]:
            vocab.add(skill)

    return sorted(list(vocab))


def compute_idf(resumes, vocabulary):
    total_resumes = len(resumes)

    idf = {}

    for skill in vocabulary:
        df = 0

        for resume in resumes:
            if skill in resume["normalized_skills"]:
                df += 1

        idf[skill] = math.log(total_resumes / df)

    return idf


def compute_tfidf_vectors(resumes, vocabulary, idf):
    tfidf_vectors = {}

    for resume in resumes:
        skills = resume["normalized_skills"]
        total_skills = len(skills)

        vector = []

        for word in vocabulary:
            if word in skills:
                tf = 1 / total_skills
                vector.append(tf * idf[word])
            else:
                vector.append(0)

        tfidf_vectors[resume["candidate"]] = vector

    return tfidf_vectors


def build_jd_vectors(job_descriptions, vocabulary):
    jd_vectors = {}

    for jd in job_descriptions:
        skills = [skill.lower() for skill in jd["skills"]]

        vector = []

        for vocab_word in vocabulary:
            matched = False

            for skill in skills:
                if skill in vocabulary:
                    matched = True

            if vocab_word in skills:
                vector.append(1)
            else:
                vector.append(0)

        jd_vectors[jd["id"]] = vector

    return jd_vectors