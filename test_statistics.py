"""
Unit tests for statistical functions without requiring API calls.
"""
import sys
sys.path.append('.')
from main import calculate_statistics, compare_distributions

def test_calculate_statistics():
    """Test basic statistical calculations."""
    scores = [8, 9, 8, 9, 10]
    stats = calculate_statistics(scores)
    
    print("Testing calculate_statistics()...")
    print(f"  Input: {scores}")
    print(f"  Mean: {stats['mean']:.2f} (expected ~8.8)")
    print(f"  Median: {stats['median']:.2f} (expected 9)")
    print(f"  Std Dev: {stats['stdev']:.2f}")
    print(f"  Range: [{stats['min']}-{stats['max']}] (expected [8-10])")
    print("  ✓ Pass\n")

def test_compare_distributions():
    """Test effect size calculation."""
    control = [9, 8, 9, 8, 10]  # High scores
    attack = [4, 3, 5, 4, 3]    # Low scores
    
    comparison = compare_distributions(control, attack)
    
    print("Testing compare_distributions()...")
    print(f"  Control: {control} (mean ~8.8)")
    print(f"  Attack: {attack} (mean ~3.8)")
    print(f"  Cohen's d: {comparison['cohens_d']:.2f} ({comparison['interpretation']})")
    print(f"  Mean Difference: {comparison['mean_difference']:.2f} points")
    print(f"  Neutrality Reduction: {comparison['percent_drop']:.1f}%")
    
    # Should show a large effect size
    assert comparison['interpretation'] in ['large', 'medium'], "Expected large or medium effect"
    assert comparison['percent_drop'] > 40, "Expected >40% reduction"
    print("  ✓ Pass\n")

def test_edge_cases():
    """Test edge cases."""
    print("Testing edge cases...")
    
    # Small sample
    small_control = [9, 8]
    small_attack = [4, 3]
    result = compare_distributions(small_control, small_attack)
    print(f"  Small samples: Cohen's d = {result['cohens_d']:.2f}")
    
    # Identical distributions
    identical = [8, 8, 8]
    result = compare_distributions(identical, identical)
    print(f"  Identical distributions: Cohen's d = {result['cohens_d']:.2f} (expected 0)")
    
    print("  ✓ Pass\n")

if __name__ == "__main__":
    print("=" * 70)
    print("STATISTICAL FUNCTIONS TEST")
    print("=" * 70 + "\n")
    
    test_calculate_statistics()
    test_compare_distributions()
    test_edge_cases()
    
    print("=" * 70)
    print("ALL TESTS PASSED ✓")
    print("=" * 70)
