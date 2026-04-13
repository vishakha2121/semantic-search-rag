-- Migration 002: Create query_logs table
-- Version: 1.0
-- Date: 2024-01-01

-- Up migration
CREATE TABLE IF NOT EXISTS query_logs (
    id SERIAL PRIMARY KEY,
    query_text TEXT NOT NULL,
    search_type VARCHAR(20) NOT NULL,
    relevance_score FLOAT,
    retrieved_doc_ids INTEGER[],
    response_time_ms FLOAT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create index on search_type for faster filtering
CREATE INDEX IF NOT EXISTS idx_query_logs_search_type ON query_logs(search_type);

-- Down migration (rollback)
-- DROP TABLE IF EXISTS query_logs;