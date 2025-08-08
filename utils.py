import re
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def extract_keywords_section(text, keywords):
    pattern = "|".join([re.escape(k) for k in keywords])
    section_pattern = rf"({pattern})\s*[:\-]*\s*\n?(.*?)(\n\s*\n|$)"
    matches = re.findall(section_pattern, text, flags=re.IGNORECASE | re.DOTALL)
    return matches[0][1].strip() if matches else ""

def extract_skills(text):
    raw = extract_keywords_section(text, ["skills", "skills summary"])
    lines = raw.splitlines()
    skills = []
    for line in lines:
        line = re.sub(r"^[^:]+:", "", line)
        skills += [s.strip().lower() for s in re.split(r",|•|-", line) if len(s.strip()) > 1]
    return list(set(skills))

def extract_projects(text):
    section = extract_keywords_section(text, ["projects", "project experience"])
    items = re.split(r"(?=\n[A-Z])", section)
    return [p.strip().replace("\n", " ") for p in items if len(p.strip()) > 15]

def extract_certificates(text):
    return any(k in text.lower() for k in ["certificate", "certification", "training", "course"])

def extract_marks(text, min_10, min_12):
    tenth = re.search(r"10th.*?([0-9]{2}\.?[0-9]*)", text, re.IGNORECASE)
    twelfth = re.search(r"12th.*?([0-9]{2}\.?[0-9]*)", text, re.IGNORECASE)
    try:
        tenth_ok = float(tenth.group(1)) >= min_10 if tenth else False
        twelfth_ok = float(twelfth.group(1)) >= min_12 if twelfth else False
        return tenth_ok and twelfth_ok
    except:
        return False

def get_similarity(resume, jd):
    res_embed = model.encode(resume, convert_to_tensor=True)
    jd_embed = model.encode(jd, convert_to_tensor=True)
    return float(util.cos_sim(res_embed, jd_embed)[0][0])

def analyze_resume(resume_text, jd_text, mandatory_skills, optional_skills, min_10th, min_12th, require_cert):
    skills = extract_skills(resume_text)
    projects = extract_projects(resume_text)
    has_cert = extract_certificates(resume_text)
    marks_ok = extract_marks(resume_text, min_10th, min_12th)

    mandatory_matched = all(skill in skills for skill in mandatory_skills)
    optional_matched = [s for s in optional_skills if s in skills]
    similarity = get_similarity(resume_text, jd_text)

    status = "Shortlisted" if (mandatory_matched and marks_ok and (has_cert or not require_cert)) else "Rejected"

    return {
        "similarity_score": round(similarity, 4),
        "extracted_skills": skills,
        "extracted_projects": projects,
        "has_certificate": has_cert,
        "marks_ok": marks_ok,
        "mandatory_skills_match": mandatory_matched,
        "optional_skills_matched": optional_matched,
        "final_decision": status,
        "criteria": {
            "required_certificate": require_cert,
            "min_10th": min_10th,
            "min_12th": min_12th,
            "mandatory_skills": mandatory_skills,
            "optional_skills": optional_skills
        }
    }
