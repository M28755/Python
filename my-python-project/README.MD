# Python Virtual Environment Documentation

## Overview

This project uses a Python **virtual environment (`.venv`)** to isolate the project's Python interpreter and installed packages from the global Python installation.

A virtual environment is recommended for Python projects because it prevents dependency conflicts between different projects.

---

## Project Structure

```text
my-python-project/
│
├── .venv/
│   ├── Scripts/
│   │   ├── Activate.ps1
│   │   ├── python.exe
│   │   └── pip.exe
│   └── ...
│
├── .gitignore
├── README.md
├── requirements.txt
└── main.py
```

### Important Files

| File/Folder        | Purpose                                            |
| ------------------ | -------------------------------------------------- |
| `.venv/`           | Python virtual environment                         |
| `Activate.ps1`     | PowerShell script used to activate the environment |
| `python.exe`       | Python interpreter inside the virtual environment  |
| `pip.exe`          | Package manager associated with the environment    |
| `requirements.txt` | List of project dependencies                       |
| `README.md`        | Project documentation                              |
| `main.py`          | Example Python application                         |

---

## Getting Started

## 1. Open the project directory

Using PowerShell:

```powershell
cd "C:\Users\JAGUAR HUNTER\Desktop\NETWORKING\P\my-python-project"
```

---

## 2. Create the virtual environment

If `.venv` does not already exist, create it with:

```powershell
python -m venv .venv
```

This creates a virtual environment inside the `.venv` directory.

---

## 3. Activate the virtual environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

After successful activation, your terminal should look similar to:

```text
(.venv) PS C:\Users\JAGUAR HUNTER\Desktop\NETWORKING\P\my-python-project>
```

The `(.venv)` indicates that the virtual environment is active.

---

## PowerShell Execution Policy

PowerShell may prevent the `Activate.ps1` script from running.

If you receive an error indicating that script execution is disabled, you can temporarily allow scripts for the current PowerShell process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

## What does `-Scope Process` mean?

It means the execution-policy change applies only to the **current PowerShell session**.

Closing the PowerShell window removes this temporary setting.

---

## Understanding the Activation Command

The following command:

```powershell
.\.venv\Scripts\Activate.ps1
```

can be understood as:

```text
.\
│
└── Current directory

.venv\
│
└── Virtual environment

Scripts\
│
└── Environment scripts

Activate.ps1
│
└── PowerShell activation script
```

Therefore:

```powershell
.\.venv\Scripts\Activate.ps1
```

means:

> Activate the Python virtual environment located in the `.venv` directory.

---

## PowerShell Call Operator

You may also see the activation command written as:

```powershell
& ".\.venv\Scripts\Activate.ps1"
```

The `&` is PowerShell's **call operator**.

It tells PowerShell to execute the specified script.

For example:

```powershell
& "C:\project\script.ps1"
```

means:

> Execute `script.ps1`.

---

## Running Multiple Commands

PowerShell uses `;` to separate commands.

For example:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned ; .\.venv\Scripts\Activate.ps1
```

means:

```text
1. Temporarily change the execution policy
2. Activate the virtual environment
```

---

## Installing Dependencies

After activating the environment, install Python packages using:

```powershell
pip install package-name
```

For example:

```powershell
pip install requests
```

You can install multiple packages:

```powershell
pip install requests flask pymongo
```

---

## Requirements File

It is recommended to save project dependencies in `requirements.txt`.

Generate the file with:

```powershell
pip freeze > requirements.txt
```

Example:

```text
Flask==3.x.x
requests==2.x.x
pymongo==4.x.x
```

Another developer can install the dependencies with:

```powershell
pip install -r requirements.txt
```

---

## Verify the Python Environment

After activating `.venv`, check which Python executable is being used:

```powershell
where.exe python
```

You should see a path similar to:

```text
C:\Users\JAGUAR HUNTER\Desktop\NETWORKING\P\my-python-project\.venv\Scripts\python.exe
```

You can also check the Python version:

```powershell
python --version
```

Check the pip version:

```powershell
pip --version
```

---

## Running the Project

After activating the environment, run your Python application:

```powershell
python main.py
```

For example:

```text
(.venv) PS C:\...\my-python-project> python main.py
```

---

## Deactivating the Environment

When finished working on the project, you can deactivate the virtual environment:

```powershell
deactivate
```

The `(.venv)` prefix will disappear:

```text
PS C:\Users\JAGUAR HUNTER\Desktop\NETWORKING\P\my-python-project>
```

---

## Typical Development Workflow

A typical workflow looks like this:

```text
Open PowerShell
      │
      ▼
