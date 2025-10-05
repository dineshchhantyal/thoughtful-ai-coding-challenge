def sort(width, height, length, mass):
    """
    Sorts packages into appropriate dispatch stacks based on dimensions and mass.
    
    Args:
        width (float): Package width in cm
        height (float): Package height in cm
        length (float): Package length in cm
        mass (float): Package mass in kg
    
    Returns:
        str: "STANDARD", "SPECIAL", or "REJECTED"
    
    Rules:
        - STANDARD: Not bulky and not heavy
        - SPECIAL: Bulky OR heavy (but not both)
        - REJECTED: Both bulky AND heavy
    
    Bulky: Volume >= 1,000,000 cm³ OR any dimension >= 150 cm
    Heavy: Mass >= 20 kg
    """
    # Calculate volume
    volume = width * height * length
    
    # Check if package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    
    # Check if package is heavy
    is_heavy = mass >= 20
    
    # Apply sorting rules
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


def run_tests():
    """
    Run comprehensive test cases for the sort function.
    """
    print("Running package sorting tests...\n")
    
    test_cases = [
        # Test case format: (width, height, length, mass, expected_result, description)
        (100, 100, 100, 15, "STANDARD", "Standard package - not bulky, not heavy"),
        (50, 50, 50, 10, "STANDARD", "Small package - well below thresholds"),
        
        # Bulky by volume
        (100, 100, 100, 19, "SPECIAL", "Bulky by volume (1,000,000 cm³), not heavy"),
        (101, 100, 100, 15, "SPECIAL", "Bulky by volume (just over 1M cm³)"),
        
        # Bulky by dimension
        (150, 50, 50, 15, "SPECIAL", "Bulky by width dimension (150 cm)"),
        (50, 150, 50, 15, "SPECIAL", "Bulky by height dimension (150 cm)"),
        (50, 50, 150, 15, "SPECIAL", "Bulky by length dimension (150 cm)"),
        (200, 100, 100, 15, "SPECIAL", "Bulky by dimension (200 cm width)"),
        
        # Heavy only
        (50, 50, 50, 20, "SPECIAL", "Heavy (20 kg), not bulky"),
        (100, 100, 100, 20, "SPECIAL", "Heavy (20 kg), volume just under bulky threshold"),
        (50, 50, 50, 25, "SPECIAL", "Heavy (25 kg), not bulky"),
        
        # Rejected - both bulky and heavy
        (150, 100, 100, 20, "REJECTED", "Both bulky (by dimension) and heavy"),
        (200, 100, 100, 25, "REJECTED", "Both bulky (by dimension) and heavy"),
        (100, 100, 100, 20, "REJECTED", "Both bulky (by volume) and heavy"),
        (150, 150, 150, 30, "REJECTED", "Both bulky (multiple dimensions) and heavy"),
        
        # Edge cases
        (149, 149, 149, 19, "STANDARD", "Just under all thresholds"),
        (149, 149, 149, 20, "SPECIAL", "Just under dimension/volume, but heavy"),
        (150, 149, 149, 19, "SPECIAL", "One dimension at threshold, not heavy"),
    ]
    
    passed = 0
    failed = 0
    
    for width, height, length, mass, expected, description in test_cases:
        result = sort(width, height, length, mass)
        status = "✓ PASS" if result == expected else "✗ FAIL"
        
        if result == expected:
            passed += 1
        else:
            failed += 1
        
        print(f"{status}: {description}")
        print(f"  Input: width={width}, height={height}, length={length}, mass={mass}")
        print(f"  Expected: {expected}, Got: {result}")
        print()
    
    print(f"\nTest Results: {passed} passed, {failed} failed out of {len(test_cases)} total tests")
    
    if failed == 0:
        print("\n🎉 All tests passed!")
    else:
        print(f"\n⚠️ {failed} test(s) failed.")
    
    return failed == 0


if __name__ == "__main__":
    run_tests()
