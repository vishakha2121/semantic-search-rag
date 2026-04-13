-- Migration 003: Add performance indexes
-- Version: 1.0
-- Date: 2024-01-01

-- Up migration
-- Index on category for filtering
CREATE INDEX IF NOT EXISTS idx_documents_category ON documents(category);

-- Index on created_at for time-based queries
CREATE INDEX IF NOT EXISTS idx_documents_created_at ON documents(created_at);
CREATE INDEX IF NOT EXISTS idx_query_logs_created_at ON query_logs(created_at);

-- Composite index for common query patterns
CREATE INDEX IF NOT EXISTS idx_documents_category_created ON documents(category, created_at);

-- Partial index for highly relevant documents (example)
-- CREATE INDEX IF NOT EXISTS idx_high_relevance ON query_logs(relevance_score) WHERE relevance_score > 0.8;

-- Down migration (rollback)
-- DROP INDEX IF EXISTS idx_documents_category;
-- DROP INDEX IF EXISTS idx_documents_created_at;
-- DROP INDEX IF EXISTS idx_query_logs_created_at;
-- DROP INDEX IF EXISTS idx_documents_category_created;