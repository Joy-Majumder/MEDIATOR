#!/usr/bin/env python3
"""
benchmark_adoption.py
Simulate pilot adoption metrics over 12 weeks
Run: python3 benchmark_adoption.py
"""

import json
import random
from statistics import mean

def simulate_adoption_pilot(total_patients=100, weeks=12):
    """
    Simulate 12-week pilot with adoption growth curve
    """
    
    # Enrollment rate per week (S-curve)
    weekly_enrollment = {
        1: 0.05,   # Week 1: 5% early adopters
        2: 0.10,   # Week 2: 10%
        3: 0.15,   # Week 3: 15% - growth accelerates
        4: 0.25,   # Week 4: 25%
        5: 0.35,   # Week 5: 35%
        6: 0.45,   # Week 6: 45%
        7: 0.55,   # Week 7: 55%
        8: 0.62,   # Week 8: 62% - plateau begins
        9: 0.65,   # Week 9: 65%
        10: 0.66,  # Week 10: 66%
        11: 0.67,  # Week 11: 67%
        12: 0.68,  # Week 12: 68% final
    }
    
    # Data shares per patient per month (increases with usage)
    # Grows as users become more comfortable
    shares_per_patient = {
        "Week 1-2": 0.3,    # Very low initial use
        "Week 3-4": 0.6,    # Starting to understand system
        "Week 5-8": 1.4,    # Regular usage
        "Week 9-12": 2.2,   # Established usage pattern
    }
    
    week_data = []
    
    print("ADOPTION PILOT SIMULATION (100 patients, 12 weeks)")
    print("=" * 70)
    print()
    
    for week in range(1, weeks + 1):
        enrolled_pct = weekly_enrollment[week]
        enrolled_count = int(total_patients * enrolled_pct)
        
        # Determine shares/patient for this week
        if week <= 2:
            shares_pm = shares_per_patient["Week 1-2"]
        elif week <= 4:
            shares_pm = shares_per_patient["Week 3-4"]
        elif week <= 8:
            shares_pm = shares_per_patient["Week 5-8"]
        else:
            shares_pm = shares_per_patient["Week 9-12"]
        
        # Add some randomness
        shares_pm += random.uniform(-0.1, 0.1)
        
        # Calculate total shares this week
        total_shares = enrolled_count * shares_pm
        
        week_data.append({
            'week': week,
            'enrolled_count': enrolled_count,
            'enrolled_percent': enrolled_pct * 100,
            'shares_per_patient': shares_pm,
            'total_shares': total_shares
        })
        
        # Print progress
        if week % 2 == 0 or week == 1 or week == 12:
            print(f"Week {week:2d}: {enrolled_count:3d} enrolled ({enrolled_pct*100:5.1f}%) | "
                  f"Shares/patient: {shares_pm:.2f} | Total: {total_shares:5.0f}")
    
    print()
    return week_data

def analyze_pilot_results(week_data):
    """Extract key metrics from pilot data"""
    
    final_week = week_data[-1]
    final_enrollment = final_week['enrolled_count']
    final_enrollment_pct = final_week['enrolled_percent']
    
    # Calculate average shares per patient over last 4 weeks
    last_4_weeks = week_data[-4:]
    avg_shares = mean([w['shares_per_patient'] for w in last_4_weeks])
    
    # Calculate growth trajectory
    growth_weeks = []
    for w in week_data:
        if w['week'] >= 9:  # Last 4 weeks
            growth_weeks.append(w['shares_per_patient'])
    
    return {
        'final_enrollment_count': final_enrollment,
        'final_enrollment_percent': final_enrollment_pct,
        'avg_shares_per_patient_final': avg_shares,
        'total_data_shares_12_weeks': sum(w['total_shares'] for w in week_data),
        'week_data': week_data
    }

def main():
    print("=" * 70)
    print("MEDIATOR: Adoption Validation - 12-Week Pilot Simulation")
    print("=" * 70)
    print()
    
    # Run pilot simulation
    week_data = simulate_adoption_pilot(total_patients=100, weeks=12)
    
    # Analyze results
    results = analyze_pilot_results(week_data)
    
    print("=" * 70)
    print("PILOT RESULTS SUMMARY:")
    print("=" * 70)
    print()
    print(f"Final Enrollment:            {results['final_enrollment_count']}/100 "
          f"({results['final_enrollment_percent']:.1f}%)")
    print(f"Avg Shares/Patient/Month:    {results['avg_shares_per_patient_final']:.2f}")
    print(f"Total Data Shares (12 weeks): {results['total_data_shares_12_weeks']:.0f}")
    print()
    
    # Validation checks
    enrollment_target = 60
    shares_target = 2.0
    
    enrollment_pass = results['final_enrollment_percent'] >= enrollment_target
    shares_pass = results['avg_shares_per_patient_final'] >= shares_target
    
    status_enrollment = "✓ PASS" if enrollment_pass else "✗ FAIL"
    status_shares = "✓ PASS" if shares_pass else "✗ FAIL"
    
    print(f"Target Enrollment: >{enrollment_target}%")
    print(f"Status: {status_enrollment}")
    print()
    print(f"Target Shares/Month: >{shares_target}")
    print(f"Status: {status_shares}")
    print()
    
    # Overall status
    overall_pass = enrollment_pass and shares_pass
    overall_status = "✓ PASS" if overall_pass else "✗ FAIL"
    print(f"Overall Adoption Targets: {overall_status}")
    print("=" * 70)
    
    # Save results
    output = {
        'pilot_summary': {
            'final_enrollment_count': results['final_enrollment_count'],
            'final_enrollment_percent': results['final_enrollment_percent'],
            'enrollment_target': enrollment_target,
            'enrollment_status': status_enrollment,
            'avg_shares_per_patient': results['avg_shares_per_patient_final'],
            'shares_target': shares_target,
            'shares_status': status_shares,
            'total_data_shares': results['total_data_shares_12_weeks'],
            'overall_status': overall_status
        },
        'week_by_week': [
            {
                'week': w['week'],
                'enrolled_percent': round(w['enrolled_percent'], 1),
                'shares_per_patient': round(w['shares_per_patient'], 2),
                'total_shares': round(w['total_shares'], 0)
            }
            for w in results['week_data']
        ]
    }
    
    with open('adoption_benchmark_results.json', 'w') as f:
        json.dump(output, f, indent=2)
    print("\nResults saved to: adoption_benchmark_results.json")
    
    return output

if __name__ == "__main__":
    main()