Navigate to project
      │
      ▼
Activate .venv
      │
      ▼
Install dependencies
      │
      ▼
Write Python code
      │
      ▼
Run application
      │
      ▼
Test application
      │
      ▼
Deactivate .venv
```

### Commands

```powershell
cd "C:\Users\JAGUAR HUNTER\Desktop\NETWORKING\P\my-python-project"

.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt

python main.py

deactivate
```

---

## Important: Do Not Commit `.venv`

The `.venv` directory should normally **not** be uploaded to GitHub.

Add it to `.gitignore`:

```gitignore
.venv/
venv/
env/
__pycache__/
*.pyc
.env
```

Instead of committing the entire virtual environment, commit:

```text
requirements.txt
```

Other developers can then recreate the environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Troubleshooting

## PowerShell says scripts are disabled

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## `.venv` does not exist

Create it:

```powershell
python -m venv .venv
```

Then activate:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## Python command is not recognized

Check whether Python is installed:

```powershell
python --version
```

If that does not work, verify your Python installation and PATH configuration.

---

## Virtual environment is already active

If your terminal starts with:

```text
(.venv)
```

you **do not need to activate it again**.

Simply continue working:

```powershell
python main.py
```

---

## Useful Commands

| Command                           | Description                       |
| --------------------------------- | --------------------------------- |
| `python --version`                | Check Python version              |
| `python -m venv .venv`            | Create virtual environment        |
| `.\.venv\Scripts\Activate.ps1`    | Activate environment              |
| `deactivate`                      | Deactivate environment            |
| `pip --version`                   | Check pip                         |
| `pip install package`             | Install package                   |
| `pip uninstall package`           | Remove package                    |
| `pip list`                        | Show installed packages           |
| `pip freeze`                      | Show exact installed dependencies |
| `pip freeze > requirements.txt`   | Save dependencies                 |
| `pip install -r requirements.txt` | Install dependencies              |
| `where.exe python`                | Find active Python executable     |

---

## Summary

The `.venv` directory provides an isolated Python environment for this project.

The main activation command is:

```powershell
.\.venv\Scripts\Activate.ps1
```

When you see:

```text
(.venv)
```

at the beginning of your PowerShell prompt, the virtual environment is active.

The recommended development process is:

```text
Create .venv
     ↓
Activate .venv
     ↓
Install dependencies
     ↓
Develop
     ↓
Test
     ↓
Save dependencies
     ↓
Deactivate
```

# Python Variables

## 1. What Is a Variable?

In Python, a **variable is a name that refers to an object**.

When you write:

```python
name = "Alice"
```

Python does not simply put `"Alice"` inside a box called `name`. Instead:

1. Python creates a string object containing `"Alice"`.
2. The name `name` is associated with that object.
3. You can later make `name` refer to another object.

```python
name = "Alice"
name = "Bob"
```

After the second assignment, `name` refers to `"Bob"`.

A useful mental model is:

```text
name ───────► "Alice"
```

After reassignment:

```text
name ───────► "Bob"
```

The variable is the **name/reference**, while `"Alice"` and `"Bob"` are **objects**.

---

# 2. Creating a Variable

Python creates a variable when you assign a value to a name.

```python
name = "Alice"
age = 25
price = 19.99
is_active = True
```

Python determines the type of the object automatically.

```python
name = "Alice"       # str
age = 25             # int
price = 19.99        # float
is_active = True     # bool
```

You can inspect the type using `type()`:

```python
print(type(name))
print(type(age))
print(type(price))
print(type(is_active))
```

Output:

```text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

