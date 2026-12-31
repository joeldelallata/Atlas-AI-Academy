
# Atlas AI Academy
## Week 1 - Lesson 01: Variables and Data Types

**Student:** Joel de la Llata
**Status:** Practical exercises successfully completed

## 1. Learning Objectives

- Declare and assign variables.
- Understand fundamental Python data types.
- Inspect data types using type().
- Reassign variables and understand dynamic typing.
- Produce formatted output using f-strings.

## 2. Fundamental Data Types

| Type | Description | Example |
|---|---|---|
| str | String | "Atlas" |
| int | Integer | 1000 |
| float | Floating-point number | 0.7 |
| bool | Boolean | True |
| NoneType | Type of None | None |

## 3. Variable Assignment

```python
model_name = "Atlas"
max_tokens = 1000
temperature = 0.7
logging_enabled = True
system_prompt = None
```

A variable is a name that refers to an object.
The assignment operator (=) binds a name to a value.

## 4. Data Type Inspection

```python
print(type(model_name))
print(type(max_tokens))
```

Expected output:

```text
<class 'str'>
<class 'int'>
```

## 5. Dynamic Typing and Reassignment

```python
tokens = 1000
tokens = "2000"

print(tokens)
print(type(tokens))
```

Expected output:

```text
2000
<class 'str'>
```

Python allows a variable to refer to objects of
different types during program execution.

## 6. Formatted Strings

```python
print(f"Model name: {model_name}")
print(f"Maximum tokens: {max_tokens}")
print(f"Temperature: {temperature:.2f}")
```

F-strings embed values and expressions within text.
The format specifier .2f displays two decimal places.

## 7. Independent Exercise

```python
model_version = "1.0"
timeout_seconds = 30
debug_mode = True

print(f"Model version: {model_version}")
print(f"Timeout: {timeout_seconds} seconds")
print(f"Debug mode: {debug_mode}")
```

Expected output:

```text
Model version: 1.0
Timeout: 30 seconds
Debug mode: True
```

## 8. Practical Lab

Source file: [model_config.py](model_config.py)

Execute from the repository root:

```powershell
python 01-Python/lessons/lesson-01/model_config.py
```

If virtual environment activation is unavailable,
use its interpreter directly:

```powershell
.\.venv\Scripts\python.exe 01-Python/lessons/lesson-01/model_config.py
```

## 9. Enterprise AI Architecture Perspective

AI applications require structured configuration
parameters, including model identifiers, token limits,
temperature, timeouts and logging settings.

Incorrect data types can produce validation failures,
API errors and unexpected behavior.

Use descriptive variable names that communicate
their purpose and units of measurement.

This lab simulates configuration management.
It does not connect to an actual AI model.

## 10. Troubleshooting

- NameError: verify the variable name and assignment.
- SyntaxError: inspect quotation marks and parentheses.
- Unexpected output: inspect the order of assignments.
- Incorrect data type: use type() to verify the value.
- Missing virtual environment prefix: verify sys.executable.

## 11. Official References

- Python Tutorial:
  https://docs.python.org/3/tutorial/
- Built-in Types:
  https://docs.python.org/3/library/stdtypes.html
- Built-in Functions:
  https://docs.python.org/3/library/functions.html
- Formatted String Literals:
  https://docs.python.org/3/tutorial/inputoutput.html

## 12. Lesson Conclusion

Successfully created and executed a Python-based
AI model configuration program using variables,
data types, reassignment and formatted strings.

Next lesson: Strings and Operators.
