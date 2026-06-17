import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os


class TechStackRecommender:
    
    def __init__(self, data_path="data/raw_skills.csv"):
        self.data_path = data_path
        self.df = None
        self.tfidf_matrix = None
        self.vectorizer = None
        self.load_data()
        self.prepare_features()
        
    def load_data(self):
        try:
            self.df = pd.read_csv(self.data_path)
            print(f"Loaded {len(self.df)} job roles")
        except:
            print("Creating sample data...")
            self.create_sample_data()
            
    def create_sample_data(self):
        data = {
            'role': ['Data Scientist', 'ML Engineer', 'Cloud Architect', 
                    'Full Stack Developer', 'Backend Developer', 'Frontend Developer'],
            'skills': [
                'Python SQL Machine Learning Statistics',
                'Python TensorFlow PyTorch MLOps',
                'AWS Azure GCP Cloud Computing',
                'JavaScript React Node.js Python',
                'Java Python Spring Boot Docker',
                'JavaScript React HTML CSS'
            ],
            'description': [
                'Analyzes complex data',
                'Builds ML models',
                'Designs cloud infrastructure',
                'Builds web applications',
                'Creates server applications',
                'Creates user interfaces'
            ]
        }
        self.df = pd.DataFrame(data)
        os.makedirs('data', exist_ok=True)
        self.df.to_csv(self.data_path, index=False)
        
    def prepare_features(self):
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df['skills'])
        
    def get_recommendations(self, skills, top_n=3):
        user_vector = self.vectorizer.transform([' '.join(skills)])
        scores = cosine_similarity(user_vector, self.tfidf_matrix).flatten()
        indices = np.argsort(scores)[::-1][:top_n]
        
        results = []
        for idx in indices:
            results.append({
                'role': self.df.iloc[idx]['role'],
                'skills': self.df.iloc[idx]['skills'],
                'description': self.df.iloc[idx]['description'],
                'score': scores[idx]
            })
        return results