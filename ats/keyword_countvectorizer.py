# CountVectorizer resume matcher
from sklearn.feature_extraction.text import CountVectorizer
from utils.extract_text import extract_text_from_file
from utils.scoring_utils import rank_documents
from utils.file_utils import save_ranked_results
import os

def run(resume_dir="data/resumes", jd_file="data/job_description.txt", output_path="output/results/countvectorizer_ranked.csv", topk=None):
    resumes = []
    resume_names = []
    for file in os.listdir(resume_dir):
        path = os.path.join(resume_dir, file)
        resume_names.append(file)
        resumes.append(extract_text_from_file(path))

    with open(jd_file, "r") as f:
        jd = f.read()

    vectorizer = CountVectorizer()
    all_docs = resumes + [jd]
    vectors = vectorizer.fit_transform(all_docs)
    resume_vecs = vectors[:-1]
    jd_vec = vectors[-1]
    
    ranked_idx, scores = rank_documents(resume_vecs, jd_vec)
    ranked_names = [resume_names[i] for i in ranked_idx]
    ranked_scores = [scores[i][0] for i in ranked_idx]
    if topk is not None:
        ranked_names = ranked_names[:topk]
        ranked_scores = ranked_scores[:topk]
    save_ranked_results(ranked_names, ranked_scores, output_path)
