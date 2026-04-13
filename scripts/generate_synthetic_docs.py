#!/usr/bin/env python3
"""
Generate 500K synthetic documents for testing semantic search.
Run: python scripts/generate_synthetic_docs.py
"""

import pandas as pd
import numpy as np
from faker import Faker
import json
import os
import sys
from tqdm import tqdm

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

fake = Faker()

# Templates for different categories
TEMPLATES = {
    'technology': [
        "{} is revolutionizing the tech industry with {}.",
        "New breakthrough in {} enables {} to achieve {}.",
        "Developers are using {} to build {} applications."
    ],
    'science': [
        "Research shows that {} leads to {}.",
        "Scientists discovered that {} can {}.",
        "The experiment demonstrated {} with significant results."
    ],
    'business': [
        "Companies are adopting {} to increase {}.",
        "Market analysis shows growth in {} sector.",
        "Strategic implementation of {} leads to better {}."
    ],
    'health': [
        "New study reveals {} benefits for {}.",
        "Doctors recommend {} for treating {}.",
        "Healthcare innovation in {} improves patient {}."
    ],
    'education': [
        "Students learn better with {} technology.",
        "Educational institutions are implementing {} for {}.",
        "Research shows {} improves learning outcomes."
    ],
    'sports': [
        "Athletes are using {} to enhance {}.",
        "New training method {} shows promise in {}.",
        "Team {} achieved victory through {}."
    ]
}

TECH_TERMS = ['AI', 'machine learning', 'cloud computing', 'blockchain', 'IoT', '5G', 'quantum']
SCIENCE_TERMS = ['quantum mechanics', 'photosynthesis', 'evolution', 'gravity', 'DNA', 'climate']
BUSINESS_TERMS = ['productivity', 'efficiency', 'ROI', 'customer satisfaction', 'innovation']
HEALTH_TERMS = ['immunity', 'wellness', 'treatment', 'prevention', 'therapy', 'recovery']
EDUCATION_TERMS = ['engagement', 'retention', 'understanding', 'skills', 'knowledge']
SPORTS_TERMS = ['performance', 'strength', 'endurance', 'agility', 'recovery']

def generate_document(doc_id):
    """Generate a single synthetic document"""
    category = np.random.choice(list(TEMPLATES.keys()))
    
    # Choose appropriate terms based on category
    if category == 'technology':
        terms = TECH_TERMS
    elif category == 'science':
        terms = SCIENCE_TERMS
    elif category == 'business':
        terms = BUSINESS_TERMS
    elif category == 'health':
        terms = HEALTH_TERMS
    elif category == 'education':
        terms = EDUCATION_TERMS
    else:
        terms = SPORTS_TERMS
    
    template = np.random.choice(TEMPLATES[category])
    term1 = np.random.choice(terms)
    term2 = np.random.choice(terms)
    term3 = np.random.choice(terms)
    
    content = template.format(term1, term2, term3)
    content += " " + fake.paragraph(nb_sentences=3)
    
    return {
        'id': doc_id,
        'title': fake.sentence(nb_words=6).rstrip('.'),
        'content': content,
        'category': category,
        'metadata': json.dumps({
            'source': 'synthetic',
            'doc_length': len(content),
            'generated_by': 'generate_synthetic_docs.py'
        })
    }

def generate_documents(num_docs=500000, batch_size=10000, output_path=None):
    """Generate synthetic documents in batches"""
    if output_path is None:
        output_path = os.path.join('backend', 'app', 'data', 'raw_documents', 'synthetic_docs.csv')
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"Generating {num_docs:,} synthetic documents...")
    print(f"Output path: {output_path}")
    
    all_docs = []
    
    for i in tqdm(range(0, num_docs, batch_size), desc="Generating batches"):
        batch_docs = []
        for j in range(batch_size):
            doc_id = i + j
            if doc_id >= num_docs:
                break
            batch_docs.append(generate_document(doc_id))
        
        all_docs.extend(batch_docs)
        
        # Save intermediate results
        if len(all_docs) % 50000 == 0:
            df = pd.DataFrame(all_docs)
            df.to_csv(output_path, index=False)
            print(f"\nSaved {len(all_docs):,} documents")
    
    # Final save
    df = pd.DataFrame(all_docs)
    df.to_csv(output_path, index=False)
    print(f"\n✅ Successfully generated {len(all_docs):,} documents")
    print(f"File saved to: {output_path}")
    
    return df

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--num', type=int, default=500000, help='Number of documents to generate')
    parser.add_argument('--batch', type=int, default=10000, help='Batch size')
    args = parser.parse_args()
    
    generate_documents(args.num, args.batch)