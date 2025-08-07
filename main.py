# Entry script for Resume Ranker ATS
import sys
import argparse
import pandas as pd

METHODS = {
    "tfidf": ("TF-IDF", "ats.keyword_tfidf"),
    "count": ("CountVectorizer", "ats.keyword_countvectorizer"),
    "sbert": ("SBERT", "ats.semantic_sbert"),
    "bert": ("BERT", "ats.semantic_bert"),
    "regex": ("Regex", "ats.regex_rule_based"),
    "weighted": ("Weighted", "ats.weighted_scorer")
}

def main():
    parser = argparse.ArgumentParser(description="Resume Ranker ATS")
    parser.add_argument("--method", required=True, choices=METHODS.keys(), help="ATS method to use")
    parser.add_argument("--resumes", default="data/resumes", help="Folder with resumes (PDF/DOCX)")
    parser.add_argument("--jd", default="data/jd.txt", help="Job description file")
    parser.add_argument("--output", default=None, help="Output CSV file (default: output/results/<method>_ranked.csv)")
    parser.add_argument("--topk", type=int, default=None, help="Number of top resumes to save (default: all)")
    args = parser.parse_args()

    method_name, module_name = METHODS[args.method]
    print(f"Running {method_name} resume ranking...")
    mod = __import__(module_name, fromlist=["run"])
    output_path = args.output or f"outputs/results/{args.method}_ranked.csv"
    try:
        mod.run(args.resumes, args.jd, output_path, args.topk)
    except TypeError:
        mod.run()
    # Print top 10 rows of output CSV
    try:
        df = pd.read_csv(output_path)
        print(df.head(10))
    except Exception as e:
        print(f"Could not read output CSV: {e}")
    print("Done.")

if __name__ == "__main__":
    main()
