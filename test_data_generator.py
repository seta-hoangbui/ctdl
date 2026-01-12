"""
Test Data Generator cho AAPST Experiments
Dựa trên methodology trong paper (2009.02233v2)
"""

import random
import numpy as np
from typing import List, Tuple
import matplotlib.pyplot as plt


class TestDataGenerator:
    """Generate test queries theo phương pháp trong AAPST paper"""
    
    def __init__(self, n_keys: int, seed: int = 42):
        """
        Args:
            n_keys: Số lượng keys trong dataset (e.g., routes)
            seed: Random seed for reproducibility
        """
        self.n_keys = n_keys
        self.keys = list(range(1, n_keys + 1))  # Keys: 1, 2, ..., n
        random.seed(seed)
        np.random.seed(seed)
        
    def generate_queries(self, 
                        n_queries: int, 
                        p: float) -> List[int]:
        """
        Generate n_queries theo distribution parameter p
        
        Args:
            n_queries: Số lượng queries cần generate
            p: Distribution parameter [0, 1]
               - p=0: Uniform distribution
               - p=1: Exponential distribution  
               - 0<p<1: Mixed
        
        Returns:
            List of query keys
        """
        queries = []
        
        for _ in range(n_queries):
            if random.random() < p:
                # Exponential distribution
                key = self._sample_exponential()
            else:
                # Uniform distribution
                key = self._sample_uniform()
            queries.append(key)
            
        return queries
    
    def _sample_uniform(self) -> int:
        """Sample từ uniform distribution"""
        return random.choice(self.keys)
    
    def _sample_exponential(self) -> int:
        """
        Sample từ exponential distribution
        Key i có probability proportional to 2^(-i)
        
        Key 1: 50.0% probability
        Key 2: 25.0% probability
        Key 3: 12.5% probability
        Key 4: 6.25% probability
        ...
        """
        # Tạo probabilities theo exponential decay
        probabilities = np.array([0.5 ** i for i in range(1, self.n_keys + 1)])
        
        # Normalize để tổng = 1
        probabilities = probabilities / probabilities.sum()
        
        # Weighted random choice
        return np.random.choice(self.keys, p=probabilities)
    
    def get_true_distribution(self, p: float) -> np.ndarray:
        """
        Tính theoretical distribution của queries
        Useful để verify correctness
        """
        uniform_prob = 1.0 / self.n_keys
        exponential_probs = np.array([0.5 ** i for i in range(1, self.n_keys + 1)])
        exponential_probs = exponential_probs / exponential_probs.sum()
        
        # Mixed distribution
        true_probs = p * exponential_probs + (1 - p) * uniform_prob
        return true_probs
    
    def analyze_queries(self, queries: List[int]) -> dict:
        """
        Phân tích distribution của generated queries
        Để verify nó match với expected distribution
        """
        from collections import Counter
        
        counts = Counter(queries)
        total = len(queries)
        
        # Top-k most frequent keys
        top_10 = counts.most_common(10)
        
        # Calculate percentages
        percentages = {k: (v/total)*100 for k, v in counts.items()}
        
        return {
            'total_queries': total,
            'unique_keys_accessed': len(counts),
            'top_10': [(k, v, percentages[k]) for k, v, _ in 
                      [(k, v, 0) for k, v in top_10]],
            'counts': counts,
            'percentages': percentages
        }
    
    def plot_distribution(self, queries: List[int], p: float, 
                         save_path: str = None):
        """Visualize distribution của queries"""
        from collections import Counter
        
        counts = Counter(queries)
        
        # Sort by key
        sorted_keys = sorted(counts.keys())
        frequencies = [counts[k] for k in sorted_keys]
        
        # Theoretical distribution
        theoretical = self.get_true_distribution(p) * len(queries)
        
        plt.figure(figsize=(12, 5))
        
        # Subplot 1: Bar chart (first 50 keys for clarity)
        plt.subplot(1, 2, 1)
        x = sorted_keys[:50]
        y_actual = frequencies[:50]
        y_theory = theoretical[:50]
        
        plt.bar(x, y_actual, alpha=0.7, label='Actual')
        plt.plot(x, y_theory, 'r-', linewidth=2, label='Theoretical')
        plt.xlabel('Key')
        plt.ylabel('Frequency')
        plt.title(f'Query Distribution (p={p}, first 50 keys)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Subplot 2: Log-log plot (kiểm tra power-law)
        plt.subplot(1, 2, 2)
        # Sort by frequency (descending)
        sorted_freqs = sorted(frequencies, reverse=True)
        ranks = range(1, len(sorted_freqs) + 1)
        
        plt.loglog(ranks, sorted_freqs, 'b-', linewidth=2)
        plt.xlabel('Rank')
        plt.ylabel('Frequency')
        plt.title(f'Log-log plot (Zipf test, p={p})')
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150)
        plt.show()


