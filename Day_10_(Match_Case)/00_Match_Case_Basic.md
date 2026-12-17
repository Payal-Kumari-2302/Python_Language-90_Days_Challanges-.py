## Match Case

**Definition:**  
Match-case is a conditional statement in Python used to match a value with different patterns. It is similar to the switch statement in other programming languages.

---
## ** or ** 

Definition: Match-case is a Python control flow statement used to execute a block of code based on pattern matching.

### Syntax:
```python
match variable:
    case value1:
        statement
    case value2:
        statement
    case _:
        default_statement
```

### Example:
```python
day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid Day")
```

### Output:
```text
Tuesday
```

**Note:** `case _` is the default case. It executes when no other case matches.



## Extra:-
# Match Case in Python

## 1. Definition
Match-case is a Python control flow statement used to execute a block of code based on pattern matching.

## 2. Syntax
```python
match variable:
    case value1:
        statement
    case value2:
        statement
    case _:
        default_statement
```

## 3. Important Keywords

| Keyword | Meaning |
|---|---|
| match | Matches a variable |
| case | Defines a pattern |
| case _ | Default case |
| \| | OR pattern |
| if | Guard condition |

## 4. Uses of Match-Case

### 1. Number Matching
```python
num = 2

match num:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case _:
        print("Invalid Number")
```
**Output:** `Two`

### 2. String Matching
```python
day = "Monday"

match day:
    case "Monday":
        print("Start of Week")
    case "Sunday":
        print("Holiday")
    case _:
        print("Normal Day")
```
**Output:** `Start of Week`

### 3. Multiple Values (OR Pattern)
A single case can match multiple values using the OR (`|`) pattern.

```python
character = "A"

match character:
    case "A" | "a":
        print("Vowel A")
    case "E" | "e":
        print("Vowel E")
    case _:
        print("Not Matched")
```
**Output:** `Vowel A`

### 4. Calculator
```python
a = 10
b = 5
operator = "+"

match operator:
    case "+":
        print("Addition:", a + b)
    case "-":
        print("Subtraction:", a - b)
    case "*":
        print("Multiplication:", a * b)
    case "/":
        print("Division:", a / b)
    case _:
        print("Invalid Operator")
```
**Output:** `Addition: 15`

### 5. Grade Checker
```python
grade = "A"

match grade:
    case "A":
        print("Excellent")
    case "B":
        print("Good")
    case "C":
        print("Average")
    case "D":
        print("Needs Improvement")
    case _:
        print("Invalid Grade")
```
**Output:** `Excellent`

### 6. Combining Multiple Cases
```python
num = 5

match num:
    case 1 | 2 | 3:
        print("Small Number")
    case 4 | 5 | 6:
        print("Medium Number")
    case _:
        print("Other Number")
```
**Output:** `Medium Number`

### 7. Guard Condition
A guard is an additional `if` condition used with a case pattern.

```python
num = 10

match num:
    case x if x > 0:
        print("Positive Number")
    case x if x < 0:
        print("Negative Number")
    case _:
        print("Zero")
```
**Output:** `Positive Number`

## 5. Match-Case vs If-Else

| Match-Case | If-Else |
|---|---|
| Uses pattern matching | Uses Boolean conditions |
| Uses match and case keywords | Uses if, elif and else |
| Useful for multiple patterns | Useful for complex conditions |

## 6. Important Interview Points

1. Match-case was introduced in Python 3.10.
2. It is similar to the switch-case statement in other programming languages.
3. `case _` is the wildcard or default pattern.
4. `|` is used for OR pattern matching.
5. Guard conditions can be used with `if`.
6. Match-case supports structural pattern matching.

## 7. Practice Questions

1. Write a program to print the day name using numbers (1–7).
2. Create a calculator using operators (+, -, *, /).
3. Write a program to identify vowels (a, e, i, o, u).
4. Write a program to print month names using numbers (1–12).
5. Create a grade checker (A, B, C, D).
6. Write a program to identify traffic lights (Red, Yellow, Green).
7. Check positive, negative and zero using a guard condition.

## 8. Key Takeaways

- `match` checks the given variable.
- `case` defines different patterns.
- `case _` handles unmatched patterns.
- `|` matches multiple alternatives.
- `if` can be used as a guard condition.
- Match-case makes pattern-based code more readable.


