# 📄 resume-ranker-ats

> Learn to build real-world NLP pipelines for resume shortlisting using multiple ATS techniques.

---

## 🚀 Project Overview

This project demonstrates **how AI/ML-powered Applicant Tracking Systems (ATS)** can be built to rank resumes based on a given job description (JD). It simulates real-world recruitment scenarios using three common ATS methods:

### 🔍 Implemented ATS Techniques:
| ATS Method | Description |
|-----------|-------------|
| **1. Keyword Matching (CountVectorizer)** | Compares frequency of important words in resume and JD |
| **2. TF-IDF Based Matching** | Weights words based on importance and frequency across documents |
| **3. Weighted Skill Scoring** | Matches predefined skill sets from the JD with resume content using custom logic |

Each method shows how resumes can be filtered or ranked depending on recruiter needs.

---

## 🎯 Why This Project?

- ✅ Practice end-to-end **real-world NLP pipeline**
- ✅ Understand **how resumes are parsed and scored**
- ✅ Explore **feature extraction techniques (CountVectorizer, TF-IDF)**
- ✅ Build **custom scoring logic for domain-specific use-cases**
- ✅ Improve **portfolio for AI/NLP or ML Engineer roles**
- ✅ Answer tough interview questions like:
  - _How would you automate resume shortlisting?_
  - _Can you explain how ATS systems work?_
  - _What are limitations of keyword-based filtering?_

---

## 🧠 Learning Outcomes

- How ATS filters work using NLP
- Pros and cons of rule-based vs statistical methods
- How to structure Python projects for production-ready NLP pipelines
- Tradeoffs in skill-based matching logic
- Design decisions to explain in interviews or case studies

---

## 🧪 Demo Outputs

| ATS Type | Output |
|----------|--------|
| **CountVectorizer** | `countvectorizer_output.csv` – scores based on keyword frequency |
| **TF-IDF** | `tfidf_output.csv` – better weighting, avoids overfitting to frequent words |
| **Weighted Scoring** | `weighted_score_output.csv` – ranks resumes based on core skill relevance |

> 📸 **Screenshots Section:** _Add visuals here for better understanding (coming soon)_

---

## 🧾 Folder Structure

```bash
resume-ranker-ats/
├── data/
│   ├── resumes/                # Sample resumes (PDFs)
│   ├── jd.txt                  # Job description text
│   └── keywords.json           # Custom skill keywords for scoring
│
├── outputs/
│   ├── tfidf_output.csv
│   ├── countvectorizer_output.csv
│   └── weighted_score_output.csv
│
├── scripts/
│   ├── tfidf_ranker.py
│   ├── countvectorizer_ranker.py
│   └── weighted_score_ranker.py
│
├── notebook/
│   ├── Keyword_ATS_CountVectorizer.ipynb
│   ├── Keyword_ATS_TFIDF.ipynb
│   └── Weighted_Skill_Scoring_ATS.ipynb
│
├── README.md
├── requirements.txt
└── .gitignore
⚙️ Setup Instructions
bash
Copy
Edit
# 1. Clone the repo
git clone https://github.com/<your-username>/resume-ranker-ats.git
cd resume-ranker-ats

# 2. Create a virtual environment
python -m venv venv

# 3. Activate the virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the ATS scripts
python scripts/tfidf_ranker.py
python scripts/countvectorizer_ranker.py
python scripts/weighted_score_ranker.py
📚 Additional Notes
All resume parsing is done via pdfminer to extract text.

You can modify the keywords.json and jd.txt to test different jobs.

Resumes can be added in .pdf format in the data/resumes/ folder.

🧰 Requirements
text
Copy
Edit
nltk
scikit-learn
pdfminer.six
docx2txt
tabulate
spacy
Install via:

bash
Copy
Edit
pip install -r requirements.txt
🏁 What's Next?
 Add UI to allow HR to upload JD and resumes

 Add semantic matching using sentence embeddings (SBERT)

 Add a Flask/Streamlit dashboard

🙌 Credits
Built with ❤️ to simulate ATS scoring logic for learning, showcasing, and interviews.

Ready to deploy or integrate with larger HR pipelines.