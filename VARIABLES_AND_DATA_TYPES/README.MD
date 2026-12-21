## VARIABLE AND DATA TYPES

variables are named containers used to store data values, while data types define the kind of value a variable holds and what operations can be performed on it

Python is **dynamically typed**, meaning you do not need to declare a variable's type before assigning a value—Python automatically determines it at runtime.

Variables are created the moment you assign a value to them using the = operator.

```py
username = "Alex"      # String
user_age = 28          # Integer
is_active = True       # Boolean

```

**Naming rules**. Variable names must start with a letter or an underscore (_), cannot start with a number, and can only contain alphanumeric characters and underscores (e.g., my_var_1).

**Case sensitivity**. age, Age, and AGE are treated as three separate variables.

**Reassignment**. Because Python is dynamically typed, a variable can be reassigned to a completely different data type later in the code (e.g., changing x = 10 to x = "ten").

**Snake case convention**. Standard Python style (PEP 8) uses lowercase words separated by underscores for variable names, such as total_score.


**Mutability**. Mutable types __(list, dict, set)__ can be modified in place after creation, whereas immutable types __(int, float, str, tuple, bool)__ cannot be altered without creating a new object in memory.

**Strings (str)**. Sequences of Unicode characters enclosed in single __('...')__, double __("...")__, or triple __('''...''')__ quotes.

**Numeric types (int, float, complex)**. int stores whole numbers of arbitrary precision, float stores decimal numbers, and complex stores numbers with real and imaginary parts.

**Lists (list) vs. Tuples (tuple)**. Both store ordered collections of items that can contain mixed data types, but lists use square brackets [] and can be edited, while tuples use parentheses () and are fixed.

**Dictionaries (dict)**. Store data as unordered (insertion-ordered since Python 3.7) key-value pairs using curly braces {}, allowing fast lookups by key.

**Sets (set)**. Unordered collections of unique items using curly braces {}, automatically removing duplicates.