---

# 3. Assignment Operator

The `=` symbol is called the **assignment operator**.

```python
age = 25
```

It means:

> Make the name `age` refer to the object `25`.

It does **not** mean "age is mathematically equal to 25."

For comparison, Python uses `==`:

```python
age = 25

print(age == 25)
```

Output:

```text
True
```

### Important Difference

```python
x = 10
```

means assignment.

```python
x == 10
```

means comparison.

---

# 4. Dynamic Typing

Python is a **dynamically typed language**.

You do not normally have to specify a variable's type when assigning a value.

```python
data = 42
```

Python knows that the object is an integer.

You can later make the same name refer to an object of another type:

```python
data = 42

print(type(data))

data = "Hello"

print(type(data))
```

Output:

```text
<class 'int'>
<class 'str'>
```

The name `data` did not permanently become an integer. It simply referred to an integer object first and a string object later.

---

# 5. Variables Refer to Objects

This is one of the most important concepts for understanding Python.

Consider:

```python
x = 10
y = x
```

A simplified model is:

```text
x ──► 10
       ▲
       │
y ─────┘
```

Both `x` and `y` refer to the same integer object.

If you then do:

```python
x = 20
```

Python makes `x` refer to another object:

```text
x ──► 20

y ──► 10
```

Changing what `x` refers to does not change `y`.

```python
x = 20

print(x)  # 20
print(y)  # 10
```

---

# 6. Object Identity

Python objects have an **identity**, a **type**, and a **value**.

You can inspect an object's identity using `id()`:

```python
x = 10

print(id(x))
```

The exact number is implementation-dependent.

You can compare object identity using `is`:

```python
x = None

print(x is None)
```

Output:

```text
True
```

### `==` vs `is`

`==` checks whether values are equal.

```python
a = [1, 2]
b = [1, 2]

print(a == b)
```

Output:

```text
True
```

`is` checks whether two names refer to the same object.

```python
print(a is b)
```

Usually:

```text
False
```

because `a` and `b` are separate list objects.

### Rule

Use:

```python
==
```

for value equality.

Use:

```python
is
```

for object identity.

A common example is:

```python
if value is None:
    print("No value")
```

---

# 7. Basic Python Data Types

Variables can refer to many different types of objects.

## Integer

```python
age = 25
```

Type:

```python
int
```

## Float

```python
temperature = 36.5
```

Type:

```python
float
```

## String

```python
name = "Alice"
```

Type:

```python
str
```

## Boolean

```python
is_logged_in = True
```

Type:

```python
bool
```

## List

```python
skills = ["Python", "JavaScript", "React"]
```

Type:

```python
list
```

## Tuple

```python
coordinates = (10, 20)
```

Type:

```python
tuple
```

## Set

```python
unique_numbers = {1, 2, 3}
```

Type:

```python
set
```

## Dictionary

```python
user = {
    "name": "Alice",
    "age": 25
}
```

Type:

```python
dict
```

## None

```python
result = None
```

`None` represents the absence of a value.

Its type is:

```python
NoneType
```

---

# 8. Checking a Variable's Type

Use the built-in `type()` function:

```python
age = 25

print(type(age))
```

You can also use `isinstance()` when checking whether an object belongs to a type:

```python
age = 25

print(isinstance(age, int))
```

Output:

```text
True
```

`isinstance()` is generally more useful when writing programs that need to check types.

---

# 9. Variable Naming Rules

Python variable names can contain:

* Uppercase letters: `A-Z`
* Lowercase letters: `a-z`
* Digits: `0-9`
* Underscores: `_`

Example:

```python
user_name = "Alice"
age2 = 30
_private_value = 100
```

## A variable cannot start with a digit

Invalid:

```python
2name = "Alice"
```

Valid:

