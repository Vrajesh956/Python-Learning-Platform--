"""
Curriculum database containing structured course content for all 16 Python Chapters.
Includes Notes, Flashcards, Executable Code Examples, MCQ Quizzes with explanations, and Mini Projects.
Also includes 7 structured Course Modules based on the official syllabus with detailed notes.
"""

# ─────────────────────────────────────────────────────────────────────────────
# 7-MODULE COURSE SYLLABUS
# Each module groups related chapters and carries a full set of detailed notes.
# ─────────────────────────────────────────────────────────────────────────────
MODULES = [
    {
        "id": 1,
        "title": "Python Fundamentals",
        "icon": "🐍",
        "chapters": [1, 2, 3, 4],
        "description": (
            "Python introduction, syntax, variables, data types, operators, "
            "input-output, simple programs and calculator-type activity."
        ),
        "notes": (
            "### 🐍 Module 1 — Python Fundamentals\n"
            "This module lays the complete foundation for Python programming. By the end you will "
            "understand Python's ecosystem, write your first programs, and work confidently with "
            "every primitive data type and operator Python offers.\n\n"

            "#### 📌 What is Python?\n"
            "- **High-Level Language**: Abstracts away machine-level details so you focus on logic.\n"
            "- **Interpreted**: Code is executed line-by-line at runtime — no compilation step.\n"
            "- **Dynamically Typed**: Variable types are inferred at runtime — no explicit declarations.\n"
            "- **General-Purpose**: Used in web development, data science, AI, automation, scripting.\n"
            "- **Batteries Included**: Rich standard library ships with Python itself.\n\n"

            "#### 🔧 Python Installation & Setup\n"
            "- Download Python 3.x from python.org and add to system PATH.\n"
            "- Use `python --version` in terminal to confirm installation.\n"
            "- Recommended IDEs: VS Code, PyCharm, or the built-in IDLE editor.\n\n"

            "```python\n"
            "# Your very first Python program\n"
            "print('Hello, World!')       # Outputs text to the console\n"
            "print(type(42))             # <class 'int'>\n"
            "print(type(3.14))           # <class 'float'>\n"
            "print(type('text'))         # <class 'str'>\n"
            "print(type(True))           # <class 'bool'>\n"
            "```\n\n"

            "#### 📦 Variables & Assignment\n"
            "- **Variables** are named containers that store data values in memory.\n"
            "- Assignment uses the `=` operator. Python auto-detects the type.\n"
            "- **Naming Rules**: Start with letter or `_`, case-sensitive, no reserved keywords.\n"
            "- **Multiple Assignment**: `x, y, z = 1, 2, 3` (tuple unpacking).\n"
            "- **Augmented Assignment**: `x += 5` is shorthand for `x = x + 5`.\n\n"

            "```python\n"
            "name   = 'Alice'        # str\n"
            "age    = 25             # int\n"
            "height = 5.7            # float\n"
            "active = True           # bool\n"
            "a, b, c = 10, 20, 30   # multiple assignment\n"
            "print(f'{name} is {age} years old')  # f-string formatting\n"
            "```\n\n"

            "#### 🔢 Data Types In-Depth\n"
            "- **int**: Whole numbers of unlimited precision — `42`, `-7`, `0`.\n"
            "- **float**: 64-bit decimal numbers — `3.14`, `-0.001`, `1.5e10`.\n"
            "- **str**: Immutable Unicode text — `'hello'`, `\"world\"`, triple-quoted blocks.\n"
            "- **bool**: Subtype of int; `True == 1` and `False == 0`.\n"
            "- **NoneType**: Represents absence of value — `None`.\n"
            "- **Type Casting**: `int()`, `float()`, `str()`, `bool()` convert between types.\n\n"

            "```python\n"
            "# Type casting examples\n"
            "s = '42'\n"
            "n = int(s)           # string -> int\n"
            "f = float(n)         # int -> float\n"
            "b = bool(0)          # 0 -> False\n"
            "print(n, f, b)       # 42  42.0  False\n"
            "```\n\n"

            "#### ➕ Operators\n"
            "- **Arithmetic**: `+`, `-`, `*`, `/`, `//` (floor div), `%` (modulus), `**` (power).\n"
            "- **Comparison**: `==`, `!=`, `>`, `<`, `>=`, `<=` — always return bool.\n"
            "- **Logical**: `and`, `or`, `not` — used to combine boolean expressions.\n"
            "- **Assignment**: `=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`.\n"
            "- **Membership**: `in`, `not in` — checks if value exists in a sequence.\n"
            "- **Identity**: `is`, `is not` — checks if two variables point to same object.\n\n"

            "```python\n"
            "# Operator showcase\n"
            "print(10 // 3)   # 3   (floor division)\n"
            "print(10 %  3)   # 1   (modulus / remainder)\n"
            "print(2 ** 8)    # 256 (exponentiation)\n"
            "x = 5\n"
            "print(x >= 3 and x < 10)  # True\n"
            "print('a' in 'apple')      # True\n"
            "```\n\n"

            "#### 🖥️ Input / Output\n"
            "- `print()` writes to standard output; supports `sep=` and `end=` arguments.\n"
            "- `input()` reads a line from the user and always returns a **string**.\n"
            "- **f-strings** (Python 3.6+): `f'Name: {name}'` — fastest and most readable.\n"
            "- `.format()`: `'Hi {}'.format(name)` — older style, still widely seen.\n\n"

            "```python\n"
            "# Simple calculator activity\n"
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "print(f'Sum     : {a + b}')\n"
            "print(f'Diff    : {a - b}')\n"
            "print(f'Product : {a * b}')\n"
            "print(f'Quotient: {a / b:.2f}')\n"
            "```"
        )
    },
    {
        "id": 2,
        "title": "Control Flow and Functions",
        "icon": "🔀",
        "chapters": [5, 6, 7],
        "description": (
            "Conditions, loops, range, break/continue/pass, functions, "
            "parameters, return values, lambda/recursion basics and modular tasks."
        ),
        "notes": (
            "### 🔀 Module 2 — Control Flow and Functions\n"
            "Control flow allows your programs to make decisions and repeat actions. "
            "Functions transform code into reusable, modular units.\n\n"

            "#### 🔀 Conditional Statements\n"
            "- **if / elif / else**: Execute blocks based on boolean conditions.\n"
            "- Python uses **indentation (4 spaces)** to define code blocks — no braces.\n"
            "- **Ternary Operator**: `x = 'A' if score >= 90 else 'B'` — one-line if/else.\n\n"

            "```python\n"
            "score = 75\n"
            "if score >= 90:\n"
            "    grade = 'A'\n"
            "elif score >= 75:\n"
            "    grade = 'B'\n"
            "elif score >= 60:\n"
            "    grade = 'C'\n"
            "else:\n"
            "    grade = 'F'\n"
            "print(f'Grade: {grade}')  # Grade: B\n\n"
            "# Ternary\n"
            "status = 'Pass' if score >= 50 else 'Fail'\n"
            "```\n\n"

            "#### 🔁 for Loop — Detailed Guide\n"
            "The `for` loop iterates over every item in an **iterable** (list, tuple, string, range, dict, set, etc.) one by one.\n\n"
            "**Syntax:**\n"
            "```\n"
            "for <variable> in <iterable>:\n"
            "    # body executed for each item\n"
            "```\n\n"
            "**Key Concepts:**\n"
            "- **`range(stop)`** — integers from 0 to stop-1.\n"
            "- **`range(start, stop)`** — integers from start to stop-1.\n"
            "- **`range(start, stop, step)`** — with custom step (can be negative).\n"
            "- **`enumerate(iterable)`** — yields `(index, value)` pairs — avoids manual counter.\n"
            "- **`zip(a, b)`** — iterates two sequences in parallel, pair by pair.\n"
            "- **`break`** — immediately exits the loop.\n"
            "- **`continue`** — skips the rest of the current iteration and jumps to the next.\n"
            "- **`else` clause** — runs only if the loop finished **without** hitting `break`.\n"
            "- **Nested for loops** — an inner loop runs fully for each iteration of the outer loop.\n\n"

            "```python\n"
            "# 1. Basic for loop over a list\n"
            "fruits = ['apple', 'banana', 'cherry']\n"
            "for fruit in fruits:\n"
            "    print(fruit)          # apple  banana  cherry\n\n"

            "# 2. range() — count 1 to 5\n"
            "for i in range(1, 6):\n"
            "    print(i, end=' ')     # 1 2 3 4 5\n\n"

            "# 3. range() with step — even numbers\n"
            "for n in range(0, 11, 2):\n"
            "    print(n, end=' ')     # 0 2 4 6 8 10\n\n"

            "# 4. enumerate — index + value\n"
            "languages = ['Python', 'Java', 'C++']\n"
            "for idx, lang in enumerate(languages, start=1):\n"
            "    print(f'{idx}. {lang}')\n"
            "# 1. Python  2. Java  3. C++\n\n"

            "# 5. zip — iterate two lists together\n"
            "names  = ['Alice', 'Bob', 'Carol']\n"
            "scores = [92, 85, 78]\n"
            "for name, score in zip(names, scores):\n"
            "    print(f'{name}: {score}')\n\n"

            "# 6. Iterating a string character by character\n"
            "for ch in 'Python':\n"
            "    print(ch, end='-')    # P-y-t-h-o-n-\n\n"

            "# 7. Iterating a dictionary\n"
            "student = {'name': 'Priya', 'age': 20, 'grade': 'A'}\n"
            "for key, val in student.items():\n"
            "    print(f'{key}: {val}')\n\n"

            "# 8. break — stop when target found\n"
            "numbers = [3, 7, 2, 9, 1]\n"
            "for num in numbers:\n"
            "    if num == 9:\n"
            "        print('Found 9!')\n"
            "        break\n\n"

            "# 9. continue — skip multiples of 3\n"
            "for n in range(1, 11):\n"
            "    if n % 3 == 0:\n"
            "        continue          # skip 3, 6, 9\n"
            "    print(n, end=' ')     # 1 2 4 5 7 8 10\n\n"

            "# 10. else clause — runs if no break\n"
            "for n in range(2, 10):\n"
            "    if 15 % n == 0:\n"
            "        print(f'Factor: {n}')\n"
            "        break\n"
            "else:\n"
            "    print('No factor found')\n\n"

            "# 11. Nested for loops — multiplication table\n"
            "for i in range(1, 4):\n"
            "    for j in range(1, 4):\n"
            "        print(f'{i}x{j}={i*j}', end='  ')\n"
            "    print()\n"
            "```\n\n"

            "#### 🔄 while Loop — Detailed Guide\n"
            "The `while` loop repeats its body **as long as** the condition evaluates to `True`. Use it when you don't know in advance how many iterations are needed.\n\n"
            "**Syntax:**\n"
            "```\n"
            "while <condition>:\n"
            "    # body\n"
            "```\n\n"
            "**Key Concepts:**\n"
            "- The condition is checked **before** each iteration — if initially False, body never runs.\n"
            "- **Infinite loop**: `while True:` — runs forever unless `break` is used.\n"
            "- **Counter pattern**: Initialize a variable before the loop and update it inside.\n"
            "- **Sentinel value**: Loop until a special user input signals to stop.\n"
            "- **`break`** — exits the while loop immediately.\n"
            "- **`continue`** — skips the rest of the body and re-checks the condition.\n"
            "- **`else` clause** — executes when the condition becomes False (not on `break`).\n"
            "- **`pass`** — placeholder when you need an empty loop body temporarily.\n"
            "- ⚠️ Always ensure the condition eventually becomes False to avoid infinite loops.\n\n"

            "```python\n"
            "# 1. Basic while loop — countdown\n"
            "count = 5\n"
            "while count > 0:\n"
            "    print(count, end=' ')   # 5 4 3 2 1\n"
            "    count -= 1              # update — prevents infinite loop\n"
            "print('Lift off!')\n\n"

            "# 2. while with user input (sentinel)\n"
            "total = 0\n"
            "while True:\n"
            "    entry = input('Enter a number (or q to quit): ')\n"
            "    if entry == 'q':\n"
            "        break\n"
            "    total += int(entry)\n"
            "print(f'Sum: {total}')\n\n"

            "# 3. Guess-the-number game\n"
            "secret = 42\n"
            "guess  = 0\n"
            "attempts = 0\n"
            "while guess != secret:\n"
            "    guess = int(input('Guess: '))\n"
            "    attempts += 1\n"
            "    if guess < secret:\n"
            "        print('Too low!')\n"
            "    elif guess > secret:\n"
            "        print('Too high!')\n"
            "print(f'Correct in {attempts} attempts!')\n\n"

            "# 4. continue — skip negative numbers\n"
            "nums = [4, -1, 7, -3, 2, -5, 9]\n"
            "idx = 0\n"
            "while idx < len(nums):\n"
            "    n = nums[idx]\n"
            "    idx += 1\n"
            "    if n < 0:\n"
            "        continue      # skip negatives\n"
            "    print(n, end=' ') # 4 7 2 9\n\n"

            "# 5. else clause — runs if condition went False naturally\n"
            "n = 1\n"
            "while n <= 5:\n"
            "    print(n, end=' ')  # 1 2 3 4 5\n"
            "    n += 1\n"
            "else:\n"
            "    print('\\nLoop finished normally')\n\n"

            "# 6. Nested while loops — print a right triangle\n"
            "row = 1\n"
            "while row <= 5:\n"
            "    col = 1\n"
            "    while col <= row:\n"
            "        print('*', end=' ')\n"
            "        col += 1\n"
            "    print()\n"
            "    row += 1\n"
            "# Output:\n"
            "# *\n"
            "# * *\n"
            "# * * *\n"
            "# * * * *\n"
            "# * * * * *\n"
            "```\n\n"

            "#### 📊 for vs while — Quick Comparison\n"
            "| Feature | `for` loop | `while` loop |\n"
            "|---------|-----------|-------------|\n"
            "| Best for | Known number of iterations | Unknown number of iterations |\n"
            "| Iterates over | Any iterable / range | Boolean condition |\n"
            "| Risk | Low — bounded by iterable | Higher — can become infinite |\n"
            "| Common use | Lists, strings, ranges | User input, game loops, polling |\n"
            "| Counter needed | No (range handles it) | Yes (must update manually) |\n\n"

            "#### ⚙️ Functions\n"
            "- Defined with `def` keyword followed by the function name and parentheses.\n"
            "- **Parameters**: Variables listed in the definition — placeholders for inputs.\n"
            "- **Arguments**: Actual values passed when the function is called.\n"
            "- **Default Arguments**: `def greet(name='User')` — used when arg is omitted.\n"
            "- **return**: Sends a value back to the caller; no return means None.\n"
            "- **`*args`**: Collects extra positional arguments as a tuple.\n"
            "- **`**kwargs`**: Collects extra keyword arguments as a dictionary.\n\n"

            "```python\n"
            "def calculate_area(length, width=1):\n"
            "    return length * width\n\n"
            "print(calculate_area(5, 3))   # 15\n"
            "print(calculate_area(7))      # 7\n\n"
            "def total(*nums):\n"
            "    return sum(nums)\n"
            "print(total(1, 2, 3, 4, 5))   # 15\n"
            "```\n\n"

            "#### λ Lambda Functions\n"
            "- Anonymous, one-expression functions: `lambda params: expression`.\n"
            "- Commonly used with `map()`, `filter()`, `sorted()`.\n\n"

            "```python\n"
            "square = lambda x: x ** 2\n"
            "print(square(4))             # 16\n\n"
            "nums = [5, 2, 8, 1, 9, 3]\n"
            "evens  = list(filter(lambda x: x % 2 == 0, nums))  # [2, 8]\n"
            "doubled = list(map(lambda x: x * 2, nums))         # [10,4,16,2,18,6]\n"
            "```\n\n"

            "#### 🔁 Recursion Basics\n"
            "- A function that calls itself to solve a smaller sub-problem.\n"
            "- Must have a **base case** to stop infinite recursion.\n"
            "- Python default recursion limit: 1000 calls (`sys.setrecursionlimit`).\n\n"

            "```python\n"
            "def factorial(n):\n"
            "    if n <= 1:          # base case\n"
            "        return 1\n"
            "    return n * factorial(n - 1)  # recursive call\n\n"
            "print(factorial(5))    # 120\n"
            "print(factorial(10))   # 3628800\n"
            "```"
        )
    },
    {
        "id": 3,
        "title": "Data Structures",
        "icon": "🗂️",
        "chapters": [8, 9, 10, 11],
        "description": (
            "Lists, tuples, sets, dictionaries, strings, indexing, slicing, "
            "nested structures and real data handling."
        ),
        "notes": (
            "### 🗂️ Module 3 — Data Structures\n"
            "Python's built-in data structures are the foundation of nearly every program. "
            "Choosing the right one is key to writing efficient, readable code.\n\n"

            "#### 📋 Lists — Ordered, Mutable\n"
            "- Created with square brackets: `[1, 2, 3]`.\n"
            "- **Zero-indexed**: First element is at index `[0]`.\n"
            "- **Negative indexing**: `[-1]` is last, `[-2]` second-to-last.\n"
            "- **Slicing**: `lst[start:stop:step]` returns a sub-list.\n"
            "- Common methods: `append()`, `insert()`, `remove()`, `pop()`, `sort()`, `reverse()`, `extend()`.\n\n"

            "```python\n"
            "fruits = ['apple', 'banana', 'cherry', 'date']\n"
            "print(fruits[0])        # apple\n"
            "print(fruits[-1])       # date\n"
            "print(fruits[1:3])      # ['banana', 'cherry']\n"
            "print(fruits[::-1])     # reversed list\n\n"
            "fruits.append('elderberry')\n"
            "fruits.sort()\n\n"
            "# List Comprehension\n"
            "squares = [x**2 for x in range(1, 6)]  # [1, 4, 9, 16, 25]\n"
            "evens   = [x for x in range(20) if x % 2 == 0]\n"
            "```\n\n"

            "#### 🔒 Tuples — Ordered, Immutable\n"
            "- Created with parentheses: `(1, 2, 3)` or simply `1, 2, 3`.\n"
            "- Cannot be changed after creation — faster than lists for read-only data.\n"
            "- **Tuple Packing & Unpacking**: `x, y = (10, 20)`.\n"
            "- Often used for fixed collections: coordinates, RGB colors, DB rows.\n\n"

            "```python\n"
            "point = (3, 7)\n"
            "x, y = point         # unpacking\n"
            "print(f'X={x}, Y={y}')\n\n"
            "def min_max(data):\n"
            "    return min(data), max(data)\n\n"
            "low, high = min_max([4, 1, 9, 2, 6])\n"
            "print(f'Min={low}, Max={high}')  # Min=1, Max=9\n"
            "```\n\n"

            "#### 📖 Dictionaries — Key-Value Mapping\n"
            "- Created with curly braces: `{'key': value}` or `dict(key=value)`.\n"
            "- Keys must be **hashable** (strings, numbers, tuples — not lists).\n"
            "- **Access**: `d['key']` raises `KeyError`; `d.get('key', default)` is safe.\n"
            "- Common methods: `keys()`, `values()`, `items()`, `update()`, `pop()`.\n"
            "- **Dict Comprehension**: `{k: v for k, v in pairs}`.\n\n"

            "```python\n"
            "student = {\n"
            "    'name': 'Priya',\n"
            "    'age' : 21,\n"
            "    'courses': ['Python', 'Math']\n"
            "}\n"
            "print(student['name'])                  # Priya\n"
            "print(student.get('grade', 'N/A'))      # N/A (safe fallback)\n\n"
            "for subject, score in {'Py': 95, 'ML': 88}.items():\n"
            "    print(f'{subject}: {score}')\n\n"
            "squared = {x: x**2 for x in range(1, 6)}\n"
            "```\n\n"

            "#### 🧩 Sets — Unordered, Unique Elements\n"
            "- Created with `{1, 2, 3}` or `set([1, 2, 2, 3])`.\n"
            "- Automatically removes duplicates.\n"
            "- **Set Operations**: `|` union, `&` intersection, `-` difference, `^` symmetric diff.\n"
            "- Use sets for fast O(1) lookup and removing duplicates from lists.\n\n"

            "```python\n"
            "a = {1, 2, 3, 4}\n"
            "b = {3, 4, 5, 6}\n"
            "print(a | b)   # {1, 2, 3, 4, 5, 6}  union\n"
            "print(a & b)   # {3, 4}               intersection\n"
            "print(a - b)   # {1, 2}               difference\n\n"
            "raw = [1, 2, 2, 3, 4, 4, 5]\n"
            "unique = list(set(raw))    # remove duplicates\n"
            "```\n\n"

            "#### 🔤 Strings — Immutable Sequences of Characters\n"
            "- Strings support all sequence operations: indexing, slicing, iteration.\n"
            "- **Methods**: `upper()`, `lower()`, `strip()`, `split()`, `join()`, `replace()`, `find()`.\n"
            "- **f-strings**: `f'Name: {name}'` for inline variable substitution.\n"
            "- Strings are **immutable** — methods return new strings, not modify in place.\n\n"

            "```python\n"
            "msg = '  Hello, Python World!  '\n"
            "print(msg.strip())             # 'Hello, Python World!'\n"
            "print(msg.upper())             # '  HELLO, PYTHON WORLD!  '\n"
            "words = msg.strip().split()    # ['Hello,', 'Python', 'World!']\n"
            "print(' | '.join(words))       # 'Hello, | Python | World!'\n\n"
            "text = 'CodenestProject'\n"
            "print(text[:8])    # Codenest\n"
            "print(text[::-1])  # tceJorPtsenenodC\n"
            "```"
        )
    },
    {
        "id": 4,
        "title": "File Handling and Exception Handling",
        "icon": "📁",
        "chapters": [12, 13],
        "description": (
            "Text/CSV files, file modes, exceptions, custom errors, "
            "logging and file-based storage activity."
        ),
        "notes": (
            "### 📁 Module 4 — File Handling and Exception Handling\n"
            "Robust programs must gracefully handle files and unexpected errors. "
            "This module teaches reading/writing data from disk and catching runtime exceptions.\n\n"

            "#### 📂 Opening Files — `open()` and Context Manager\n"
            "- `open(path, mode)` returns a file object for reading or writing.\n"
            "- Always use the `with` statement — it auto-closes the file when done.\n"
            "- **File Modes**:\n"
            "- **`'r'`** — Read (default). Error if file doesn't exist.\n"
            "- **`'w'`** — Write. Creates file; overwrites existing content.\n"
            "- **`'a'`** — Append. Adds to end without erasing existing content.\n"
            "- **`'x'`** — Exclusive create. Error if file exists.\n"
            "- **`'b'`** — Binary mode suffix (e.g. `'rb'`, `'wb'`).\n"
            "- **`'r+'`** — Read and write simultaneously.\n\n"

            "```python\n"
            "# Writing a file\n"
            "with open('notes.txt', 'w') as f:\n"
            "    f.write('Python is amazing!\\n')\n"
            "    f.write('File I/O is easy.\\n')\n\n"
            "# Reading entire file\n"
            "with open('notes.txt', 'r') as f:\n"
            "    content = f.read()\n"
            "    print(content)\n\n"
            "# Reading line by line (memory efficient)\n"
            "with open('notes.txt', 'r') as f:\n"
            "    for line in f:\n"
            "        print(line.strip())\n"
            "```\n\n"

            "#### 📊 CSV File Handling\n"
            "- CSV (Comma-Separated Values) is the most common format for tabular data.\n"
            "- Python's built-in `csv` module handles quoting, delimiters, and headers.\n"
            "- `csv.reader()` reads rows as lists; `csv.DictReader()` reads as dicts.\n\n"

            "```python\n"
            "import csv\n\n"
            "# Writing CSV\n"
            "with open('students.csv', 'w', newline='') as f:\n"
            "    writer = csv.writer(f)\n"
            "    writer.writerow(['Name', 'Score', 'Grade'])\n"
            "    writer.writerow(['Alice', 92, 'A'])\n"
            "    writer.writerow(['Bob',   78, 'B'])\n\n"
            "# Reading CSV with DictReader\n"
            "with open('students.csv', 'r') as f:\n"
            "    for row in csv.DictReader(f):\n"
            "        print(row['Name'], '->', row['Score'])\n"
            "```\n\n"

            "#### ⚠️ Exception Handling — try / except / else / finally\n"
            "- **try**: Wrap code that might raise an exception.\n"
            "- **except ExceptionType as e**: Catch and handle specific error types.\n"
            "- **else**: Runs only if no exception occurred in the try block.\n"
            "- **finally**: Always runs — perfect for cleanup (close file, release resource).\n"
            "- Multiple `except` blocks can handle different exception types.\n\n"

            "```python\n"
            "try:\n"
            "    num = int(input('Enter a number: '))\n"
            "    result = 100 / num\n"
            "except ValueError:\n"
            "    print('That was not a valid integer!')\n"
            "except ZeroDivisionError:\n"
            "    print('Cannot divide by zero!')\n"
            "else:\n"
            "    print(f'Result: {result:.2f}')\n"
            "finally:\n"
            "    print('Execution complete.')\n"
            "```\n\n"

            "#### 🛠️ Custom Exception Classes\n"
            "- Inherit from `Exception` to create domain-specific errors.\n"
            "- Use `raise` to trigger exceptions programmatically.\n\n"

            "```python\n"
            "class AgeError(Exception):\n"
            "    def __init__(self, age):\n"
            "        super().__init__(f'Invalid age: {age}. Must be 0-120.')\n\n"
            "def set_age(age):\n"
            "    if not (0 <= age <= 120):\n"
            "        raise AgeError(age)\n"
            "    return age\n\n"
            "try:\n"
            "    set_age(200)\n"
            "except AgeError as e:\n"
            "    print(e)\n"
            "```\n\n"

            "#### 📋 Logging\n"
            "- The `logging` module provides production-grade event tracking.\n"
            "- Levels (ascending severity): `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.\n\n"

            "```python\n"
            "import logging\n\n"
            "logging.basicConfig(\n"
            "    filename='app.log',\n"
            "    level=logging.DEBUG,\n"
            "    format='%(asctime)s - %(levelname)s - %(message)s'\n"
            ")\n\n"
            "logging.info('Application started')\n"
            "logging.warning('Low disk space detected')\n"
            "logging.error('Database connection failed')\n"
            "```"
        )
    },
    {
        "id": 5,
        "title": "Object-Oriented Programming",
        "icon": "🏗️",
        "chapters": [14],
        "description": (
            "Class, object, constructor, self, methods, inheritance, "
            "polymorphism, abstraction and reusable modules."
        ),
        "notes": (
            "### 🏗️ Module 5 — Object-Oriented Programming (OOP)\n"
            "OOP is a paradigm that models software as a collection of interacting objects. "
            "Python's OOP system is clean, powerful, and widely used in real-world development.\n\n"

            "#### 🔑 Classes and Objects\n"
            "- A **class** is a blueprint/template that defines attributes and behaviors.\n"
            "- An **object** (instance) is a concrete realization of a class in memory.\n"
            "- `class ClassName:` declares a class. Convention: PascalCase naming.\n"
            "- **`self`**: A reference to the current instance passed automatically to every method.\n\n"

            "```python\n"
            "class Dog:\n"
            "    species = 'Canis familiaris'   # class attribute\n\n"
            "    def __init__(self, name, breed, age):\n"
            "        self.name  = name          # instance attributes\n"
            "        self.breed = breed\n"
            "        self.age   = age\n\n"
            "    def bark(self):\n"
            "        return f'{self.name} says Woof!'\n\n"
            "    def __repr__(self):\n"
            "        return f'Dog({self.name!r}, {self.breed!r}, {self.age})'\n\n"
            "dog1 = Dog('Rex', 'Labrador', 4)\n"
            "print(dog1.bark())    # Rex says Woof!\n"
            "print(repr(dog1))     # Dog('Rex', 'Labrador', 4)\n"
            "```\n\n"

            "#### 🏛️ Encapsulation\n"
            "- Bundling data and methods inside a class and restricting direct access.\n"
            "- **Public**: `self.name` — accessible anywhere.\n"
            "- **Protected**: `self._balance` — convention; accessible but 'internal'.\n"
            "- **Private**: `self.__secret` — name-mangled to `_ClassName__secret`.\n"
            "- Use `@property` decorator to expose read-only or validated attributes.\n\n"

            "```python\n"
            "class BankAccount:\n"
            "    def __init__(self, owner, balance=0):\n"
            "        self.owner = owner\n"
            "        self.__balance = balance    # private\n\n"
            "    @property\n"
            "    def balance(self):\n"
            "        return self.__balance\n\n"
            "    def deposit(self, amount):\n"
            "        if amount > 0:\n"
            "            self.__balance += amount\n"
            "        return self\n\n"
            "acc = BankAccount('Alice', 1000)\n"
            "acc.deposit(500)\n"
            "print(acc.balance)   # 1500\n"
            "```\n\n"

            "#### 🧬 Inheritance\n"
            "- A child class inherits all attributes and methods from its parent class.\n"
            "- Use `super()` to call the parent's `__init__` or overridden methods.\n"
            "- **Single Inheritance**: `class Dog(Animal)`.\n"
            "- **Multiple Inheritance**: `class C(A, B)` — Python uses MRO (C3 linearization).\n\n"

            "```python\n"
            "class Animal:\n"
            "    def __init__(self, name):\n"
            "        self.name = name\n"
            "    def speak(self):\n"
            "        raise NotImplementedError\n\n"
            "class Cat(Animal):\n"
            "    def speak(self):\n"
            "        return f'{self.name} says Meow!'\n\n"
            "class Dog(Animal):\n"
            "    def speak(self):\n"
            "        return f'{self.name} says Woof!'\n\n"
            "animals = [Cat('Whiskers'), Dog('Rex')]\n"
            "for a in animals:\n"
            "    print(a.speak())\n"
            "```\n\n"

            "#### 🎭 Polymorphism & Abstraction\n"
            "- **Polymorphism**: Same method name behaves differently based on the object type.\n"
            "- **Duck Typing**: If it has a `speak()` method, call it — don't check the type.\n"
            "- **Abstract Classes**: Use `abc.ABC` and `@abstractmethod` to enforce a contract.\n\n"

            "```python\n"
            "from abc import ABC, abstractmethod\n\n"
            "class Shape(ABC):\n"
            "    @abstractmethod\n"
            "    def area(self): pass\n\n"
            "    @abstractmethod\n"
            "    def perimeter(self): pass\n\n"
            "class Circle(Shape):\n"
            "    def __init__(self, r): self.r = r\n"
            "    def area(self): return 3.14159 * self.r ** 2\n"
            "    def perimeter(self): return 2 * 3.14159 * self.r\n\n"
            "class Rectangle(Shape):\n"
            "    def __init__(self, w, h): self.w, self.h = w, h\n"
            "    def area(self): return self.w * self.h\n"
            "    def perimeter(self): return 2 * (self.w + self.h)\n\n"
            "shapes = [Circle(5), Rectangle(4, 6)]\n"
            "for s in shapes:\n"
            "    print(f'Area: {s.area():.2f}')\n"
            "```"
        )
    },
    {
        "id": 6,
        "title": "Database Connectivity",
        "icon": "🗄️",
        "chapters": [15, 16],
        "description": (
            "SQLite/MySQL connection, CRUD operations, table design, "
            "login/records/progress storage."
        ),
        "notes": (
            "### 🗄️ Module 6 — Database Connectivity\n"
            "Every real application stores data persistently. This module covers both "
            "the lightweight embedded SQLite database and the industry-standard MySQL server.\n\n"

            "#### 💾 SQLite with Python's `sqlite3`\n"
            "- SQLite is a file-based relational database — no server needed.\n"
            "- Perfect for desktop apps, prototyping, and local storage.\n"
            "- Python ships `sqlite3` in the standard library — no installation required.\n\n"

            "```python\n"
            "import sqlite3\n\n"
            "conn = sqlite3.connect('school.db')\n"
            "cursor = conn.cursor()\n\n"
            "cursor.execute('''\n"
            "    CREATE TABLE IF NOT EXISTS students (\n"
            "        id      INTEGER PRIMARY KEY AUTOINCREMENT,\n"
            "        name    TEXT    NOT NULL,\n"
            "        score   REAL    DEFAULT 0,\n"
            "        grade   TEXT\n"
            "    )\n"
            "''')\n"
            "conn.commit()\n"
            "```\n\n"

            "#### ✏️ CRUD Operations\n"
            "- **C**reate — `INSERT INTO` adds new rows.\n"
            "- **R**ead — `SELECT` retrieves rows matching conditions.\n"
            "- **U**pdate — `UPDATE ... SET ... WHERE` modifies existing rows.\n"
            "- **D**elete — `DELETE FROM ... WHERE` removes rows.\n"
            "- Always use **parameterized queries** (`?` placeholders) to prevent SQL injection.\n\n"

            "```python\n"
            "# INSERT (Create)\n"
            "cursor.execute('INSERT INTO students (name, score, grade) VALUES (?, ?, ?)',\n"
            "               ('Alice', 92.5, 'A'))\n"
            "conn.commit()\n\n"
            "# SELECT (Read)\n"
            "cursor.execute('SELECT * FROM students WHERE score >= ?', (80,))\n"
            "rows = cursor.fetchall()\n"
            "for row in rows:\n"
            "    print(row)\n\n"
            "# UPDATE\n"
            "cursor.execute('UPDATE students SET grade = ? WHERE name = ?', ('A+', 'Alice'))\n"
            "conn.commit()\n\n"
            "# DELETE\n"
            "cursor.execute('DELETE FROM students WHERE score < ?', (50,))\n"
            "conn.commit()\n"
            "conn.close()\n"
            "```\n\n"

            "#### 🏗️ Table Design Best Practices\n"
            "- **Primary Key**: Unique identifier for each row — use `INTEGER PRIMARY KEY AUTOINCREMENT`.\n"
            "- **NOT NULL**: Enforce required fields.\n"
            "- **FOREIGN KEY**: Link tables together (enable with `PRAGMA foreign_keys = ON`).\n"
            "- **Indexes**: Speed up frequent queries with `CREATE INDEX`.\n"
            "- **Normalization**: Avoid data duplication across tables (1NF, 2NF, 3NF).\n\n"

            "```python\n"
            "cursor.executescript('''\n"
            "    CREATE TABLE IF NOT EXISTS users (\n"
            "        id       INTEGER PRIMARY KEY AUTOINCREMENT,\n"
            "        username TEXT UNIQUE NOT NULL,\n"
            "        password TEXT NOT NULL\n"
            "    );\n"
            "    CREATE TABLE IF NOT EXISTS progress (\n"
            "        id         INTEGER PRIMARY KEY AUTOINCREMENT,\n"
            "        user_id    INTEGER NOT NULL,\n"
            "        chapter_id INTEGER NOT NULL,\n"
            "        completed  INTEGER DEFAULT 0,\n"
            "        FOREIGN KEY (user_id) REFERENCES users(id)\n"
            "    );\n"
            "''')\n"
            "conn.commit()\n"
            "```\n\n"

            "#### 🔌 MySQL with `mysql-connector-python`\n"
            "- Install: `pip install mysql-connector-python`\n"
            "- Requires a running MySQL server (local or cloud-hosted).\n"
            "- Syntax nearly identical to `sqlite3`; uses `%s` as placeholder.\n\n"

            "```python\n"
            "import mysql.connector\n\n"
            "conn = mysql.connector.connect(\n"
            "    host='localhost',\n"
            "    user='root',\n"
            "    password='your_password',\n"
            "    database='school'\n"
            ")\n"
            "cursor = conn.cursor()\n"
            "cursor.execute('SELECT * FROM students WHERE grade = %s', ('A',))\n"
            "for row in cursor.fetchall():\n"
            "    print(row)\n"
            "conn.close()\n"
            "```"
        )
    },
    {
        "id": 7,
        "title": "API Integration, Automation and Reporting",
        "icon": "🌐",
        "chapters": [16],
        "description": (
            "REST API, requests, JSON, GET/POST, email/report automation, "
            "dashboard/reporting."
        ),
        "notes": (
            "### 🌐 Module 7 — API Integration, Automation and Reporting\n"
            "The final module bridges Python with the outside world: consuming web APIs, "
            "automating repetitive tasks, sending emails, and generating reports.\n\n"

            "#### 🌍 What is a REST API?\n"
            "- REST (Representational State Transfer) is an architectural style for web services.\n"
            "- APIs expose data and functionality over HTTP using standard methods.\n"
            "- **HTTP Methods**: `GET` (fetch), `POST` (create), `PUT` (update), `DELETE` (remove).\n"
            "- **Status Codes**: `200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`, `500 Server Error`.\n"
            "- Data is exchanged in **JSON** format (JavaScript Object Notation).\n\n"

            "#### 📡 Using the `requests` Library\n"
            "- Install: `pip install requests`\n"
            "- Simplifies HTTP requests to a single function call.\n\n"

            "```python\n"
            "import requests\n\n"
            "response = requests.get('https://httpbin.org/get')\n\n"
            "if response.status_code == 200:\n"
            "    data = response.json()             # parse JSON into Python dict\n"
            "    print(f'Status: {data[\"url\"]}')\n"
            "else:\n"
            "    print(f'Request failed: {response.status_code}')\n"
            "```\n\n"

            "#### 📤 POST Requests & Sending Data\n"
            "- Send data to an API endpoint (e.g., create a user, submit a form).\n"
            "- Use `requests.post(url, json=payload)` for JSON payloads.\n"
            "- Authentication: Bearer tokens, API keys, or Basic Auth.\n\n"

            "```python\n"
            "import requests\n\n"
            "url = 'https://httpbin.org/post'\n"
            "payload = {'username': 'alice', 'score': 98, 'completed': True}\n"
            "headers = {'Authorization': 'Bearer YOUR_TOKEN_HERE'}\n\n"
            "resp = requests.post(url, json=payload, headers=headers)\n"
            "print('Status  :', resp.status_code)\n"
            "print('Response:', resp.json()['json'])\n"
            "```\n\n"

            "#### 🔄 Working with JSON\n"
            "- `json.dumps(obj)` — Python dict to JSON string.\n"
            "- `json.loads(s)` — JSON string to Python dict.\n"
            "- `json.dump(obj, f)` — Write JSON directly to file.\n"
            "- `json.load(f)` — Read JSON directly from file.\n\n"

            "```python\n"
            "import json\n\n"
            "data = {'students': [{'name': 'Alice', 'grade': 'A'},\n"
            "                     {'name': 'Bob',   'grade': 'B'}]}\n\n"
            "with open('students.json', 'w') as f:\n"
            "    json.dump(data, f, indent=4)\n\n"
            "with open('students.json', 'r') as f:\n"
            "    loaded = json.load(f)\n"
            "print(loaded['students'][0]['name'])   # Alice\n"
            "```\n\n"

            "#### 📧 Email Automation with `smtplib`\n"
            "- Python's built-in `smtplib` sends emails via SMTP protocol.\n"
            "- Use `email.mime` package to build multipart/HTML email messages.\n"
            "- Gmail: use an App Password (not your regular password).\n\n"

            "```python\n"
            "import smtplib\n"
            "from email.mime.text import MIMEText\n"
            "from email.mime.multipart import MIMEMultipart\n\n"
            "msg = MIMEMultipart('alternative')\n"
            "msg['Subject'] = 'Python Course Report'\n"
            "msg['From']    = 'sender@gmail.com'\n"
            "msg['To']      = 'student@example.com'\n\n"
            "html = '<h1>Report</h1><p>You scored <b>95%</b> this week!</p>'\n"
            "msg.attach(MIMEText(html, 'html'))\n\n"
            "with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:\n"
            "    server.login('sender@gmail.com', 'app_password')\n"
            "    server.sendmail(msg['From'], msg['To'], msg.as_string())\n"
            "print('Email sent!')\n"
            "```\n\n"

            "#### 📊 Dashboard & Reporting with Pandas\n"
            "- Use `matplotlib` / `plotly` for charts and graphs.\n"
            "- Use `pandas` DataFrames to aggregate and filter tabular data.\n"
            "- Export reports as PDF with `fpdf2`, or as Excel with `openpyxl`.\n\n"

            "```python\n"
            "import pandas as pd\n\n"
            "records = [\n"
            "    {'name': 'Alice', 'module': 1, 'score': 95},\n"
            "    {'name': 'Bob',   'module': 1, 'score': 78},\n"
            "    {'name': 'Alice', 'module': 2, 'score': 88},\n"
            "    {'name': 'Bob',   'module': 2, 'score': 82},\n"
            "]\n"
            "df = pd.DataFrame(records)\n"
            "report = df.groupby('name')['score'].mean().reset_index()\n"
            "report.columns = ['Student', 'Avg Score']\n"
            "print(report.to_string(index=False))\n"
            "# Output:\n"
            "#  Student  Avg Score\n"
            "#    Alice       91.5\n"
            "#      Bob       80.0\n"
            "```"
        )
    }
]


