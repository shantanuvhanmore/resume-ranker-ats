# Regex rule-based matching
from utils.extract_text import extract_text_from_file
from utils.file_utils import save_ranked_results
import os
import re

INPUT_DIR = "data/resumes"
JD_FILE = "data/jd.txt"
OUTPUT_FILE = "outputs/regex/ranked_resumes.csv"

REQUIRED_PATTERNS = [
    r"Python",
    r"machine learning",
    r"REST ?API",
    r"Linux",
    r"data structures",
    r"problem-solving",
    r"system design"
]

def score_resume(text, patterns):
    score = 0
    for pat in patterns:
        if re.search(pat, text, re.IGNORECASE):
            score += 1
    return score

def run(resume_dir="data/resumes", jd_file="data/job_description.txt", output_path="output/results/regex_ranked.csv", topk=None):
    resumes = []
    resume_names = []
    scores = []
    for file in os.listdir(resume_dir):
        path = os.path.join(resume_dir, file)
        resume_names.append(file)
        text = extract_text_from_file(path)
        resumes.append(text)
        scores.append(score_resume(text, REQUIRED_PATTERNS))
    # Sort by score descending
    ranked = sorted(zip(resume_names, scores), key=lambda x: x[1], reverse=True)
    if topk is not None:
        ranked = ranked[:topk]
    ranked_names, ranked_scores = zip(*ranked) if ranked else ([],[])
    save_ranked_results(ranked_names, ranked_scores, output_path)
