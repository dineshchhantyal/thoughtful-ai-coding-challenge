# Thoughtful AI Coding Challenge

## Problem Description

This repository contains the solution to the robotic arm package dispatch problem.

### Problem Statement

You are building a software system for a robotic arm in a factory that sorts packages. The system needs to decide which stack (destination) each package should be placed on based on package characteristics.

### Rules

1. **Standard Packages**: Packages that are not bulky and not heavy should go to STANDARD stack
2. **Special Packages**: Packages that are either bulky OR heavy should go to SPECIAL stack  
3. **Rejected Packages**: Packages that are both bulky AND heavy should be REJECTED

### Package Classifications

**Bulky Package** - A package is considered bulky if:
- Its volume (Width × Height × Length) is greater than or equal to 1,000,000 cm³, OR
- One of its dimensions is greater than or equal to 150 cm

**Heavy Package** - A package is considered heavy if:
- Its mass is greater than or equal to 20 kg

### Input

The function receives package dimensions and mass:
- `width` (float): Package width in cm
- `height` (float): Package height in cm  
- `length` (float): Package length in cm
- `mass` (float): Package mass in kg

### Output

The function returns one of three string values:
- `"STANDARD"`: For packages that are neither bulky nor heavy
- `"SPECIAL"`: For packages that are bulky OR heavy (but not both)
- `"REJECTED"`: For packages that are both bulky AND heavy

## Solution

The solution is implemented in `sort_packages.py` with comprehensive test cases.

## Usage

```python
from sort_packages import sort

# Example usage
result = sort(100, 100, 100, 15)  # Returns "STANDARD"
result = sort(200, 100, 100, 15)  # Returns "SPECIAL" (bulky)
result = sort(100, 100, 100, 25)  # Returns "SPECIAL" (heavy)
result = sort(200, 100, 100, 25)  # Returns "REJECTED" (bulky and heavy)
```

## Running Tests

```bash
python sort_packages.py
```

The script includes built-in test cases that verify all scenarios.
