#!/usr/bin/env python3
"""
Benchmark search performance for both semantic and TF-IDF search.
Run: python scripts/benchmark_search.py
"""

import requests
import time
import statistics
import json
import sys
import os
from tqdm import tqdm

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Test queries for benchmarking
TEST_QUERIES = [
    "machine learning",
    "artificial intelligence",
    "data science",
    "neural networks",
    "deep learning",
    "natural language processing",
    "computer vision",
    "reinforcement learning",
    "quantum computing",
    "cloud computing",
    "blockchain technology",
    "cybersecurity",
    "internet of things",
    "robotics",
    "virtual reality",
    "augmented reality",
    "big data analytics",
    "edge computing",
    "serverless architecture",
    "microservices"
]

def benchmark_search(search_type, num_runs=5):
    """Benchmark a search method"""
    results = {
        'response_times': [],
        'result_counts': [],
        'status_codes': []
    }
    
    for query in tqdm(TEST_QUERIES, desc=f"Benchmarking {search_type}"):
        for _ in range(num_runs):
            start_time = time.time()
            
            try:
                response = requests.post(
                    f'http://localhost:8000/api/v1/search/{search_type}',
                    json={'query': query, 'top_k': 10},
                    timeout=30
                )
                
                response_time = (time.time() - start_time) * 1000
                results['response_times'].append(response_time)
                results['status_codes'].append(response.status_code)
                
                if response.status_code == 200:
                    data = response.json()
                    results['result_counts'].append(len(data.get('results', [])))
                    
            except Exception as e:
                print(f"Error: {e}")
                results['response_times'].append(None)
                results['status_codes'].append(500)
    
    return results

def calculate_statistics(times):
    """Calculate statistics from response times"""
    valid_times = [t for t in times if t is not None]
    
    if not valid_times:
        return None
    
    return {
        'min': min(valid_times),
        'max': max(valid_times),
        'mean': statistics.mean(valid_times),
        'median': statistics.median(valid_times),
        'std_dev': statistics.stdev(valid_times) if len(valid_times) > 1 else 0,
        'p95': sorted(valid_times)[int(len(valid_times) * 0.95)],
        'p99': sorted(valid_times)[int(len(valid_times) * 0.99)]
    }

def main():
    print("=" * 60)
    print("SEARCH BENCHMARK")
    print("=" * 60)
    
    # Check if backend is running
    try:
        requests.get('http://localhost:8000/health', timeout=5)
        print("✅ Backend is running")
    except:
        print("❌ Backend is not running. Start it first: uvicorn app.main:app --reload")
        return
    
    # Run benchmarks
    print("\n📊 Running benchmarks...")
    
    semantic_results = benchmark_search('semantic')
    tfidf_results = benchmark_search('tfidf')
    
    # Calculate statistics
    semantic_stats = calculate_statistics(semantic_results['response_times'])
    tfidf_stats = calculate_statistics(tfidf_results['response_times'])
    
    # Display results
    print("\n" + "=" * 60)
    print("BENCHMARK RESULTS")
    print("=" * 60)
    
    print("\n📈 Semantic Search:")
    if semantic_stats:
        print(f"   Mean: {semantic_stats['mean']:.2f} ms")
        print(f"   Median: {semantic_stats['median']:.2f} ms")
        print(f"   P95: {semantic_stats['p95']:.2f} ms")
        print(f"   P99: {semantic_stats['p99']:.2f} ms")
        print(f"   Std Dev: {semantic_stats['std_dev']:.2f} ms")
    
    print("\n📉 TF-IDF Search:")
    if tfidf_stats:
        print(f"   Mean: {tfidf_stats['mean']:.2f} ms")
        print(f"   Median: {tfidf_stats['median']:.2f} ms")
        print(f"   P95: {tfidf_stats['p95']:.2f} ms")
        print(f"   P99: {tfidf_stats['p99']:.2f} ms")
        print(f"   Std Dev: {tfidf_stats['std_dev']:.2f} ms")
    
    # Success rate
    semantic_success = sum(1 for code in semantic_results['status_codes'] if code == 200)
    tfidf_success = sum(1 for code in tfidf_results['status_codes'] if code == 200)
    
    print(f"\n✅ Success Rate:")
    print(f"   Semantic: {semantic_success}/{len(semantic_results['status_codes'])} ({100 * semantic_success / len(semantic_results['status_codes']):.1f}%)")
    print(f"   TF-IDF: {tfidf_success}/{len(tfidf_results['status_codes'])} ({100 * tfidf_success / len(tfidf_results['status_codes']):.1f}%)")
    
    # Save results
    report = {
        'timestamp': time.time(),
        'semantic': semantic_stats,
        'tfidf': tfidf_stats,
        'num_queries': len(TEST_QUERIES),
        'runs_per_query': 5
    }
    
    with open('benchmark_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\n📁 Report saved to: benchmark_report.json")

if __name__ == "__main__":
    main()