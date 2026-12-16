# Day_09 – Format Specifiers

## 📌 Definition
Format specifiers are used to control how values are displayed using f-strings.

**Syntax:**
```python
{value:flags}
```

## ⭐ Level 1 – Basic Practice

### Q1. Print `123.4567` with 2 decimal places.
```python
price = 123.4567
print(f"Price is: {price:.2f}")
```
**Output:**
```text
Price is: 123.46
```

### Q2. Print `98.765` with 1 decimal place.
```python
price = 98.765
print(f"Price is: {price:.1f}")
```
**Output:**
```text
Price is: 98.8
```

### Q3. Print `450.5` with 3 decimal places.
```python
price = 450.5
print(f"Price is: {price:.3f}")
```
**Output:**
```text
Price is: 450.500
```

## ⭐ Level 2 – Alignment & Width

### Q4. Print `Python` with a field width of 15.
```python
text = "Python"
print(f"Language: {text:15}")
```
**Output:**
```text
Language: Python         
```

### Q5. Print `Hello` using left alignment with width 10.
```python
text = "Hello"
print(f"Name: {text:<10}")
```
**Output:**
```text
Name: Hello     
```

### Q6. Print `Programming` using right alignment with width 20.
```python
text = "Programming"
print(f"Subject: {text:>20}")
```
**Output:**
```text
Subject:          Programming
```

### Q7. Print `Coding` using center alignment with width 15.
```python
text = "Coding"
print(f"Skill: {text:^15}")
```
**Output:**
```text
Skill:     Coding    
```

## ⭐ Level 3 – Sign Formatting

### Q8. Print `500` with a positive (+) sign.
```python
num = 500
print(f"Number: {num:+}")
```
**Output:**
```text
Number: +500
```

### Q9. Print `-250` with a sign.
```python
num = -250
print(f"Number: {num:+}")
```
**Output:**
```text
Number: -250
```

### Q10. Print `750` using space sign formatting.
```python
num = 750
print(f"Number: {num: }")
```
**Output:**
```text
Number:  750
```

## ⭐ Level 4 – Thousands Separator

### Q11. Print `1000000` with comma separators.
```python
num = 1000000
print(f"Number: {num:,}")
```
**Output:**
```text
Number: 1,000,000
```

### Q12. Print `-250000.567` with comma separators.
```python
num = -250000.567
print(f"Number: {num:,}")
```
**Output:**
```text
Number: -250,000.567
```

## ⭐ Level 5 – Combined Formatting

### Q13. Print `123456.789` with positive sign, comma separator and 2 decimal places.
```python
num = 123456.789
print(f"Number: {num:+,.2f}")
```
**Output:**
```text
Number: +123,456.79
```

### Q14. Print `-98765.4321` with sign, comma separator and 3 decimal places.
```python
num = -98765.4321
print(f"Number: {num:+,.3f}")
```
**Output:**
```text
Number: -98,765.432
```

### Q15. Print `4500.5` with 2 decimal places, field width 15 and right alignment.
```python
price = 4500.5
print(f"Price: {price:>15.2f}")
```
**Output:**
```text
Price:         4500.50
```

## 📚 Quick Revision – Format Specifiers

| Format Specifier | Meaning |
|---|---|
| `:.2f` | 2 Decimal Places |
| `:.1f` | 1 Decimal Place |
| `:10` | Field Width |
| `:<10` | Left Alignment |
| `:>10` | Right Alignment |
| `:^10` | Center Alignment |
| `:+` | Plus Sign |
| `: ` | Space Sign |
| `:,` | Thousands Separator |
| `:+,.2f` | Combined Formatting |

## 🎯 Key Takeaways
- `f""` is used for formatted strings.
- `.2f` displays two decimal places.
- `<`, `>` and `^` control alignment.
- `+` displays positive and negative signs.
- `,` separates thousands.
- Multiple format specifiers can be combined.
