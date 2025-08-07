# Weighted skill-based scoring
from utils.extract_text import extract_text_from_file
from utils.file_utils import save_ranked_results, load_keywords
import os
import re

INPUT_DIR = "data/resumes"
KEYWORDS_FILE = "data/keywords.json"
OUTPUT_FILE = "outputs/weighted/ranked_resumes.csv"

def score_resume(text, keywords):
    score = 0
    for kw, weight in keywords.items():
        if re.search(kw, text, re.IGNORECASE):
            score += weight
    return score

def run(resume_dir="data/resumes", jd_file="data/job_description.txt", output_path="output/results/weighted_ranked.csv", topk=None):
    resumes = []
    resume_names = []
    scores = []
    keywords = load_keywords(KEYWORDS_FILE)
    for file in os.listdir(resume_dir):
        path = os.path.join(resume_dir, file)
        resume_names.append(file)
        text = extract_text_from_file(path)
        resumes.append(text)
        scores.append(score_resume(text, keywords))
    # Sort by score descending
    ranked = sorted(zip(resume_names, scores), key=lambda x: x[1], reverse=True)
    if topk is not None:
        ranked = ranked[:topk]
    ranked_names, ranked_scores = zip(*ranked) if ranked else ([],[])
    save_ranked_results(ranked_names, ranked_scores, output_path)
