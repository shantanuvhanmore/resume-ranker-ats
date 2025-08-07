# SBERT-based semantic matching
from sentence_transformers import SentenceTransformer
from utils.extract_text import extract_text_from_file
from utils.scoring_utils import rank_documents
from utils.file_utils import save_ranked_results
import os
import numpy as np

INPUT_DIR = "data/resumes"
JD_FILE = "data/jd.txt"
OUTPUT_FILE = "outputs/sbert/ranked_resumes.csv"
MODEL_NAME = "all-MiniLM-L6-v2"

def run(resume_dir="data/resumes", jd_file="data/job_description.txt", output_path="output/results/sbert_ranked.csv", topk=None):
    resumes = []
    resume_names = []
    for file in os.listdir(resume_dir):
        path = os.path.join(resume_dir, file)
        resume_names.append(file)
        resumes.append(extract_text_from_file(path))

    with open(jd_file, "r") as f:
        jd = f.read()

    model = SentenceTransformer(MODEL_NAME)
    all_docs = resumes + [jd]
    vectors = model.encode(all_docs)
    resume_vecs = np.array(vectors[:-1])
    jd_vec = np.array([vectors[-1]])
    
    ranked_idx, scores = rank_documents(resume_vecs, jd_vec)
    ranked_names = [resume_names[i] for i in ranked_idx]
    ranked_scores = [scores[i][0] for i in ranked_idx]
    if topk is not None:
        ranked_names = ranked_names[:topk]
        ranked_scores = ranked_scores[:topk]
    save_ranked_results(ranked_names, ranked_scores, output_path)
