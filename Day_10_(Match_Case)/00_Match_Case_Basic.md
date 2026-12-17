## Match Case

**Definition:**  
Match-case is a conditional statement in Python used to match a value with different patterns. It is similar to the switch statement in other programming languages.

                                        ##or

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
