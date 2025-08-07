import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def rank_documents(vectorized_resumes, jd_vector):
    similarities = cosine_similarity(vectorized_resumes, jd_vector)
    ranked_indices = np.argsort(similarities.flatten())[::-1]
    return ranked_indices, similarities
