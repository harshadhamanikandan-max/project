import re
from collections import Counter

# ─── Stop Words ───────────────────────────────────────────────
STOPWORDS = {
    "and","the","for","with","in","of","to","a","an","is","are",
    "has","have","be","will","on","at","by","or","as","we","you",
    "from","that","this","our","their","your","who","can","all",
    "also","both","each","but","not","was","were","been","they",
    "them","these","those","such","more","into","than","about",
    "over","its","it","if","do","did","does","experience",
    "skills","knowledge","work","worked","works","using","used","use"
}

# ─── Helpers ──────────────────────────────────────────────────
def tokenize(text):
    return re.findall(r'\b[a-z][a-z0-9\-+#\.]{1,30}\b', text.lower())

def extract_keywords(text, top_n=30):
    tokens = tokenize(text)
    freq = Counter(t for t in tokens if t not in STOPWORDS and len(t) > 2)
    return [word for word, _ in freq.most_common(top_n)]

def calculate_match(jd_keywords, resume_text):
    resume_tokens = set(tokenize(resume_text))
    matched = [k for k in jd_keywords if k in resume_tokens]
    missing = [k for k in jd_keywords if k not in resume_tokens]
    score = round(len(matched) / len(jd_keywords) * 100) if jd_keywords else 0
    return score, matched, missing

def verdict(score):
    if score >= 70:
        return "Strong match — resume aligns well with the job."
    elif score >= 45:
        return "Moderate match — consider adding missing keywords."
    else:
        return "Low match — resume needs significant updates."

# ─── Main ─────────────────────────────────────────────────────
def screen_resume(job_description, resume_text):
    print("\n" + "="*55)
    print("         RESUME SCREENER")
    print("="*55)

    jd_keywords = extract_keywords(job_description)
    score, matched, missing = calculate_match(jd_keywords, resume_text)

    print(f"\n Match Score  : {score}%")
    print(f" Verdict      : {verdict(score)}")
    print(f"\n Matched Keywords ({len(matched)}): {', '.join(matched) if matched else 'None'}")
    print(f"\n Missing Keywords ({len(missing)}): {', '.join(missing) if missing else 'None'}")
    print("="*55 + "\n")

# ─── Sample Input ─────────────────────────────────────────────
if __name__ == "__main__":
    job_description = """
    We are looking for a Python developer with experience in machine learning,
    NLP, pandas, scikit-learn, data analysis, and deep learning.
    Knowledge of SQL and communication skills required.
    """

    resume_text = """
    Experienced software engineer skilled in Python, pandas, NumPy, and
    data analysis. Built NLP pipelines and worked with scikit-learn for
    classification tasks. Strong communication and teamwork skills.
    Familiar with REST APIs.
    """

    screen_resume(job_description, resume_text)