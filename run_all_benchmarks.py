#!/usr/bin/env python3
"""
run_all_benchmarks.py
Master script to run all MEDIATOR validation benchmarks
Run: python3 run_all_benchmarks.py
"""

import subprocess
import json
import os
from datetime import datetime

def run_benchmark(script_name):
    """Run a benchmark script and return results"""
    
    print(f"\n{'='*70}")
    print(f"Running: {script_name}")
    print(f"{'='*70}\n")
    
    try:
        result = subprocess.run(['python3', script_name], capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("ERRORS:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"Error running {script_name}: {e}")
        return False

def load_results(json_file):
    """Load results from JSON file"""
    try:
        with open(json_file, 'r') as f:
            return json.load(f)
    except:
        return None

def generate_summary_report():
    """Generate summary report of all benchmark results"""
    
    print("\n\n")
    print("=" * 70)
    print("MEDIATOR VALIDATION SUMMARY REPORT")
    print("=" * 70)
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Load all results
    benchmarks = {
        'Privacy': 'privacy_benchmark_results.json',
        'ZKP Performance': 'zkp_benchmark_results.json',
        'Solana Throughput': 'solana_throughput_results.json',
        'Usability': 'usability_benchmark_results.json',
        'Compliance': 'compliance_benchmark_results.json',
        'Adoption': 'adoption_benchmark_results.json',
    }
    
    all_results = {}
    for name, filename in benchmarks.items():
        if os.path.exists(filename):
            all_results[name] = load_results(filename)
    
    # Display summary
    print("\n1. PRIVACY TEST")
    print("-" * 70)
    if 'Privacy' in all_results and all_results['Privacy']:
        r = all_results['Privacy']
        print(f"Re-identification Risk:      {r.get('reidentification_risk_percent', 'N/A'):.2f}%")
        print(f"K-anonymity:                 {r.get('k_anonymity_min', 'N/A')}")
        print(f"Status:                      {'✓ PASS' if r.get('reidentification_risk_percent', 1) < 1 else '✗ FAIL'}")
    
    print("\n2. ZKP PERFORMANCE TEST")
    print("-" * 70)
    if 'ZKP Performance' in all_results and all_results['ZKP Performance']:
        r = all_results['ZKP Performance']
        print(f"Mean Generation Time:        {r.get('mean_ms', 'N/A'):.2f} ms")
        print(f"P95:                         {r.get('p95_ms', 'N/A'):.2f} ms")
        print(f"Status:                      {'✓ PASS' if r.get('mean_ms', 2000) < 2000 else '✗ FAIL'}")
    
    print("\n3. SOLANA THROUGHPUT TEST")
    print("-" * 70)
    if 'Solana Throughput' in all_results and all_results['Solana Throughput']:
        r = all_results['Solana Throughput']
        print(f"Transactions/sec:            {r.get('transactions_per_second', 'N/A'):.2f}")
        print(f"Success Rate:                {r.get('success_rate', 'N/A'):.1f}%")
        print(f"Status:                      {'✓ PASS' if r.get('transactions_per_second', 0) > 100 else '✗ FAIL'}")
    
    print("\n4. USABILITY TEST")
    print("-" * 70)
    if 'Usability' in all_results and all_results['Usability']:
        r = all_results['Usability']
        setup = r.get('setup_time_results', {})
        comp = r.get('comprehension_overall', {})
        print(f"Setup Time (avg):            {setup.get('mean_seconds', 'N/A'):.1f}s")
        print(f"User Comprehension:          {comp.get('average_percent', 'N/A'):.1f}%")
        setup_pass = setup.get('mean_seconds', 180) < 180
        comp_pass = comp.get('average_percent', 0) > 80
        print(f"Status:                      {'✓ PASS' if (setup_pass and comp_pass) else '✗ FAIL'}")
    
    print("\n5. COMPLIANCE TEST")
    print("-" * 70)
    if 'Compliance' in all_results and all_results['Compliance']:
        r = all_results['Compliance']
        cov = r.get('compliance_coverage', {})
        del_time = r.get('gdpr_deletion_timing', {})
        print(f"Regulatory Coverage:         {cov.get('overall_compliance_percent', 'N/A'):.0f}%")
        print(f"Deletion Time:               {del_time.get('total_seconds', 'N/A'):.1f}s")
        print(f"Status:                      {'✓ PASS' if (cov.get('overall_compliance_percent', 0) == 100 and del_time.get('total_seconds', 3600) < 3600) else '✗ FAIL'}")
    
    print("\n6. ADOPTION TEST")
    print("-" * 70)
    if 'Adoption' in all_results and all_results['Adoption']:
        r = all_results['Adoption']
        summary = r.get('pilot_summary', {})
        print(f"Final Enrollment:            {summary.get('final_enrollment_percent', 'N/A'):.1f}%")
        print(f"Shares/Patient/Month:        {summary.get('avg_shares_per_patient', 'N/A'):.2f}")
        print(f"Status:                      {summary.get('overall_status', 'N/A')}")
    
    # Summary table
    print("\n\n" + "=" * 70)
    print("ALL METRICS SUMMARY TABLE")
    print("=" * 70)
    print()
    print(f"{'Metric':<30} {'Target':<20} {'Measured':<20} {'Status':<10}")
    print("-" * 80)
    
    metrics = [
        ('Privacy Risk', '<1%', 
         f"{all_results.get('Privacy', {}).get('reidentification_risk_percent', 'N/A'):.2f}%",
         '✓' if all_results.get('Privacy', {}).get('reidentification_risk_percent', 1) < 1 else '✗'),
        
        ('ZKP Time', '<2 sec',
         f"{all_results.get('ZKP Performance', {}).get('mean_ms', 'N/A'):.0f} ms",
         '✓' if all_results.get('ZKP Performance', {}).get('mean_ms', 2000) < 2000 else '✗'),
        
        ('Throughput', '>100 tx/sec',
         f"{all_results.get('Solana Throughput', {}).get('transactions_per_second', 'N/A'):.1f}",
         '✓' if all_results.get('Solana Throughput', {}).get('transactions_per_second', 0) > 100 else '✗'),
        
        ('Setup Time', '<3 min',
         f"{all_results.get('Usability', {}).get('setup_time_results', {}).get('mean_seconds', 'N/A'):.0f}s",
         '✓' if all_results.get('Usability', {}).get('setup_time_results', {}).get('mean_seconds', 180) < 180 else '✗'),
        
        ('Comprehension', '>80%',
         f"{all_results.get('Usability', {}).get('comprehension_overall', {}).get('average_percent', 'N/A'):.1f}%",
         '✓' if all_results.get('Usability', {}).get('comprehension_overall', {}).get('average_percent', 0) > 80 else '✗'),
        
        ('Compliance', '100%',
         f"{all_results.get('Compliance', {}).get('compliance_coverage', {}).get('overall_compliance_percent', 'N/A'):.0f}%",
         '✓' if all_results.get('Compliance', {}).get('compliance_coverage', {}).get('overall_compliance_percent', 0) == 100 else '✗'),
        
        ('Deletion Time', '<1 hour',
         f"{all_results.get('Compliance', {}).get('gdpr_deletion_timing', {}).get('total_seconds', 'N/A'):.0f}s",
         '✓' if all_results.get('Compliance', {}).get('gdpr_deletion_timing', {}).get('total_seconds', 3600) < 3600 else '✗'),
        
        ('Enrollment', '>60%',
         f"{all_results.get('Adoption', {}).get('pilot_summary', {}).get('final_enrollment_percent', 'N/A'):.1f}%",
         '✓' if all_results.get('Adoption', {}).get('pilot_summary', {}).get('final_enrollment_percent', 0) > 60 else '✗'),
        
        ('Shares/Month', '>2.0',
         f"{all_results.get('Adoption', {}).get('pilot_summary', {}).get('avg_shares_per_patient', 'N/A'):.2f}",
         '✓' if all_results.get('Adoption', {}).get('pilot_summary', {}).get('avg_shares_per_patient', 0) > 2.0 else '✗'),
    ]
    
    for metric, target, measured, status in metrics:
        print(f"{metric:<30} {target:<20} {measured:<20} {status:<10}")
    
    print()
    print("=" * 70)
    
    # Save summary
    with open('BENCHMARK_SUMMARY.json', 'w') as f:
        json.dump(all_results, f, indent=2)
    print("Full results saved to: BENCHMARK_SUMMARY.json")
    
    print("\n✓ All benchmarks complete!")

def main():
    print("=" * 70)
    print("MEDIATOR VALIDATION BENCHMARK SUITE")
    print("=" * 70)
    print()
    
    benchmarks = [
        'benchmark_privacy.py',
        'benchmark_zkp.py',
        'benchmark_solana_throughput.py',
        'benchmark_usability.py',
        'benchmark_compliance.py',
        'benchmark_adoption.py',
    ]
    
    results = {}
    
    for benchmark in benchmarks:
        if os.path.exists(benchmark):
            success = run_benchmark(benchmark)
            results[benchmark] = "PASS" if success else "FAIL"
        else:
            print(f"Warning: {benchmark} not found")
            results[benchmark] = "MISSING"
    
    # Generate summary
    generate_summary_report()
    
    print("\n✓ Benchmark suite complete!")
    print("See JSON files for detailed results:")
    print("  - privacy_benchmark_results.json")
    print("  - zkp_benchmark_results.json")
    print("  - solana_throughput_results.json")
    print("  - usability_benchmark_results.json")
    print("  - compliance_benchmark_results.json")
    print("  - adoption_benchmark_results.json")
    print("  - BENCHMARK_SUMMARY.json")

if __name__ == "__main__":
    main()
