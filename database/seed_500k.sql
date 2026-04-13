-- This is a sample SQL seed file
-- For 500K documents, use Python script instead (more efficient)

-- Insert sample categories
INSERT INTO documents (title, content, category) VALUES
('Introduction to Machine Learning', 'Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed...', 'technology'),
('Deep Learning Fundamentals', 'Deep learning uses neural networks with multiple layers to progressively extract higher-level features from raw input...', 'technology'),
('Natural Language Processing Basics', 'NLP combines computational linguistics with machine learning to process and analyze large amounts of natural language data...', 'technology'),
('Computer Vision Applications', 'Computer vision enables computers to derive meaningful information from digital images, videos, and other visual inputs...', 'technology'),
('Reinforcement Learning Explained', 'Reinforcement learning is an area of machine learning concerned with how intelligent agents ought to take actions in an environment...', 'technology'),
('Quantum Computing Breakthroughs', 'Quantum computing harnesses the phenomena of quantum mechanics to deliver a huge leap forward in computation capability...', 'science'),
('Climate Change Research', 'Recent studies show accelerated warming patterns requiring immediate global action to reduce carbon emissions...', 'science'),
('Business Strategy in Digital Age', 'Modern businesses must adapt to digital transformation by leveraging data analytics and AI-driven insights...', 'business'),
('Healthcare Innovation Trends', 'Telemedicine and AI diagnostics are revolutionizing patient care and medical research capabilities...', 'health'),
('Education Technology Advances', 'EdTech platforms are transforming how students learn with personalized adaptive learning systems...', 'education');

-- Note: For actual 500K documents, use the Python data generator
-- This SQL file is for schema reference only