def generate_paper_experiments():
    """
    Reproduce experiments từ paper:
    - n = 100, 1K, 10K, 100K
    - p = 0, 0.25, 0.5, 0.75, 1.0
    - 5 million queries per experiment
    """
    n_values = [100, 1000, 10000, 100000]
    p_values = [0, 0.25, 0.5, 0.75, 1.0]
    n_queries = 5_000_000
    
    results = {}
    
    for n in n_values:
        print(f"\n{'='*60}")
        print(f"Dataset size: n = {n}")
        print(f"{'='*60}")
        
        generator = TestDataGenerator(n)
        
        for p in p_values:
            print(f"\nGenerating queries for p = {p}...")
            
            queries = generator.generate_queries(n_queries, p)
            analysis = generator.analyze_queries(queries)
            
            print(f"  Total queries: {analysis['total_queries']:,}")
            print(f"  Unique keys accessed: {analysis['unique_keys_accessed']}/{n}")
            print(f"\n  Top 10 most frequent keys:")
            for rank, (key, count, pct) in enumerate(analysis['top_10'], 1):
                print(f"    {rank}. Key {key}: {count:,} queries ({pct:.2f}%)")
            
            # Save results
            results[(n, p)] = {
                'queries': queries,
                'analysis': analysis
            }
    
    return results


def routing_table_example():
    """
    Ví dụ cụ thể cho Routing Table:
    - 10,000 routes (typical enterprise router)
    - 90% exponential (realistic ISP traffic)
    - 1 million packets
    """
    print("\n" + "="*70)
    print("ROUTING TABLE EXAMPLE - Enterprise Router Simulation")
    print("="*70)
    
    n_routes = 10000
    p = 0.9  # 90% exponential traffic (realistic)
    n_packets = 1_000_000
    
    generator = TestDataGenerator(n_routes)
    
    print(f"\nConfiguration:")
    print(f"  Routes: {n_routes:,}")
    print(f"  Distribution: {int(p*100)}% exponential, {int((1-p)*100)}% uniform")
    print(f"  Packets to route: {n_packets:,}")
    
    # Generate traffic
    print(f"\nGenerating packet stream...")
    packets = generator.generate_queries(n_packets, p)
    
    # Analyze
    analysis = generator.analyze_queries(packets)
    
    print(f"\nTraffic Analysis:")
    print(f"  Unique destinations: {analysis['unique_keys_accessed']:,}/{n_routes}")
    
    # Calculate concentration
    top_10_pct = sum(pct for _, _, pct in analysis['top_10'][:10])
    top_100_count = sum(count for _, count in 
                       list(analysis['counts'].most_common(100)))
    top_100_pct = (top_100_count / n_packets) * 100
    
    print(f"\n  Traffic concentration:")
    print(f"    Top 10 routes: {top_10_pct:.1f}% of packets")
    print(f"    Top 100 routes: {top_100_pct:.1f}% of packets")
    print(f"    → {(100-top_100_pct):.1f}% spread across {n_routes-100:,} routes")
    
    print(f"\n  Top 10 destinations (routes):")
    for rank, (route_id, count, pct) in enumerate(analysis['top_10'], 1):
        # Simulate realistic route names
        route_names = {
            1: "Default Gateway (0.0.0.0/0)",
            2: "Cloudflare CDN (104.16.0.0/12)",
            3: "Google Services (8.8.0.0/16)",
            4: "Internal Network (192.168.0.0/16)",
            5: "AWS us-east-1 (52.0.0.0/8)",
        }
        name = route_names.get(route_id, f"Route-{route_id}")
        print(f"    {rank}. {name}")
        print(f"        {count:,} packets ({pct:.2f}%)")
    
    # Visualize
    print(f"\nGenerating visualization...")
    generator.plot_distribution(packets, p, 
                               save_path='/home/claude/routing_distribution.png')
    
    return packets, analysis


# Example usage
if __name__ == "__main__":
    # Quick test
    print("Testing TestDataGenerator...")
    
    # Small test
    gen = TestDataGenerator(n_keys=100)
    
    for p in [0, 0.5, 1.0]:
        queries = gen.generate_queries(10000, p)
        analysis = gen.analyze_queries(queries)
        print(f"\np={p}: Top 5 keys:")
        for key, count, pct in analysis['top_10'][:5]:
            print(f"  Key {key}: {count} ({pct:.1f}%)")
    
    # Uncomment to run full experiments:
    # results = generate_paper_experiments()
    
    # Routing table example:
    # packets, analysis = routing_table_example()