```python
name2 = "Alice"
```

## Spaces are not allowed

Invalid:

```python
user name = "Alice"
```

Use underscores:

```python
user_name = "Alice"
```

## Special characters are not allowed

Invalid:

```python
user-name = "Alice"
```

Python interprets `-` as an operator.

Use:

```python
user_name = "Alice"
```

---

# 10. Variable Names Are Case-Sensitive

Python treats uppercase and lowercase names as different.

```python
age = 20
Age = 30
AGE = 40
```

These are three different names.

```python
print(age)
print(Age)
print(AGE)
```

Output:

```text
20
30
40
```

---

# 11. Python Keywords

Python has reserved keywords that have special meanings.

Examples include:

```text
if
else
elif
for
while
def
class
return
import
from
try
except
True
False
None
and
or
not
```

You cannot use these as ordinary variable names.

Invalid:

```python
class = "Python"
```

Invalid:

```python
if = 10
```

You can see Python's keywords using:

```python
import keyword

print(keyword.kwlist)
```

---

# 12. Naming Conventions — PEP 8

Python's standard style guide recommends **snake_case** for ordinary variable names.

Good:

```python
first_name = "Alice"
last_name = "Smith"
total_price = 100
user_account = "admin"
```

Avoid:

```python
firstname = "Alice"
firstName = "Alice"
FIRSTNAME = "Alice"
```

For ordinary variables, prefer:

```python
first_name
```

---

# 13. Descriptive Variable Names

Choose names that explain what the data represents.

Poor:

```python
x = 500
```

Better:

```python
account_balance = 500
```

Poor:

```python
n = 25
```

Better:

```python
student_age = 25
```

Descriptive names make programs easier to read and maintain.

---

# 14. Constants

Python does not have a special keyword that makes a variable permanently constant.

Instead, programmers use uppercase names as a convention.

```python
MAX_CONNECTIONS = 100
PI = 3.14159
DATABASE_TIMEOUT = 30
```

The uppercase name communicates:

> This value is intended not to be changed.

However, Python will not prevent you from changing it:

```python
MAX_CONNECTIONS = 200
```

The convention is about communication and code style.

---

# 15. Multiple Assignment

Python allows several variables to be assigned in one statement.

```python
x, y, z = 10, 20, 30
```

This is equivalent conceptually to:

```python
x = 10
y = 20
z = 30
```

You can also assign the same value to several names:

```python
a = b = c = 0
```

Now:

```text
a ──► 0
b ──► 0
c ──► 0
```

---

# 16. Variable Unpacking

Python supports unpacking values from sequences.

```python
numbers = [10, 20, 30]

x, y, z = numbers
```

Now:

```python
print(x)  # 10
print(y)  # 20
print(z)  # 30
```

The number of variables normally has to match the number of values.

This causes an error:

```python
x, y = [10, 20, 30]
```

because there are three values but only two variables.

---

# 17. Extended Unpacking

Python also supports `*` during unpacking.

```python
numbers = [1, 2, 3, 4, 5]

first, *middle, last = numbers
```

Now:

```python
print(first)   # 1
print(middle)  # [2, 3, 4]
print(last)    # 5
```

The `*middle` variable collects the remaining values into a list.

---

# 18. Swapping Variables

Python allows you to swap variables without a temporary variable.

```python
x = 10
y = 20

x, y = y, x
```

Afterward:

```python
print(x)  # 20
print(y)  # 10
```

This is a common and useful Python feature.

---

# 19. Reassigning Variables

Variables can be reassigned.

```python
score = 50

score = 75

score = 100
```

The final value is:

```text
100
```

You can also change the type:

```python
value = 10
value = "Python"
value = True
```

This is possible because Python uses dynamic typing.

---

# 20. Mutable vs Immutable Objects

This is an important concept when working with variables.

Some Python objects are **mutable**, meaning their contents can be changed.

Examples:

```text
list
dict
set
```

Other objects are **immutable**, meaning they cannot be changed after creation.

