```python
# Day_09 - Format Specifiers

# Format specifiers = {value: flags}
# Format a value based on the flags inserted.

price1 = 3.14159
price2 = -987.65
price3 = 12.34

# 1. Decimal Precision (2 decimal places)
print("----- Decimal Precision (.2f) -----")
print(f"Price 1 is ${price1:.2f}")
print(f"Price 2 is ${price2:.2f}")
print(f"Price 3 is ${price3:.2f}")

# 2. Decimal Precision (1 decimal place)
print("\n----- Decimal Precision (.1f) -----")
print(f"Price 1 is ${price1:.1f}")
print(f"Price 2 is ${price2:.1f}")
print(f"Price 3 is ${price3:.1f}")

# 3. Field Width (10 spaces)
print("\n----- Field Width (10) -----")
print(f"Price 1 is ${price1:10}")
print(f"Price 2 is ${price2:10}")
print(f"Price 3 is ${price3:10}")

# 4. Left Alignment
print("\n----- Left Alignment (<10) -----")
print(f"Price 1 is ${price1:<10}")
print(f"Price 2 is ${price2:<10}")
print(f"Price 3 is ${price3:<10}")

# 5. Right Alignment
print("\n----- Right Alignment (>10) -----")
print(f"Price 1 is ${price1:>10}")
print(f"Price 2 is ${price2:>10}")
print(f"Price 3 is ${price3:>10}")

# 6. Center Alignment
print("\n----- Center Alignment (^10) -----")
print(f"Price 1 is ${price1:^10}")
print(f"Price 2 is ${price2:^10}")
print(f"Price 3 is ${price3:^10}")

# 7. Plus Sign (+)
print("\n----- Plus Sign (+) -----")
print(f"Price 1 is ${price1:+}")
print(f"Price 2 is ${price2:+}")
print(f"Price 3 is ${price3:+}")

# 8. Space Sign
print("\n----- Space Sign ( ) -----")
print(f"Price 1 is ${price1: }")
print(f"Price 2 is ${price2: }")
print(f"Price 3 is ${price3: }")

# 9. Thousands Separator (,)
price1 = 3000.14159
price2 = -9870.65
price3 = 1200.34

print("\n----- Thousands Separator (,) -----")
print(f"Price 1 is ${price1:,}")
print(f"Price 2 is ${price2:,}")
print(f"Price 3 is ${price3:,}")

# 10. Combined Formatting (+,.2f)
print("\n----- Combined Formatting (+,.2f) -----")
print(f"Price 1 is ${price1:+,.2f}")
print(f"Price 2 is ${price2:+,.2f}")
print(f"Price 3 is ${price3:+,.2f}")
```
