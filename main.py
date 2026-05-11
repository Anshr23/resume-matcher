from data_storage import RESUMES, JOB_DESCRIPTIONS
from skill_normalization import normalize_skills

from tf_idf import (
    build_vocabulary,
    compute_idf,
    compute_tfidf_vectors,
    build_jd_vectors
)

from ranking import rank_candidates


for resume in RESUMES:
    resume["normalized_skills"] = normalize_skills(
        resume["raw_skills"]
    )

vocabulary = build_vocabulary(RESUMES)

idf = compute_idf(RESUMES, vocabulary)

tfidf_vectors = compute_tfidf_vectors(
    RESUMES,
    vocabulary,
    idf
)

jd_vectors = build_jd_vectors(
    JOB_DESCRIPTIONS,
    vocabulary
)

rankings = rank_candidates(
    tfidf_vectors,
    jd_vectors
)

for jd in JOB_DESCRIPTIONS:
    print(f"\n{jd['id']} - {jd['company']} ({jd['role']})")

    top_candidates = rankings[jd["id"]]

    output = []

    for candidate, score in top_candidates:
        output.append(f"{candidate}({score:.2f})")

    print(", ".join(output))