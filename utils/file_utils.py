import os
import json
import pandas as pd

def save_ranked_results(resume_names, scores, output_path):
    df = pd.DataFrame({"Resume": resume_names, "Score": scores})
    df.to_csv(output_path, index=False)

def load_keywords(path):
    with open(path, "r") as f:
        return json.load(f)