Examples include:

```text
int
float
str
tuple
bool
```

### Example of a mutable list

```python
numbers = [1, 2, 3]

numbers.append(4)

print(numbers)
```

Output:

```text
[1, 2, 3, 4]
```

The list object itself was modified.

### Example of an immutable integer

```python
x = 10

x = x + 1
```

The integer `10` was not modified.

Instead, Python creates/references another integer value and makes `x` refer to it.

---

# 21. Variables and Mutable Objects

This is especially important:

```python
a = [1, 2, 3]
b = a
```

Both names refer to the same list.

```text
a ──► [1, 2, 3]
          ▲
          │
b ────────┘
```

If you modify the list through `b`:

```python
b.append(4)
```

then:

```python
print(a)
```

also produces:

```text
[1, 2, 3, 4]
```

Why?

Because `a` and `b` refer to the same list object.

---

# 22. Copying Mutable Objects

If you want a separate list, you can make a copy.

```python
a = [1, 2, 3]

b = a.copy()

b.append(4)

print(a)
print(b)
```

Output:

```text
[1, 2, 3]
[1, 2, 3, 4]
```

Now the lists are separate objects.

---

# 23. Variable Scope

A variable's **scope** determines where it can be accessed.

Common scopes include:

* Local scope
* Global scope
* Enclosing scope
* Built-in scope

These are commonly summarized as **LEGB**:

```text
L = Local
E = Enclosing
G = Global
B = Built-in
```

Example:

```python
name = "Alice"  # Global variable

def greet():
    message = "Hello"  # Local variable
    print(message)
    print(name)

greet()
```

`message` exists inside the function.

`name` exists in the global scope.

---

# 24. Local Variables

A variable created inside a function is normally local to that function.

```python
def calculate():
    result = 100
    print(result)

calculate()
```

This works.

But:

```python
print(result)
```

outside the function will cause a `NameError`, because `result` is local to the function.

---

# 25. Global Variables

A variable defined outside functions is generally in the global scope.

```python
app_name = "My Application"

def show_app():
    print(app_name)

show_app()
```

The function can read the global variable.

However, modifying global state from functions should generally be done carefully.

---

# 26. The `global` Keyword

Python provides `global` when you explicitly want to assign to a global variable from inside a function.

```python
counter = 0

def increase():
    global counter
    counter += 1

increase()

print(counter)
```

Output:

```text
1
```

However, excessive use of global variables can make programs harder to understand and test. Prefer passing values into functions and returning results when possible.

---

# 27. The `nonlocal` Keyword

`nonlocal` is used with nested functions when you want to modify a variable from an enclosing function scope.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner
```

This is more advanced and can be studied after understanding functions and scope.

---

# 28. Type Conversion

You can convert values from one type to another when appropriate.

### String to integer

```python
age = "25"

age = int(age)

print(age)
print(type(age))
```

### Integer to string

```python
age = 25

age_text = str(age)
```

### String to float

```python
price = "19.99"

price = float(price)
```

### Integer to float

```python
number = 10

result = float(number)
```

Be careful: not every conversion is valid.

```python
number = int("hello")
```

This causes a `ValueError`.

---

# 29. Variable Annotations

Python allows you to document the expected type of a variable using a **type annotation**.

```python
name: str = "Alice"
age: int = 25
price: float = 19.99
is_active: bool = True
```

Type annotations do not normally force Python to use that type at runtime.

For example:

```python
age: int = "hello"
```

Python does not automatically reject this assignment simply because of the annotation.

Type checkers such as mypy or Pyright can detect problems like this.

---

# 30. Type Inference

Python can often infer the type from the assigned value.

```python
name = "Alice"
age = 25
price = 19.99
```

You do not need:

```python
name: str = "Alice"
age: int = 25
price: float = 19.99
```

Annotations become especially useful in larger projects, APIs, libraries, and team environments.

---

# 31. The Special Value `None`

`None` represents the absence of a value.

```python
result = None
```

You can later assign a real value:

```python
result = 100
```

`None` is commonly used when:

* A function has no meaningful result.
* A value has not been provided.
* An optional value is missing.
* A variable needs an initial placeholder.

Example:

```python
username = None

