"""
Job Matching Engine
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from ml_engine.preprocessing.text_preprocessor import TextPreprocessor

class JobMatcher:
    """Match resumes with job descriptions"""
    
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 2)
        )
    
    def calculate_similarity(self, resume_text, job_text):
        """Calculate similarity between resume and job"""
        # Preprocess texts
        resume_processed = self.preprocessor.preprocess(resume_text)
        job_processed = self.preprocessor.preprocess(job_text)
        
        # Vectorize
        try:
            tfidf_matrix = self.vectorizer.fit_transform([resume_processed, job_processed])
            
            # Calculate cosine similarity
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            
            # Convert to percentage
            score = round(similarity * 100, 2)
            
            return {
                'score': score,
                'details': {
                    'similarity': similarity,
                    'match_level': self._get_match_level(score)
                }
            }
        except Exception as e:
            print(f"Error calculating similarity: {e}")
            return {
                'score': 0,
                'details': {'error': str(e)}
            }
    
    def _get_match_level(self, score):
        """Get match level based on score"""
        if score >= 80:
            return 'Excellent'
        elif score >= 70:
            return 'Very Good'
        elif score >= 60:
            return 'Good'
        elif score >= 50:
            return 'Fair'
        else:
            return 'Poor'
