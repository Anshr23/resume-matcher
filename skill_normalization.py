from data_storage import SKILL_ALIASES

def normalize_skills(skill_string):
    raw_skills = skill_string.lower().split(",")

    normalized = []

    for skill in raw_skills:
        skill = skill.strip()

        if skill in SKILL_ALIASES:
            normalized.append(SKILL_ALIASES[skill])

    return list(set(normalized))