if username is None:
    print("No username provided")
```

Use:

```python
is None
```

rather than:

```python
== None
```

---

# 32. Augmented Assignment Operators

Python provides shortcuts for updating variables.

Instead of:

```python
score = score + 10
```

you can write:

```python
score += 10
```

Other examples:

```python
x -= 5
x *= 2
x /= 2
x //= 2
x %= 3
x **= 2
```

Example:

```python
balance = 100

balance += 50

print(balance)
```

Output:

```text
150
```

---

# 33. Variables in Expressions

Variables can be used in calculations and expressions.

```python
price = 100
quantity = 3

total = price * quantity

print(total)
```

Output:

```text
300
```

Another example:

```python
first_name = "Alice"
last_name = "Smith"

full_name = first_name + " " + last_name

print(full_name)
```

Output:

```text
Alice Smith
```

---

# 34. Variables and User Input

Variables are commonly used to store information entered by a user.

```python
name = input("Enter your name: ")

print("Hello", name)
```

Important:

`input()` returns a string.

Therefore:

```python
age = input("Enter your age: ")
```

means `age` is initially a string.

If you need an integer:

```python
age = int(input("Enter your age: "))
```

---

# 35. Variables and Formatted Strings

Variables can be inserted into strings using f-strings.

```python
name = "Alice"
age = 25

message = f"My name is {name} and I am {age} years old."

print(message)
```

Output:

```text
My name is Alice and I am 25 years old.
```

This is one of the most common ways to use variables in strings.

---

# 36. Deleting a Variable

Python provides the `del` statement.

```python
name = "Alice"

del name
```

After this, attempting:

```python
print(name)
```

will result in a `NameError` because the name is no longer defined.

You can also use `del` with items inside mutable objects:

```python
numbers = [10, 20, 30]

del numbers[1]

print(numbers)
```

Output:

```text
[10, 30]
```

---

# 37. Variables Do Not Need to Be Declared First

In some languages you might write something like:

```text
int age;
```

before assigning a value.

Python normally does not require this.

You can simply write:

```python
age = 25
```

The assignment creates the name.

---

# 38. Variables Must Exist Before Being Read

This causes an error:

```python
print(username)
```

if `username` has never been defined.

Python will raise:

```text
NameError
```

Correct:

```python
username = "Alice"

print(username)
```

---

# 39. Variable Names and Built-in Functions

Avoid using important built-in names as variables.

For example:

```python
list = [1, 2, 3]
```

This technically creates a variable, but it shadows Python's built-in `list`.

Similarly:

```python
str = "hello"
int = 10
sum = 100
```

These names have special built-in meanings.

Prefer:

```python
numbers = [1, 2, 3]
text = "hello"
number = 10
total = 100
```

This avoids accidentally hiding built-in functions and types.

---

# 40. Common Variable Mistakes

## Mistake 1 — Starting with a number

```python
1name = "Alice"
```

Invalid.

Use:

```python
name1 = "Alice"
```

---

## Mistake 2 — Using spaces

```python
first name = "Alice"
```

Invalid.

Use:

```python
first_name = "Alice"
```

---

## Mistake 3 — Confusing `=` and `==`

Incorrect:

```python
if age = 18:
```

Correct:

```python
if age == 18:
```

---

## Mistake 4 — Using a keyword

Invalid:

```python
class = "Python"
```

Use:

```python
programming_language = "Python"
```

---

## Mistake 5 — Reading an undefined variable

```python
print(username)
```

before:

```python
username = "Alice"
```

This produces a `NameError`.

---

## Mistake 6 — Forgetting that `input()` returns a string

```python
age = input("Age: ")

print(age + 1)
```

This causes a type error because `age` is a string.

Correct:

```python
age = int(input("Age: "))