def get_module_by_id(mod_id: int) -> dict:
    """Return module dict by its ID, defaulting to module 1."""
    for m in MODULES:
        if m["id"] == mod_id:
            return m
    return MODULES[0]


CHAPTERS = [
    {
        "id": 1,
        "title": "Python Basics",
        "icon": "🐍",
        "description": "Introduction to Python 3.13, syntax, print statement, comments, and execution flow.",
        "video": "assets/videos/chapter_1.mp4",
        "notes": (
            "### 📌 Python Basics Overview\n"
            "Python is a high-level, interpreted, general-purpose programming language created by Guido van Rossum.\n\n"
            "#### Key Features:\n"
            "- **Simple & Readable**: Python syntax resembles plain English.\n"
            "- **Interpreted**: Code is executed line by line.\n"
            "- **Dynamically Typed**: Variable types are determined automatically at runtime.\n\n"
            "```python\n"
            "# This is a single line comment\n"
            "print('Hello, PyMaster AI!')\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c1_f1",
                "title": "What is Python?",
                "front": "What type of language is Python?",
                "back": "Python is an interpreted, high-level, dynamically-typed programming language.",
                "code": "print('Python 3.13')",
                "category": "Basics"
            },
            {
                "id": "c1_f2",
                "title": "Print Function",
                "front": "How do you output text in Python?",
                "back": "Use the built-in print() function.",
                "code": "print('Hello World', end='\\n')",
                "category": "Basics"
            }
        ],
        "examples": [
            {
                "title": "Hello World & Multi-line Print",
                "code": "print('Welcome to PyMaster AI!')\nprint('Line 1')\nprint('Line 2')"
            }
        ],
        "practice": {
            "title": "Print Your First Greeting",
            "desc": "Write a Python script that prints 'PyMaster AI Rules!' to the console.",
            "initial_code": "def solution():\n    # Write print statement below\n    pass\n\nsolution()",
            "expected_output": "PyMaster AI Rules!"
        },
        "mcq": [
            {
                "q": "Who created the Python programming language?",
                "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"],
                "answer": 0,
                "explanation": "Python was created by Guido van Rossum and first released in 1991."
            },
            {
                "q": "Which symbol is used for single-line comments in Python?",
                "options": ["//", "#", "/*", "--"],
                "answer": 1,
                "explanation": "The `#` symbol indicates the start of a single-line comment in Python."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Console Banner Generator",
            "desc": "Create a console banner that prints decorative border stars around a user input name.",
            "starter_code": "name = 'PyMaster Coder'\nborder = '*' * (len(name) + 6)\nprint(border)\nprint(f'*  {name}  *')\nprint(border)"
        }
    },
    {
        "id": 2,
        "title": "Variables",
        "icon": "📦",
        "description": "Variable creation, assignment rules, type inference, dynamic re-binding, and memory naming rules.",
        "video": "https://youtu.be/Tto8TS-fJQU?si=Sd0F1o43s1auPudv",
        "notes": (
            "### 📦 Python Variables\n"
            "Variables are reserved memory locations to store values. In Python, you do not need to explicitly declare type.\n\n"
            "```python\n"
            "x = 10          # Integer\n"
            "name = 'Alex'   # String\n"
            "pi = 3.14159    # Float\n"
            "is_active = True# Boolean\n"
            "```\n\n"
            "#### Variable Naming Rules:\n"
            "- Must begin with a letter or underscore (`_`).\n"
            "- Cannot begin with a number.\n"
            "- Case sensitive (`age`, `Age`, and `AGE` are distinct)."
        ),
        "flashcards": [
            {
                "id": "c2_f1",
                "title": "Variable Declaration",
                "front": "Do you need type keywords like 'int' or 'var' in Python?",
                "back": "No, variables are created when you assign a value using '='.",
                "code": "age = 25",
                "category": "Variables"
            }
        ],
        "examples": [
            {
                "title": "Multiple Variable Assignment",
                "code": "a, b, c = 1, 2, 3\nprint(f'a={a}, b={b}, c={c}')"
            }
        ],
        "practice": {
            "title": "Calculate Rectangle Area",
            "desc": "Define variables length=5 and width=4, then print area = length * width.",
            "initial_code": "length = 5\nwidth = 4\narea = length * width\nprint(f'Area: {area}')",
            "expected_output": "Area: 20"
        },
        "mcq": [
            {
                "q": "Which of the following is a valid Python variable name?",
                "options": ["2my_var", "my-var", "_my_var", "import"],
                "answer": 2,
                "explanation": "Variable names can start with letters or underscores. They cannot start with digits or use reserved keywords like 'import'."
            }
        ],
        "mini_project": {
            "title": "Mini Project: User Profile Card",
            "desc": "Format user details (name, age, country) into a structured profile output string.",
            "starter_code": "name = 'Sarah'\nage = 22\ncountry = 'Canada'\nprint(f'=== PROFILE CARD ===\\nName: {name}\\nAge: {age}\\nCountry: {country}')"
        }
    },
    {
        "id": 3,
        "title": "Data Types",
        "icon": "🔤",
        "description": "Integers, Floats, Strings, Booleans, Type casting, type() inspection, and string formatting.",
        "video": "https://youtu.be/xwKO_y2gHxQ?si=yitIvgUay_q6wgwH",
        "notes": (
            "### 🔤 Python Built-in Data Types\n"
            "- **Numeric**: `int`, `float`, `complex`\n"
            "- **Text**: `str`\n"
            "- **Boolean**: `bool` (`True` / `False`)\n"
            "- **Type Casting**: `int()`, `float()`, `str()`, `bool()`\n\n"
            "```python\n"
            "val = '100'\n"
            "num = int(val)\n"
            "print(type(num)) # <class 'int'>\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c3_f1",
                "title": "Type Casting",
                "front": "How to convert string '42' to integer 42?",
                "back": "Use the int() constructor function.",
                "code": "num = int('42')",
                "category": "Data Types"
            }
        ],
        "examples": [
            {
                "title": "Type Conversion & f-strings",
                "code": "price = 19.99\nquantity = 3\ntotal = price * quantity\nprint(f'Total Bill: ${total:.2f}')"
            }
        ],
        "practice": {
            "title": "Convert Float to Int",
            "desc": "Cast float 9.81 to integer and print result.",
            "initial_code": "gravity = 9.81\nprint(int(gravity))",
            "expected_output": "9"
        },
        "mcq": [
            {
                "q": "What is the return type of input() function in Python?",
                "options": ["int", "float", "str", "depends on input"],
                "answer": 2,
                "explanation": "The input() function always returns user input as a string (`str`)."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Temperature Converter",
            "desc": "Convert Celsius to Fahrenheit using formula: F = (C * 9/5) + 32.",
            "starter_code": "celsius = 30.0\nfahrenheit = (celsius * 9/5) + 32\nprint(f'{celsius}°C = {fahrenheit}°F')"
        }
    },
    {
        "id": 4,
        "title": "Operators",
        "icon": "➕",
        "description": "Arithmetic, Comparison, Logical, Assignment, Bitwise, and Membership operators.",
        "video": "https://youtu.be/7IWOYhfAcVg?si=Wqq7bGARANnPg0J-",
        "notes": (
            "### ➕ Python Operators\n"
            "- **Arithmetic**: `+`, `-`, `*`, `/`, `//` (floor div), `%` (modulus), `**` (exponentiation)\n"
            "- **Comparison**: `==`, `!=`, `>`, `<`, `>=`, `<=`, `is`\n"
            "- **Logical**: `and`, `or`, `not`\n"
            "- **Membership**: `in`, `not in`\n\n"
            "```python\n"
            "print(10 % 3)  # 1\n"
            "print(2 ** 3)  # 8\n"
            "print(7 // 2)  # 3\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c4_f1",
                "title": "Floor Division",
                "front": "What does the // operator do?",
                "back": "Floor division divides two numbers and rounds down to the nearest integer.",
                "code": "7 // 2  # returns 3",
                "category": "Operators"
            }
        ],
        "examples": [
            {
                "title": "Logical & Membership Operators",
                "code": "fruits = ['apple', 'banana', 'cherry']\nprint('apple' in fruits and len(fruits) == 3)"
            }
        ],
        "practice": {
            "title": "Modulus Even Checker",
            "desc": "Check if 14 is even by printing 14 % 2 == 0.",
            "initial_code": "num = 14\nprint(num % 2 == 0)",
            "expected_output": "True"
        },
        "mcq": [
            {
                "q": "What is the output of 3 ** 2 in Python?",
                "options": ["6", "9", "8", "5"],
                "answer": 1,
                "explanation": "`**` is the exponentiation operator. 3 ** 2 = 3 * 3 = 9."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Tip & Split Calculator",
            "desc": "Calculate total bill with 15% tip split among 4 friends.",
            "starter_code": "bill = 120.0\ntip_pct = 0.15\npeople = 4\ntotal = bill * (1 + tip_pct)\nper_person = total / people\nprint(f'Each person pays: ${per_person:.2f}')"
        }
    },
    {
        "id": 5,
        "title": "Conditions",
        "icon": "🔀",
        "description": "If, Elif, Else branching, nested conditionals, ternary operators, and match-case statements.",
        "video": "https://youtu.be/qxPMmW93eDs?si=ymX3YA51nW6Xauu4",
        "notes": (
            "### 🔀 Decision Making: Conditions\n"
            "Python uses indentation (4 spaces) to define code blocks inside conditional statements.\n\n"
            "```python\n"
            "score = 85\n"
            "if score >= 90:\n"
            "    grade = 'A'\n"
            "elif score >= 80:\n"
            "    grade = 'B'\n"
            "else:\n"
            "    grade = 'C'\n"
            "print(f'Grade: {grade}')\n"
            "```\n\n"
            "#### Ternary Operator:\n"
            "`status = 'Adult' if age >= 18 else 'Minor'`"
        ),
        "flashcards": [
            {
                "id": "c5_f1",
                "title": "Ternary Operator",
                "front": "How to write one-line if-else in Python?",
                "back": "value_if_true if condition else value_if_false",
                "code": "msg = 'Pass' if score >= 50 else 'Fail'",
                "category": "Conditions"
            }
        ],
        "examples": [
            {
                "title": "Match-Case Statement (Python 3.10+)",
                "code": "status = 200\nmatch status:\n    case 200:\n        print('OK')\n    case 404:\n        print('Not Found')\n    case _:\n        print('Unknown')"
            }
        ],
        "practice": {
            "title": "Positive Number Check",
            "desc": "Write an if-else statement checking if num = 5 is positive.",
            "initial_code": "num = 5\nif num > 0:\n    print('Positive')\nelse:\n    print('Non-positive')",
            "expected_output": "Positive"
        },
        "mcq": [
            {
                "q": "Which keyword is used for additional conditional branches in Python?",
                "options": ["else if", "elseif", "elif", "case"],
                "answer": 2,
                "explanation": "Python uses `elif` as shorthand for 'else if'."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Grade Evaluator",
            "desc": "Evaluate exam mark and print Distinction, Pass, or Needs Improvement.",
            "starter_code": "marks = 78\nif marks >= 85:\n    print('Distinction')\nelif marks >= 50:\n    print('Pass')\nelse:\n    print('Needs Improvement')"
        }
    },
    {
        "id": 6,
        "title": "Loops",
        "icon": "🔄",
        "description": "For loops, While loops, range() function, break, continue, pass statements, and loop else clauses.",
        "video": "assets/videos/chapter_6.mp4",
        "notes": (
            "### 🔄 Loops in Python\n"
            "Loops allow you to repeat a block of code multiple times.\n\n"
            "```python\n"
            "# For loop with range(start, stop, step)\n"
            "for i in range(1, 6):\n"
            "    print(f'Count: {i}')\n\n"
            "# While loop\n"
            "x = 3\n"
            "while x > 0:\n"
            "    print(x)\n"
            "    x -= 1\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c6_f1",
                "title": "Range Function",
                "front": "What does range(5) generate?",
                "back": "Generates a sequence of numbers from 0 up to 4 (5 numbers total).",
                "code": "list(range(5))  # [0, 1, 2, 3, 4]",
                "category": "Loops"
            }
        ],
        "examples": [
            {
                "title": "Break and Continue",
                "code": "for n in range(1, 10):\n    if n == 5:\n        break\n    print(n)"
            }
        ],
        "practice": {
            "title": "Sum of First 5 Numbers",
            "desc": "Calculate sum of numbers from 1 to 5 using a for loop.",
            "initial_code": "total = 0\nfor i in range(1, 6):\n    total += i\nprint(f'Total: {total}')",
            "expected_output": "Total: 15"
        },
        "mcq": [
            {
                "q": "Which statement exits a loop prematurely in Python?",
                "options": ["exit", "stop", "break", "continue"],
                "answer": 2,
                "explanation": "The `break` statement immediately terminates the loop."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Multiplication Table Generator",
            "desc": "Print 5x multiplication table from 1 to 5.",
            "starter_code": "n = 5\nfor i in range(1, 6):\n    print(f'{n} x {i} = {n*i}')"
        }
    },
    {
        "id": 7,
        "title": "Functions",
        "icon": "⚙️",
        "description": "Function definition, parameters, default arguments, return values, *args, **kwargs, and lambda functions.",
        "video": "assets/videos/chapter_7.mp4",
        "notes": (
            "### ⚙️ Python Functions\n"
            "Functions organize code into reusable blocks.\n\n"
            "```python\n"
            "def greet(name, title='Coder'):\n"
            "    return f'Welcome, {title} {name}!'\n\n"
            "print(greet('Alex'))\n"
            "```\n\n"
            "#### Lambda (Anonymous) Functions:\n"
            "`square = lambda x: x * x`"
        ),
        "flashcards": [
            {
                "id": "c7_f1",
                "title": "*args vs **kwargs",
                "front": "What are *args and **kwargs in functions?",
                "back": "*args accepts variable positional arguments as a tuple; **kwargs accepts keyword arguments as a dictionary.",
                "code": "def func(*args, **kwargs): pass",
                "category": "Functions"
            }
        ],
        "examples": [
            {
                "title": "Lambda with Map and Filter",
                "code": "nums = [1, 2, 3, 4, 5]\nevens = list(filter(lambda x: x % 2 == 0, nums))\nprint(evens)"
            }
        ],
        "practice": {
            "title": "Square Function",
            "desc": "Define function square(n) returning n**2 and test with 4.",
            "initial_code": "def square(n):\n    return n * n\nprint(square(4))",
            "expected_output": "16"
        },
        "mcq": [
            {
                "q": "Which keyword is used to create a function in Python?",
                "options": ["function", "def", "create", "func"],
                "answer": 1,
                "explanation": "The `def` keyword defines a function in Python."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Simple Calculator Function",
            "desc": "Build calculator function calc(a, b, op) supporting '+', '-', '*', '/'.",
            "starter_code": "def calc(a, b, op):\n    if op == '+': return a + b\n    elif op == '-': return a - b\n    elif op == '*': return a * b\n    elif op == '/': return a / b if b != 0 else 'Error'\nprint(calc(10, 5, '*'))"
        }
    },
    {
        "id": 8,
        "title": "Lists",
        "icon": "📋",
        "description": "Ordered mutable sequences, indexing, slicing, list methods (append, pop, sort), and list comprehensions.",
        "video": "assets/videos/chapter_8.mp4",
        "notes": (
            "### 📋 Python Lists\n"
            "Lists are ordered, mutable collections of items enclosed in square brackets `[]`.\n\n"
            "```python\n"
            "colors = ['red', 'green', 'blue']\n"
            "colors.append('purple')\n"
            "print(colors[0])    # red\n"
            "print(colors[1:3])  # ['green', 'blue']\n"
            "```\n\n"
            "#### List Comprehension:\n"
            "`squares = [x**2 for x in range(5)]`"
        ),
        "flashcards": [
            {
                "id": "c8_f1",
                "title": "List Comprehension",
                "front": "How do you write a list comprehension?",
                "back": "[expression for item in iterable if condition]",
                "code": "[x for x in range(10) if x % 2 == 0]",
                "category": "Lists"
            }
        ],
        "examples": [
            {
                "title": "List Slicing & Reversing",
                "code": "items = [10, 20, 30, 40, 50]\nprint(items[::-1]) # Reversed list"
            }
        ],
        "practice": {
            "title": "Append Item to List",
            "desc": "Create list nums = [1, 2], append 3, and print list.",
            "initial_code": "nums = [1, 2]\nnums.append(3)\nprint(nums)",
            "expected_output": "[1, 2, 3]"
        },
        "mcq": [
            {
                "q": "Which method adds an element to the end of a list?",
                "options": ["push()", "add()", "insert()", "append()"],
                "answer": 3,
                "explanation": "`append()` adds a single item to the end of a list."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Student Task Manager",
            "desc": "Manage a list of study tasks: add, remove completed, and display sorted list.",
            "starter_code": "tasks = ['Read Ch 1', 'Solve MCQ', 'Submit Homework']\ntasks.append('Practice IDE')\ntasks.remove('Read Ch 1')\ntasks.sort()\nprint('Pending Tasks:', tasks)"
        }
    },
    {
        "id": 9,
        "title": "Tuples",
        "icon": "🔒",
        "description": "Immutable ordered sequences, packing, unpacking, tuple methods, and performance comparison with lists.",
        "video": "assets/videos/chapter_9.mp4",
        "notes": (
            "### 🔒 Python Tuples\n"
            "Tuples are immutable ordered collections enclosed in parentheses `()`.\n\n"
            "```python\n"
            "point = (10, 20)\n"
            "# Unpacking tuple\n"
            "x, y = point\n"
            "print(f'X: {x}, Y: {y}')\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c9_f1",
                "title": "Tuple Immutability",
                "front": "Can you change elements of a tuple after creation?",
                "back": "No, tuples are immutable. Attempts to assign values cause a TypeError.",
                "code": "t = (1, 2)\n# t[0] = 5 -> Raises TypeError",
                "category": "Tuples"
            }
        ],
        "examples": [
            {
                "title": "Returning Multiple Values from Function",
                "code": "def min_max(numbers):\n    return min(numbers), max(numbers)\nlow, high = min_max([4, 1, 9, 2])\nprint(f'Low: {low}, High: {high}')"
            }
        ],
        "practice": {
            "title": "Unpack Tuple",
            "desc": "Unpack tuple coords = (100, 200) into x and y and print x + y.",
            "initial_code": "coords = (100, 200)\nx, y = coords\nprint(x + y)",
            "expected_output": "300"
        },
        "mcq": [
            {
                "q": "Which data structure is immutable in Python?",
                "options": ["List", "Dictionary", "Tuple", "Set"],
                "answer": 2,
                "explanation": "Tuples are immutable sequences in Python."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Coordinate Distance Calculator",
            "desc": "Store 2D points as tuples and compute Manhattan distance `|x1-x2| + |y1-y2|`.",
            "starter_code": "p1 = (2, 3)\np2 = (6, 8)\ndist = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])\nprint(f'Manhattan Distance: {dist}')"
        }
    },
    {
        "id": 10,
        "title": "Dictionary",
        "icon": "📖",
        "description": "Key-value mapping data structure, dict methods (keys, values, items, get), and dict comprehensions.",
        "video": "assets/videos/chapter_10.mp4",
        "notes": (
            "### 📖 Python Dictionaries\n"
            "Dictionaries store data in key-value pairs enclosed in curly braces `{}`.\n\n"
            "```python\n"
            "user = {\n"
            "    'name': 'Alex',\n"
            "    'role': 'Developer',\n"
            "    'level': 5\n"
            "}\n"
            "print(user.get('name')) # Alex\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c10_f1",
                "title": "dict.get() Method",
                "front": "Why prefer dict.get(key) over dict[key]?",
                "back": "get() returns None (or default fallback) instead of raising KeyError if key is missing.",
                "code": "val = user.get('age', 18)",
                "category": "Dictionary"
            }
        ],
        "examples": [
            {
                "title": "Iterating over Dictionary Keys & Values",
                "code": "scores = {'Alice': 95, 'Bob': 88, 'Charlie': 92}\nfor name, score in scores.items():\n    print(f'{name}: {score}')"
            }
        ],
        "practice": {
            "title": "Access Dictionary Value",
            "desc": "Retrieve 'version' from dict d = {'lang': 'Python', 'version': 3.13}.",
            "initial_code": "d = {'lang': 'Python', 'version': 3.13}\nprint(d['version'])",
            "expected_output": "3.13"
        },
        "mcq": [
            {
                "q": "Which method returns all key-value pairs as tuples from a dictionary?",
                "options": ["keys()", "values()", "items()", "pairs()"],
                "answer": 2,
                "explanation": "`dict.items()` returns a view object displaying dict's (key, value) tuple pairs."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Word Frequency Counter",
            "desc": "Count word frequency in a sample text sentence into a dictionary.",
            "starter_code": "text = 'python is great python is fast'\nfreq = {}\nfor word in text.split():\n    freq[word] = freq.get(word, 0) + 1\nprint('Frequencies:', freq)"
        }
    },
    {
        "id": 11,
        "title": "Sets",
        "icon": "🧩",
        "description": "Unordered unique element collections, mathematical set operations (union, intersection, difference).",
        "video": "assets/videos/chapter_11.mp4",
        "notes": (
            "### 🧩 Python Sets\n"
            "Sets are unordered collections of unique elements.\n\n"
            "```python\n"
            "a = {1, 2, 3, 4}\n"
            "b = {3, 4, 5, 6}\n"
            "print(a | b) # Union: {1, 2, 3, 4, 5, 6}\n"
            "print(a & b) # Intersection: {3, 4}\n"
            "print(a - b) # Difference: {1, 2}\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c11_f1",
                "title": "Remove Duplicates",
                "front": "How do you quickly remove duplicates from a list?",
                "back": "Convert list to set and back to list: list(set(my_list))",
                "code": "clean = list(set([1, 2, 2, 3]))",
                "category": "Sets"
            }
        ],
        "examples": [
            {
                "title": "Set Operations",
                "code": "skill_set1 = {'Python', 'SQL', 'Git'}\nskill_set2 = {'Python', 'Docker', 'AWS'}\ncommon = skill_set1.intersection(skill_set2)\nprint('Common Skills:', common)"
            }
        ],
        "practice": {
            "title": "Unique Elements Count",
            "desc": "Print count of unique numbers in [1, 2, 2, 3, 4, 4, 4].",
            "initial_code": "lst = [1, 2, 2, 3, 4, 4, 4]\nprint(len(set(lst)))",
            "expected_output": "4"
        },
        "mcq": [
            {
                "q": "Which data structure automatically ignores duplicate values?",
                "options": ["List", "Tuple", "Set", "Dictionary"],
                "answer": 2,
                "explanation": "Sets only store unique elements and discard duplicates automatically."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Skill Gap Analyzer",
            "desc": "Find missing required job skills by taking set difference of required vs current skills.",
            "starter_code": "required = {'Python', 'SQL', 'Git', 'Docker', 'Linux'}\ncurrent = {'Python', 'SQL', 'Git'}\nmissing = required - current\nprint('Skills to Learn:', missing)"
        }
    },
    {
        "id": 12,
        "title": "File Handling",
        "icon": "📁",
        "description": "Reading and writing files with open(), with statement, file modes ('r', 'w', 'a', 'b'), and pathlib.",
        "video": "assets/videos/chapter_12.mp4",
        "notes": (
            "### 📁 File I/O Handling\n"
            "Use the built-in `open()` function or context manager `with` block.\n\n"
            "```python\n"
            "# Writing to file\n"
            "with open('demo.txt', 'w') as f:\n"
            "    f.write('Hello from PyMaster AI!\\n')\n\n"
            "# Reading file\n"
            "with open('demo.txt', 'r') as f:\n"
            "    content = f.read()\n"
            "    print(content)\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c12_f1",
                "title": "With Statement",
                "front": "Why use 'with open()' context manager?",
                "back": "It ensures the file is automatically closed when execution block exits, preventing file leaks.",
                "code": "with open('file.txt', 'r') as f: data = f.read()",
                "category": "File Handling"
            }
        ],
        "examples": [
            {
                "title": "Line by Line Reading",
                "code": "lines = ['Line 1\\n', 'Line 2\\n']\nfor line in lines:\n    print(line.strip())"
            }
        ],
        "practice": {
            "title": "File Write Check",
            "desc": "Simulate writing string to buffer and checking length.",
            "initial_code": "text = 'Python File I/O'\nprint(f'Bytes written: {len(text)}')",
            "expected_output": "Bytes written: 15"
        },
        "mcq": [
            {
                "q": "Which mode is used to open a file for appending data in Python?",
                "options": ["'r'", "'w'", "'a'", "'x'"],
                "answer": 2,
                "explanation": "'a' opens file for appending new data without overwriting existing content."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Log File Formatter",
            "desc": "Format timestamped log entries and write them to simulated file log buffer.",
            "starter_code": "import time\nlog_entry = f'[{time.strftime(\"%H:%M:%S\")}] INFO: User logged in.'\nprint('Logged Event:', log_entry)"
        }
    },
    {
        "id": 13,
        "title": "Exception Handling",
        "icon": "⚠️",
        "description": "Try, Except, Else, Finally blocks, raising exceptions with raise, and custom Exception classes.",
        "video": "assets/videos/chapter_13.mp4",
        "notes": (
            "### ⚠️ Exception Handling\n"
            "Exceptions allow your program to handle runtime errors gracefully without crashing.\n\n"
            "```python\n"
            "try:\n"
            "    val = int('abc')\n"
            "except ValueError as e:\n"
            "    print(f'Caught ValueError: {e}')\n"
            "else:\n"
            "    print('No errors occurred')\n"
            "finally:\n"
            "    print('Execution finished')\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c13_f1",
                "title": "Finally Clause",
                "front": "When does the 'finally' block execute?",
                "back": "The finally block ALWAYS executes regardless of whether an exception occurred or was caught.",
                "code": "finally: print('Clean up')",
                "category": "Exception Handling"
            }
        ],
        "examples": [
            {
                "title": "Catching ZeroDivisionError",
                "code": "try:\n    res = 10 / 0\nexcept ZeroDivisionError:\n    print('Cannot divide by zero!')"
            }
        ],
        "practice": {
            "title": "Safe Division",
            "desc": "Write try-except block handling division by zero for 5 / 0.",
            "initial_code": "try:\n    res = 5 / 0\nexcept ZeroDivisionError:\n    print('Error')",
            "expected_output": "Error"
        },
        "mcq": [
            {
                "q": "Which keyword manually triggers an exception in Python?",
                "options": ["throw", "raise", "catch", "except"],
                "answer": 1,
                "explanation": "The `raise` keyword raises a specified exception."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Safe User Input Validator",
            "desc": "Build a function that continuously prompts until valid integer is supplied.",
            "starter_code": "def safe_int(val_str):\n    try:\n        return int(val_str)\n    except ValueError:\n        return 'Invalid Integer'\nprint(safe_int('123'))\nprint(safe_int('abc'))"
        }
    },
    {
        "id": 14,
        "title": "OOP",
        "icon": "🏗️",
        "description": "Classes, Objects, __init__ constructor, Encapsulation, Inheritance, Polymorphism, and Dunder methods.",
        "video": "assets/videos/chapter_14.mp4",
        "notes": (
            "### 🏗️ Object-Oriented Programming (OOP)\n"
            "OOP organizes software design around data, objects, and methods.\n\n"
            "```python\n"
            "class BankAccount:\n"
            "    def __init__(self, owner, balance=0):\n"
            "        self.owner = owner\n"
            "        self._balance = balance  # Protected attribute\n\n"
            "    def deposit(self, amount):\n"
            "        self._balance += amount\n"
            "        return self._balance\n\n"
            "acc = BankAccount('Alex', 100)\n"
            "print(f'New Balance: ${acc.deposit(50)}')\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c14_f1",
                "title": "__init__ Method",
                "front": "What is the __init__ method in a Python class?",
                "back": "It is the constructor method automatically called when a new instance object is created.",
                "code": "def __init__(self, name): self.name = name",
                "category": "OOP"
            }
        ],
        "examples": [
            {
                "title": "Inheritance Example",
                "code": "class Animal:\n    def speak(self): return 'Sound'\nclass Dog(Animal):\n    def speak(self): return 'Woof!'\nd = Dog()\nprint(d.speak())"
            }
        ],
        "practice": {
            "title": "Class Car Creation",
            "desc": "Define Car class with brand='Tesla' and method drive() returning 'Vroom'.",
            "initial_code": "class Car:\n    def __init__(self, brand):\n        self.brand = brand\n    def drive(self):\n        return f'{self.brand} is driving'\nc = Car('Tesla')\nprint(c.drive())",
            "expected_output": "Tesla is driving"
        },
        "mcq": [
            {
                "q": "What does the 'self' keyword represent inside a class method?",
                "options": ["The global module", "The current class instance", "The parent class", "A static helper"],
                "answer": 1,
                "explanation": "`self` represents the instance of the class object currently calling the method."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Hero RPG Character Engine",
            "desc": "Build Hero class with name, hp, and attack() method.",
            "starter_code": "class Hero:\n    def __init__(self, name, hp, atk):\n        self.name = name\n        self.hp = hp\n        self.atk = atk\n    def attack((self, target):\n        target.hp -= self.atk\n        return f'{self.name} attacked {target.name} for {self.atk} damage!'\nh1 = Hero('Knight', 100, 20)\nh2 = Hero('Goblin', 50, 5)\nprint(h1.attack(h2))"
        }
    },
    {
        "id": 15,
        "title": "Modules",
        "icon": "🧱",
        "description": "Standard Library imports, math, random, datetime, sys, os, creating custom modules, and __name__ == '__main__'.",
        "video": "assets/videos/chapter_15.mp4",
        "notes": (
            "### 🧱 Python Modules & Standard Library\n"
            "A module is a Python file containing code that can be imported using the `import` statement.\n\n"
            "```python\n"
            "import math\n"
            "import random\n"
            "from datetime import datetime\n\n"
            "print(f'Pi: {math.pi:.4f}')\n"
            "print(f'Random Roll: {random.randint(1, 6)}')\n"
            "print(f'Current Year: {datetime.now().year}')\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c15_f1",
                "title": "__name__ == '__main__'",
                "front": "What does if __name__ == '__main__': do?",
                "back": "It allows a Python file to be run directly as a standalone script while preventing execution when imported as a module.",
                "code": "if __name__ == '__main__': main()",
                "category": "Modules"
            }
        ],
        "examples": [
            {
                "title": "OS Module Environment Inspection",
                "code": "import os\nprint('Current Directory:', os.getcwd())"
            }
        ],
        "practice": {
            "title": "Math Sqrt Calculation",
            "desc": "Import math module and print square root of 64.",
            "initial_code": "import math\nprint(int(math.sqrt(64)))",
            "expected_output": "8"
        },
        "mcq": [
            {
                "q": "Which module in Python is used to work with dates and times?",
                "options": ["time", "datetime", "calendar", "clock"],
                "answer": 1,
                "explanation": "The standard `datetime` module provides classes for manipulating dates and times."
            }
        ],
        "mini_project": {
            "title": "Mini Project: Random Password Generator",
            "desc": "Generate secure 12-character random passwords using string and random modules.",
            "starter_code": "import random, string\nchars = string.ascii_letters + string.digits + '!@#'\npwd = ''.join(random.choice(chars) for _ in range(12))\nprint('Generated Secure Password:', pwd)"
        }
    },
    {
        "id": 16,
        "title": "Libraries & Projects",
        "icon": "🚀",
        "description": "Third-party PyPI ecosystem, requests, pandas, numpy, matplotlib, and complete capstone project guidance.",
        "video": "assets/videos/chapter_16.mp4",
        "notes": (
            "### 🚀 Libraries & Capstone Projects\n"
            "Python's power stems from its massive ecosystem of over 400,000 package libraries.\n\n"
            "```python\n"
            "import numpy as np\n"
            "import pandas as pd\n\n"
            "data = np.array([10, 20, 30, 40])\n"
            "series = pd.Series(data)\n"
            "print(series.mean()) # 25.0\n"
            "```"
        ),
        "flashcards": [
            {
                "id": "c16_f1",
                "title": "pip Installer",
                "front": "What is pip?",
                "back": "pip is the standard package manager for installing third-party Python packages from PyPI.",
                "code": "pip install pandas numpy requests",
                "category": "Libraries"
            }
        ],
        "examples": [
            {
                "title": "Requests API Call",
                "code": "import requests\nresp = requests.get('https://httpbin.org/get')\nprint('Status:', resp.status_code)"
            }
        ],
        "practice": {
            "title": "Numpy Array Mean",
            "desc": "Import numpy as np, create array [2, 4, 6, 8], and print mean.",
            "initial_code": "import numpy as np\narr = np.array([2, 4, 6, 8])\nprint(int(arr.mean()))",
            "expected_output": "5"
        },
        "mcq": [
            {
                "q": "Which Python library is widely used for data manipulation and analysis?",
                "options": ["NumPy", "Pandas", "Matplotlib", "Flask"],
                "answer": 1,
                "explanation": "Pandas provides high-performance data structures like DataFrames for data analysis."
            }
        ],
        "mini_project": {
            "title": "Capstone Project: Crypto Price Tracker Simulation",
            "desc": "Simulate fetching live cryptocurrency prices and converting currency values.",
            "starter_code": "data = {'BTC': 65000, 'ETH': 3500, 'SOL': 140}\nfor coin, price in data.items():\n    print(f'Coin: {coin:<5} | Price: ${price:,} USD')"
        }
    }
]

def get_chapter_by_id(chap_id: int) -> dict:
    for c in CHAPTERS:
        if c["id"] == chap_id:
            return c
    return CHAPTERS[0]
