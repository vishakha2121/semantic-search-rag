import pandas as pd
import random

categories = {
    "technology": [
        "Machine learning algorithms enable computers to learn from data.",
        "Artificial intelligence is transforming industries worldwide.",
        "Deep learning uses neural networks with many layers.",
        "Natural language processing helps machines understand human language.",
        "Computer vision allows machines to see and interpret images."
    ],
    "science": [
        "Quantum computing leverages superposition and entanglement.",
        "Climate change research shows rising global temperatures.",
        "CRISPR gene editing can modify DNA with precision.",
        "Dark matter constitutes most of the universe's mass.",
        "Vaccines train the immune system to fight diseases."
    ],
    "business": [
        "Data-driven decision making improves company performance.",
        "Supply chain optimization reduces costs and delays.",
        "Customer relationship management builds loyalty.",
        "Agile methodology accelerates software delivery.",
        "Mergers and acquisitions require careful strategic planning."
    ],
    "health": [
        "Telemedicine expands access to healthcare services.",
        "Wearable devices monitor vital signs continuously.",
        "Personalized medicine tailors treatment to genetic profiles.",
        "Mental health apps provide therapy and support.",
        "Vaccination campaigns prevent infectious disease outbreaks."
    ]
}

docs = []
doc_id = 1
for cat, texts in categories.items():
    for text in texts:
        for _ in range(50):  # 50 variations per base text
            docs.append({
                "id": doc_id,
                "title": f"{cat.title()} article about {text[:30]}",
                "content": text + " " + " ".join(random.sample(text.split(), min(5, len(text.split())))),
                "category": cat
            })
            doc_id += 1

df = pd.DataFrame(docs[:1000])
df.to_csv("app/data/raw_documents/good_docs.csv", index=False)
print(f"Generated {len(df)} category-rich documents")