print(age + 1)
```

---

# 41. Variables in Python Memory

A simplified representation:

```python
name = "Alice"
age = 25
```

can be imagined as:

```text
Variable names          Objects

name  ───────────────►  "Alice"
age   ───────────────►  25
```

Python's actual memory management is more complicated than this diagram, but this model is useful for learning.

The important idea is:

> Variables are names that reference objects.

---

# 42. Garbage Collection and Unused Objects

Python manages memory automatically.

Consider:

```python
name = "Alice"

name = "Bob"
```

After the second assignment, `name` no longer refers to `"Alice"`.

If no other references to that object exist, Python can eventually reclaim the object's memory.

Python uses automatic memory management, including reference counting in the standard CPython implementation and a garbage collector for certain reference cycles.

As a beginner, you generally do not need to manually free ordinary Python objects.

---

# 43. Variables Inside Collections

Variables can contain collections of other values.

### List

```python
languages = ["Python", "JavaScript", "Java"]
```

### Dictionary

```python
user = {
    "name": "Alice",
    "age": 25
}
```

You can access the values:

```python
print(user["name"])
print(user["age"])
```

Variables are therefore not limited to simple values such as integers and strings.

---

# 44. Variable Naming for Different Purposes

A useful naming convention is:

```python
# Boolean
is_active = True
has_permission = False
can_edit = True

# Numbers
user_count = 100
total_price = 2500

# Strings
first_name = "Alice"
email_address = "alice@example.com"

# Collections
user_list = []
product_data = {}
unique_ids = set()
```

For Boolean variables, names beginning with words such as:

```text
is_
has_
can_
should_
```

often make the code easier to understand.

---

# 45. Variables and Functions

Functions can receive variables as arguments.

```python
def greet(name):
    print(f"Hello, {name}!")

username = "Alice"

greet(username)
```

Here:

```text
username
```

is passed into the function and becomes:

```text
name
```

inside the function.

Functions can also return values that are assigned to variables:

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

Output:

```text
30
```

This pattern is fundamental to Python programming:

```text
input → function → result → variable
```

---

# 46. Variable Lifetime

A variable's lifetime depends on its scope and references.

For example:

```python
def calculate():
    result = 100
    print(result)
```

The local name `result` exists while the relevant function execution and scope are active.

Global names generally exist for the lifetime of the module/program environment in which they are defined.

The lifetime of the **object** and the lifetime of a **variable name** are related but not necessarily identical.

---

# 47. Important Terminology

As you continue learning Python, understand these terms:

### Variable

A name bound to an object.

```python
age = 25
```

### Object

A value created and managed by Python.

```python
25
```

is an integer object.

### Type

Defines what kind of object something is.

```python
type(25)
```

returns:

```text
int
```

### Reference

A name can refer to an object.

```python
age = 25
```

### Assignment

Associates a name with an object.

```python
age = 25
```

### Reassignment

Makes a name refer to another object.

```python
age = 25
age = 30
```

### Mutable

An object's contents can be changed.

Example:

```python
list
```

### Immutable

An object's contents cannot be changed after creation.

Example:

```python
int
str
tuple
```

### Scope

The region of a program where a name can be accessed.

---

# 48. A Complete Example

Here is a small program that demonstrates many variable concepts:

```python
# Basic variables
first_name = "Alice"
last_name = "Smith"
age = 25
height = 1.68
is_student = True

# Calculated variable
birth_year = 2026 - age

# String formatting
full_name = f"{first_name} {last_name}"

# Collection
skills = ["Python", "JavaScript", "React"]

# Dictionary
user = {
    "name": full_name,
    "age": age,
    "student": is_student
}

# Output
print("Name:", full_name)
print("Age:", age)
print("Birth year:", birth_year)
print("Height:", height)
print("Student:", is_student)
print("Skills:", skills)
print("User:", user)

# Type checking
print(type(age))
print(type(full_name))
print(type(skills))

# Boolean check
if is_student:
    print(f"{full_name} is a student.")
