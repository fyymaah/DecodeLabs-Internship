 Tech Stack Recommender

Project Overview

This project was developed as part of the DecodeLabs AI Internship Program. It is a content-based recommendation system that suggests suitable technology careers based on a user's technical skills.

The system uses Natural Language Processing (NLP) techniques and similarity matching to recommend job roles that best align with a user's skill set.



Objective

To build a recommendation system that:

- Accepts user skills as input
- Analyzes skill similarity
- Recommends relevant job roles
- Demonstrates the fundamentals of AI recommendation logic



Technologies Used

- Python
- Pandas
- Scikit-learn



AI Concepts Used

TF-IDF Vectorization

Converts textual skill data into numerical feature vectors.

Cosine Similarity

Measures similarity between user skills and job role requirements.

Content-Based Filtering

Generates recommendations based on the similarity of skills and attributes.



Project Structure

project3_recommender/
├── data/
│   └── raw_skills.csv
├── recommender.py
├── main.py
└── README.md



Dataset

The dataset contains:

- Job Role
- Required Skills
- Role Description

Sample Roles

- Data Scientist
- Machine Learning Engineer
- Cloud Architect
- Full Stack Developer
- Backend Developer
- Frontend Developer
- DevOps Engineer
- Mobile Developer
- AI Researcher
- Data Engineer



How It Works

Step 1: User Input

The user enters at least three technical skills.

Example:

Python, SQL, Machine Learning

Step 2: Feature Extraction

The skills are transformed into TF-IDF vectors.

Step 3: Similarity Calculation

Cosine Similarity is used to compare user skills with job-role skill sets.

Step 4: Recommendation Generation

The system ranks job roles based on similarity scores and returns the Top 3 recommendations.



Installation

Install required packages:

pip install -r requirements.txt



Run the Project

python main.py



Sample Output

RECOMMENDED JOB ROLES

1. Data Scientist
   Match: 82.50%

2. Machine Learning Engineer
   Match: 76.30%

3. Data Engineer
   Match: 69.80%



Learning Outcomes

- Recommendation Systems
- Natural Language Processing Basics
- TF-IDF Vectorization
- Cosine Similarity
- Content-Based Filtering
- Data Processing with Python


Conclusion

This project demonstrates how Artificial Intelligence can be used to recommend suitable career paths based on user skills. By combining TF-IDF Vectorization and Cosine Similarity, the system provides relevant and personalized job recommendations.


Author

Developed as part of the DecodeLabs AI Internship Program.