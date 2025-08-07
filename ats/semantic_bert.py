# BERT-based semantic matching
from transformers import BertTokenizer, BertModel
from utils.extract_text import extract_text_from_file
from utils.scoring_utils import rank_documents
from utils.file_utils import save_ranked_results
import torch
import os
import numpy as np

INPUT_DIR = "data/resumes"
JD_FILE = "data/jd.txt"
OUTPUT_FILE = "outputs/bert/ranked_resumes.csv"
MODEL_NAME = "bert-base-uncased"

def get_embedding(text, tokenizer, model):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
    return outputs.last_hidden_state.mean(dim=1).squeeze().numpy()

def run(resume_dir="data/resumes", jd_file="data/job_description.txt", output_path="output/results/bert_ranked.csv", topk=None):
    resumes = []
    resume_names = []
    for file in os.listdir(resume_dir):
        path = os.path.join(resume_dir, file)
        resume_names.append(file)
        resumes.append(extract_text_from_file(path))

    with open(jd_file, "r") as f:
        jd = f.read()

    tokenizer = BertTokenizer.from_pretrained(MODEL_NAME)
    model = BertModel.from_pretrained(MODEL_NAME)
    all_docs = resumes + [jd]
    vectors = [get_embedding(doc, tokenizer, model) for doc in all_docs]
    resume_vecs = np.stack(vectors[:-1])
    jd_vec = np.expand_dims(vectors[-1], axis=0)
    
    ranked_idx, scores = rank_documents(resume_vecs, jd_vec)
    ranked_names = [resume_names[i] for i in ranked_idx]
    ranked_scores = [scores[i][0] for i in ranked_idx]
    if topk is not None:
        ranked_names = ranked_names[:topk]
        ranked_scores = ranked_scores[:topk]
    save_ranked_results(ranked_names, ranked_scores, output_path)
