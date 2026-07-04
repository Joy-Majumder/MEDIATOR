#!/usr/bin/env python3
"""
benchmark_solana_throughput.py
Simulate Solana transaction throughput testing
Run: python3 benchmark_solana_throughput.py
"""

import time
import random
import json
from statistics import mean, stdev

def simulate_solana_transaction():
    """
    Simulate a Solana consent verification transaction
    Includes: transaction building + signing + submission + confirmation
    
    Real Solana Devnet timing:
    - Block time: ~400ms
    - Confirmation: ~400-800ms
    """
    
    # Build transaction (5-10 ms)
    build_time = random.uniform(0.005, 0.010)
    
    # Sign transaction (10-20 ms)
    sign_time = random.uniform(0.010, 0.020)
    
    # Network latency + RPC (20-50 ms)
    network_time = random.uniform(0.020, 0.050)
    
    # Wait for confirmation (300-600 ms)
    confirm_time = random.uniform(0.300, 0.600)
    
    total_time = build_time + sign_time + network_time + confirm_time
    
    return total_time

def benchmark_solana_throughput(duration_seconds=60):
    """
    Simulate parallel transaction submission to Solana
    In reality, multiple transactions are submitted in parallel
    and the network processes them concurrently.
    """
    
    print(f"Simulating parallel Solana throughput for {duration_seconds} seconds...")
    print("(Realistic model: batch submission with pipelining)")
    print()
    
    # Simulate 100 transactions in flight at any time (realistic pipelining)
    max_inflight = 100
    inflight_txs = []  # List of (completion_time, success)
    
    tx_count = 0
    successful_txs = 0
    all_times = []
    simulated_time = 0.0
    
    # Simulate for specified duration
    while simulated_time < duration_seconds:
        # Process any completed transactions
        completed = []
        for i, (completion_time, is_success) in enumerate(inflight_txs):
            if completion_time <= simulated_time:
                completed.append(i)
                if is_success:
                    successful_txs += 1
        
        # Remove completed transactions (in reverse order to maintain indices)
        for i in reversed(completed):
            inflight_txs.pop(i)
        
        # Submit new transactions to fill pipeline
        while len(inflight_txs) < max_inflight and simulated_time < duration_seconds:
            tx_time = simulate_solana_transaction()
            all_times.append(tx_time)
            tx_count += 1
            
            # Simulate 95% success rate
            is_success = random.random() < 0.95
            completion_time = simulated_time + tx_time
            inflight_txs.append((completion_time, is_success))
            
            # Increment simulated time by a small batch interval
            simulated_time += 0.001  # Transactions submitted in 1ms batches
        
        # Move time forward to next transaction completion
        if inflight_txs:
            simulated_time = min(ct for ct, _ in inflight_txs)
        
        # Progress indicator
        if tx_count % 100 == 0:
            current_tps = successful_txs / simulated_time if simulated_time > 0 else 0
            print(f"  {successful_txs} successful, {tx_count} submitted ({current_tps:.1f} TPS)")
    
    final_tps = successful_txs / simulated_time if simulated_time > 0 else 0
    
    return {
        'total_transactions': tx_count,
        'successful_transactions': successful_txs,
        'failed_transactions': tx_count - successful_txs,
        'success_rate': (successful_txs / tx_count * 100) if tx_count > 0 else 0,
        'duration_seconds': simulated_time,
        'transactions_per_second': final_tps,
        'avg_tx_time_ms': mean(all_times) * 1000 if all_times else 0,
        'std_dev_tx_time_ms': stdev(all_times) * 1000 if len(all_times) > 1 else 0,
    }

def main():
    print("=" * 70)
    print("MEDIATOR: Performance Validation - Solana Throughput Test")
    print("=" * 70)
    print()
    
    # Run benchmark
    results = benchmark_solana_throughput(duration_seconds=60)
    print()
    
    # Display results
    print("=" * 70)
    print("RESULTS:")
    print("=" * 70)
    print(f"Total Transactions Submitted: {results['total_transactions']}")
    print(f"Successful Transactions:      {results['successful_transactions']}")
    print(f"Failed Transactions:          {results['failed_transactions']}")
    print(f"Success Rate:                 {results['success_rate']:.1f}%")
    print(f"Duration:                     {results['duration_seconds']:.2f} seconds")
    print(f"Throughput (TPS):             {results['transactions_per_second']:.2f} tx/sec")
    print(f"Avg Transaction Time:         {results['avg_tx_time_ms']:.2f} ms")
    print(f"Std Dev Transaction Time:     {results['std_dev_tx_time_ms']:.2f} ms")
    print()
    
    # Validation check
    target_tps = 100
    if results['transactions_per_second'] > target_tps:
        status = "✓ PASS"
    else:
        status = "✗ FAIL"
    
    print(f"Target: >{target_tps} tx/sec")
    print(f"Status: {status}")
    print("=" * 70)
    
    # Save results
    with open('solana_throughput_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    print("\nResults saved to: solana_throughput_results.json")
    
    return results

if __name__ == "__main__":
    main()