```

---

# 49. Quick Reference

| Concept             | Example                    |
| ------------------- | -------------------------- |
| Assignment          | `age = 25`                 |
| String              | `name = "Alice"`           |
| Integer             | `age = 25`                 |
| Float               | `price = 19.99`            |
| Boolean             | `active = True`            |
| None                | `result = None`            |
| List                | `items = [1, 2, 3]`        |
| Tuple               | `point = (10, 20)`         |
| Set                 | `ids = {1, 2, 3}`          |
| Dictionary          | `user = {"name": "Alice"}` |
| Type checking       | `type(value)`              |
| Type testing        | `isinstance(value, int)`   |
| Equality            | `a == b`                   |
| Identity            | `a is b`                   |
| Multiple assignment | `x, y = 10, 20`            |
| Same value          | `a = b = 0`                |
| Swapping            | `x, y = y, x`              |
| Unpacking           | `x, y, z = values`         |
| Type conversion     | `int("10")`                |
| Type annotation     | `age: int = 25`            |
| Delete name         | `del age`                  |
| Increment           | `count += 1`               |
| User input          | `name = input()`           |

---

# 50. What You Should Remember as a Beginner

The most important ideas are:

1. **A variable is a name that refers to an object.**

2. **Python is dynamically typed.**

3. **You create variables through assignment.**

```python
age = 25
```

4. **A variable can be reassigned.**

```python
age = 25
age = 30
```

5. **Different variables can refer to the same object.**

```python
a = [1, 2]
b = a
```

6. **Some objects are mutable and others are immutable.**

7. **`==` compares values, while `is` checks identity.**

8. **Variable names are case-sensitive.**

9. **Use `snake_case` for normal variable names.**

10. **Avoid Python keywords and important built-in names.**

11. **Use descriptive names.**

12. **Understand scope before working heavily with functions.**

13. **`input()` normally returns a string.**

14. **Use type conversion when necessary.**

15. **Type annotations document expected types but normally do not enforce them at runtime.**

16. **`None` represents the absence of a value.**

17. **Python automatically manages memory, so beginners normally do not manually free objects.**

---

# 51. Practice Exercises

## Exercise 1 — Basic Variables

Create variables for:

```text
name
age
country
height
is_student
```

Print each variable and its type.

---

## Exercise 2 — Reassignment

Create:

```python
score = 50
```

Then change it to:

```python
score = 100
```

Print the result.

---

## Exercise 3 — User Input

Ask the user for:

```text
Name
Age
```

Convert the age to an integer and print:

```text
Hello Alice, you are 25 years old.
```

---

## Exercise 4 — Multiple Assignment

Create three variables:

```text
first_name
last_name
age
```

using a single assignment statement.

---

## Exercise 5 — Swapping

Create:

```python
a = 100
b = 200
```

Swap their values using Python's unpacking syntax.

---

## Exercise 6 — Mutable Objects

Create:

```python
numbers = [1, 2, 3]
```

Assign:

```python
other_numbers = numbers
```

Append `4` using `other_numbers`.

Then print both variables and explain why both contain `4`.

---

## Exercise 7 — Type Conversion

Start with:

```python
price = "150"
quantity = "3"
```

Convert both to integers and calculate:

```text
total = price × quantity
```

---

## Exercise 8 — Type Annotations

Create variables using type annotations:

```python
name: str
age: int
price: float
is_active: bool
```

Assign appropriate values to each.

---

# Final Mental Model

When you see:

```python
user_name = "Alice"
```

think:

```text
        references
user_name ─────────────► "Alice"
                         │
                         └── string object
```

When you see:

```python
user_name = "Bob"
```

think:

```text
user_name ─────────────► "Bob"
```

The name has been **reassigned**.

Understanding this distinction between **names, references, objects, types, values, mutability, and scope** will make many later Python topics—especially functions, lists, dictionaries, classes, and object-oriented programming—much easier to understand.

## Author

**JAGUAR HUNTER**
Python Project Documentation
