from pkg.calculator import Calculator

calc = Calculator()

# Test the specific bug report case
result = calc.evaluate("3 + 7 * 2")
print(f"3 + 7 * 2 = {result}")
assert result == 17, f"Expected 17, got {result}"

# Additional checks
assert calc.evaluate("3 * 4 + 5") == 17  # 12 + 5 = 17
assert calc.evaluate("2 * 3 - 8 / 2 + 5") == 7  # 6 - 4 + 5 = 7

print("All checks passed!")
