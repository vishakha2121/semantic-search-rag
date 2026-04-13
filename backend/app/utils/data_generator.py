import pandas as pd
import numpy as np
from faker import Faker
import json
import os

fake = Faker()

def generate_synthetic_documents(num_docs: int = 500000, save_path: str = "app/data/raw_documents/synthetic_docs.csv"):
    """Generate synthetic documents for testing"""
    
    categories = ['technology', 'science', 'business', 'health', 'education', 'sports']
    
    documents = []
    for i in range(num_docs):
        if i % 10000 == 0:
            print(f"Generated {i}/{num_docs} documents")
        
        category = np.random.choice(categories)
        
        # Generate realistic content based on category
        if category == 'technology':
            content = f"{fake.sentence()} {fake.sentence()} about AI and machine learning. {fake.paragraph()}"
        elif category == 'science':
            content = f"Research shows {fake.sentence()}. {fake.paragraph()} about scientific discovery."
        else:
            content = fake.paragraph()
        
        doc = {
            'id': i,
            'title': fake.sentence(),
            'content': content,
            'category': category,
            'metadata': json.dumps({'source': 'synthetic', 'length': len(content)})
        }
        documents.append(doc)
    
    df = pd.DataFrame(documents)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    df.to_csv(save_path, index=False)
    print(f"Saved {num_docs} documents to {save_path}")

if __name__ == "__main__":
    generate_synthetic_documents(500000)