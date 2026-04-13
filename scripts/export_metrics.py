#!/usr/bin/env python3
"""
Export evaluation metrics to CSV for analysis.
Run: python scripts/export_metrics.py
"""

import sys
import os
import pandas as pd
import json
from sqlalchemy import create_engine
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.config import config
from backend.app.database import SessionLocal
from backend.app.models import QueryLog, EvaluationResult

def export_query_logs(output_path='exports/query_logs.csv'):
    """Export query logs to CSV"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    db = SessionLocal()
    try:
        logs = db.query(QueryLog).all()
        
        data = []
        for log in logs:
            data.append({
                'id': log.id,
                'query_text': log.query_text,
                'search_type': log.search_type,
                'relevance_score': log.relevance_score,
                'retrieved_doc_ids': log.retrieved_doc_ids,
                'response_time_ms': log.response_time_ms,
                'created_at': log.created_at
            })
        
        df = pd.DataFrame(data)
        df.to_csv(output_path, index=False)
        print(f"✅ Exported {len(data)} query logs to {output_path}")
        return df
        
    finally:
        db.close()

def export_evaluation_results(output_path='exports/evaluation_results.csv'):
    """Export evaluation results to CSV"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    db = SessionLocal()
    try:
        results = db.query(EvaluationResult).all()
        
        data = []
        for result in results:
            data.append({
                'id': result.id,
                'method': result.method,
                'map_score': result.map_score,
                'ndcg_score': result.ndcg_score,
                'recall_at_10': result.recall_at_10,
                'precision_at_10': result.precision_at_10,
                'evaluated_at': result.evaluated_at
            })
        
        df = pd.DataFrame(data)
        df.to_csv(output_path, index=False)
        print(f"✅ Exported {len(data)} evaluation results to {output_path}")
        return df
        
    finally:
        db.close()

def generate_summary_report():
    """Generate summary statistics report"""
    db = SessionLocal()
    try:
        # Query statistics
        total_queries = db.query(QueryLog).count()
        semantic_queries = db.query(QueryLog).filter(QueryLog.search_type == 'semantic').count()
        tfidf_queries = db.query(QueryLog).filter(QueryLog.search_type == 'tfidf').count()
        
        # Average response times
        from sqlalchemy import func
        avg_semantic_time = db.query(func.avg(QueryLog.response_time_ms)).filter(QueryLog.search_type == 'semantic').scalar()
        avg_tfidf_time = db.query(func.avg(QueryLog.response_time_ms)).filter(QueryLog.search_type == 'tfidf').scalar()
        
        # Average relevance scores
        avg_semantic_relevance = db.query(func.avg(QueryLog.relevance_score)).filter(QueryLog.search_type == 'semantic').scalar()
        avg_tfidf_relevance = db.query(func.avg(QueryLog.relevance_score)).filter(QueryLog.search_type == 'tfidf').scalar()
        
        summary = {
            'generated_at': datetime.now().isoformat(),
            'total_queries': total_queries,
            'semantic_queries': semantic_queries,
            'tfidf_queries': tfidf_queries,
            'avg_semantic_response_ms': float(avg_semantic_time) if avg_semantic_time else 0,
            'avg_tfidf_response_ms': float(avg_tfidf_time) if avg_tfidf_time else 0,
            'avg_semantic_relevance': float(avg_semantic_relevance) if avg_semantic_relevance else 0,
            'avg_tfidf_relevance': float(avg_tfidf_relevance) if avg_tfidf_relevance else 0
        }
        
        # Calculate improvement
        if summary['avg_tfidf_relevance'] > 0:
            improvement = ((summary['avg_semantic_relevance'] - summary['avg_tfidf_relevance']) 
                          / summary['avg_tfidf_relevance']) * 100
            summary['improvement_percentage'] = improvement
        
        # Save summary
        with open('exports/summary_report.json', 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"\n📊 Summary Report:")
        print(f"   Total Queries: {total_queries}")
        print(f"   Semantic Search Avg: {summary['avg_semantic_relevance']:.3f}")
        print(f"   TF-IDF Search Avg: {summary['avg_tfidf_relevance']:.3f}")
        print(f"   Improvement: {summary.get('improvement_percentage', 0):.1f}%")
        
        return summary
        
    finally:
        db.close()

if __name__ == "__main__":
    print("Exporting metrics...")
    export_query_logs()
    export_evaluation_results()
    generate_summary_report()
    print("\n✅ Export complete!")