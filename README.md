# Resume Matching Engine

## Overview

This project was built for the Redrob AI Campus Hackathon.

The system matches student resumes to job descriptions using:
- Skill normalization
- TF-IDF vectorization
- Binary JD vectors
- Cosine similarity ranking

The program outputs the Top 3 matching candidates for each job description.

---

## Features

- Normalizes noisy resume skill data
- Applies alias mapping using the provided SKILL_ALIASES
- Removes duplicate skills
- Builds a shared vocabulary from resumes
- Computes TF-IDF vectors manually
- Builds binary vectors for job descriptions
- Calculates cosine similarity
- Ranks candidates based on similarity scores

---

## Project Structure

```txt
resume-matcher/
│
├── data_storage.py
├── skill_normalization.py
├── tf_idf.py
├── cosine_similarity.py
├── ranking.py
└── main.py