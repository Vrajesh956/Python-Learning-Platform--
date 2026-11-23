"""
Comprehensive 50+ Question Python MCQ Bank for PyMaster AI Practice Tests & Exams.
Covering all topics: Basics, Data Types, Operators, Conditionals, Loops, Functions, Lists, Dictionaries, OOP, File I/O, Exception Handling, Advanced Python.
"""

PYTHON_TOPICS = [
    "All Topics (Comprehensive Exam)",
    "Python Basics & Syntax",
    "Variables & Data Types",
    "Operators & Expressions",
    "Control Flow & Loops",
    "Functions & Scope",
    "Data Structures (Lists, Tuples, Dicts, Sets)",
    "File I/O & Exception Handling",
    "Object-Oriented Programming (OOP)",
    "Advanced Python Concepts"
]

ALL_PYTHON_MCQS = [
    # --- Python Basics & Syntax ---
    {
        "id": 1,
        "topic": "Python Basics & Syntax",
        "q": "Who created the Python programming language?",
        "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"],
        "answer": 0,
        "explanation": "Python was created by Guido van Rossum and first released in 1991."
    },
    {
        "id": 2,
        "topic": "Python Basics & Syntax",
        "q": "Which symbol is used for single-line comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": 1,
        "explanation": "The '#' symbol indicates the start of a single-line comment in Python."
    },
    {
        "id": 3,
        "topic": "Python Basics & Syntax",
        "q": "What is the return data type of Python's built-in `input()` function?",
        "options": ["int", "float", "str", "depends on user input"],
        "answer": 2,
        "explanation": "The `input()` function always reads input from console and returns it as a string (`str`)."
    },
    {
        "id": 4,
        "topic": "Python Basics & Syntax",
        "q": "Which statement correctly prints 'Hello World' in Python 3?",
        "options": ["print 'Hello World'", "print('Hello World')", "Console.WriteLine('Hello World')", "echo 'Hello World'"],
        "answer": 1,
        "explanation": "In Python 3, `print()` is a function and requires enclosing parentheses."
    },
    {
        "id": 5,
        "topic": "Python Basics & Syntax",
        "q": "What is the official extension for standard Python source code files?",
        "options": [".py", ".python", ".pyt", ".pyw"],
        "answer": 0,
        "explanation": "Standard Python source files use the `.py` file extension."
    },

    # --- Variables & Data Types ---
    {
        "id": 6,
        "topic": "Variables & Data Types",
        "q": "Which of the following is an INVALID variable name in Python?",
        "options": ["_user_count", "user2_count", "2user_count", "user_count_2"],
        "answer": 2,
        "explanation": "Variable names in Python cannot start with a numeric digit (`2user_count`)."
    },
    {
        "id": 7,
        "topic": "Variables & Data Types",
        "q": "What is the output of `type(3.14159)` in Python?",
        "options": ["<class 'int'>", "<class 'float'>", "<class 'double'>", "<class 'decimal'>"],
        "answer": 1,
        "explanation": "Numbers containing decimal points are inferred as float objects in Python."
    },
    {
        "id": 8,
        "topic": "Variables & Data Types",
        "q": "Which constructor function converts a string `'100'` to integer `100`?",
        "options": ["str.toInt()", "int('100')", "Integer.parse('100')", "val('100')"],
        "answer": 1,
        "explanation": "The `int()` function casts valid string digits into integer numerical representation."
    },
    {
        "id": 9,
        "topic": "Variables & Data Types",
        "q": "What is the boolean truth value of `bool([])` (an empty list)?",
        "options": ["True", "False", "None", "Raises TypeError"],
        "answer": 1,
        "explanation": "Empty collections (lists, tuples, dicts, sets) and empty strings evaluate to `False` in boolean contexts."
    },
    {
        "id": 10,
        "topic": "Variables & Data Types",
        "q": "What will `bool('False')` evaluate to in Python?",
        "options": ["False", "True", "None", "Raises ValueError"],
        "answer": 1,
        "explanation": "Any non-empty string in Python evaluates to `True`, even if the text content is `'False'`."
    },

    # --- Operators & Expressions ---
    {
        "id": 11,
        "topic": "Operators & Expressions",
        "q": "What is the result of `10 % 3` in Python?",
        "options": ["3", "1", "3.33", "0"],
        "answer": 1,
        "explanation": "The `%` modulus operator returns the remainder of integer division. 10 divided by 3 leaves a remainder of 1."
    },
    {
        "id": 12,
        "topic": "Operators & Expressions",
        "q": "What is the result of `2 ** 4` in Python?",
        "options": ["8", "16", "64", "12"],
        "answer": 1,
        "explanation": "The `**` operator is exponentiation. 2 ** 4 = 2 * 2 * 2 * 2 = 16."
    },
    {
        "id": 13,
        "topic": "Operators & Expressions",
        "q": "What does the floor division operator `7 // 2` return?",
        "options": ["3.5", "3", "4", "3.0"],
        "answer": 1,
        "explanation": "Floor division `//` divides and rounds down to the nearest integer (7 // 2 = 3)."
    },
    {
        "id": 14,
        "topic": "Operators & Expressions",
        "q": "What is the difference between `==` and `is` in Python?",
        "options": [
            "`==` checks value equality, `is` checks memory identity",
            "`is` checks value equality, `==` checks memory identity",
            "They are identical synonyms",
            "`is` works only for integers"
        ],
        "answer": 0,
        "explanation": "`==` compares equality of values, whereas `is` checks if both variables refer to the exact same object memory address."
    },
    {
        "id": 15,
        "topic": "Operators & Expressions",
        "q": "What is the output of `'apple' in ['apple', 'banana', 'cherry']`?",
        "options": ["True", "False", "None", "Raises SyntaxError"],
        "answer": 0,
        "explanation": "The `in` membership operator returns `True` if the item exists within the list sequence."
    },

    # --- Control Flow & Loops ---
    {
        "id": 16,
        "topic": "Control Flow & Loops",
        "q": "Which keyword is used to skip the rest of the current loop iteration and move to the next?",
        "options": ["break", "skip", "continue", "pass"],
        "answer": 2,
        "explanation": "`continue` immediately skips the remaining instructions in the loop body for the current iteration."
    },
    {
        "id": 17,
        "topic": "Control Flow & Loops",
        "q": "What numbers will `range(1, 6)` generate in a for loop?",
        "options": ["1, 2, 3, 4, 5, 6", "1, 2, 3, 4, 5", "0, 1, 2, 3, 4, 5", "2, 3, 4, 5, 6"],
        "answer": 1,
        "explanation": "`range(start, stop)` is inclusive of start (1) and exclusive of stop (6), generating 1, 2, 3, 4, 5."
    },
    {
        "id": 18,
        "topic": "Control Flow & Loops",
        "q": "When does the optional `else` block attached to a `for` loop execute?",
        "options": [
            "When the loop terminates normally without encountering a `break`",
            "When a `break` occurs",
            "On every single iteration",
            "Only when the loop sequence is empty"
        ],
        "answer": 0,
        "explanation": "In Python, a `for...else` block executes only if the loop finishes all iterations naturally without encountering a `break`."
    },
    {
        "id": 19,
        "topic": "Control Flow & Loops",
        "q": "What statement serves as a syntactic placeholder when code is required but no action is needed?",
        "options": ["null", "void", "pass", "skip"],
        "answer": 2,
        "explanation": "`pass` is a null statement used as a placeholder in empty function definitions, loops, or classes."
    },
    {
        "id": 20,
        "topic": "Control Flow & Loops",
        "q": "How is a ternary conditional expressed in Python?",
        "options": [
            "x = (condition) ? val1 : val2",
            "x = val1 if condition else val2",
            "x = if condition then val1 else val2",
            "x = ternary(condition, val1, val2)"
        ],
        "answer": 1,
        "explanation": "Python uses the inline ternary syntax: `value_if_true if condition else value_if_false`."
    },

    # --- Functions & Scope ---
    {
        "id": 21,
        "topic": "Functions & Scope",
        "q": "Which keyword is used to define a custom function in Python?",
        "options": ["func", "function", "def", "define"],
        "answer": 2,
        "explanation": "Functions are declared using the `def` keyword followed by the function name and parameters."
    },
    {
        "id": 22,
        "topic": "Functions & Scope",
        "q": "What parameter syntax allows a function to accept an arbitrary number of positional arguments?",
        "options": ["*args", "**kwargs", "arg[]", "params..."],
        "answer": 0,
        "explanation": "`*args` captures extra positional arguments as a tuple inside the function body."
    },
    {
        "id": 23,
        "topic": "Functions & Scope",
        "q": "What parameter syntax allows a function to accept an arbitrary number of keyword arguments?",
        "options": ["*args", "**kwargs", "dict_args", "kw..."],
        "answer": 1,
        "explanation": "`**kwargs` captures extra keyword arguments as a dictionary."
    },
    {
        "id": 24,
        "topic": "Functions & Scope",
        "q": "What order does Python follow for variable resolution (LEGB rule)?",
        "options": [
            "Local, Enclosing, Global, Built-in",
            "Global, Local, Enclosing, Built-in",
            "Built-in, Global, Enclosing, Local",
            "Local, Global, Enclosing, Built-in"
        ],
        "answer": 0,
        "explanation": "LEGB stands for Local -> Enclosing -> Global -> Built-in variable scope resolution order."
    },
    {
        "id": 25,
        "topic": "Functions & Scope",
        "q": "How do you create an anonymous inline function in Python?",
        "options": ["lambda x: x * 2", "def (x): return x * 2", "anon x -> x * 2", "function(x) { return x * 2 }"],
        "answer": 0,
        "explanation": "Anonymous inline functions are defined using the `lambda` keyword."
    },

    # --- Data Structures (Lists, Tuples, Dicts, Sets) ---
    {
        "id": 26,
        "topic": "Data Structures (Lists, Tuples, Dicts, Sets)",
        "q": "Which Python data structure is IMMUTABLE (cannot be modified after creation)?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": 2,
        "explanation": "Tuples are immutable sequence objects. Once instantiated, their elements cannot be altered or reassigned."
    },
    {
        "id": 27,
        "topic": "Data Structures (Lists, Tuples, Dicts, Sets)",
        "q": "What method is used to append an element to the end of a list?",
        "options": ["list.add(item)", "list.append(item)", "list.push(item)", "list.insert_end(item)"],
        "answer": 1,
        "explanation": "The `append(item)` method adds a single element to the end of an existing list."
    },
    {
        "id": 28,
        "topic": "Data Structures (Lists, Tuples, Dicts, Sets)",
        "q": "What does `list(set([1, 2, 2, 3, 3, 3]))` return?",
        "options": ["[1, 2, 2, 3, 3, 3]", "[1, 2, 3]", "[3, 2, 1]", "Raises ValueError"],
        "answer": 1,
        "explanation": "Converting a list to a `set` automatically removes duplicate values."
    },
    {
        "id": 29,
        "topic": "Data Structures (Lists, Tuples, Dicts, Sets)",
        "q": "What is the output of `[x * 2 for x in range(3)]`?",
        "options": ["[0, 1, 2]", "[0, 2, 4]", "[2, 4, 6]", "[0, 2, 4, 6]"],
        "answer": 1,
        "explanation": "List comprehension iterates over range(3) -> 0, 1, 2 and multiplies each by 2 resulting in `[0, 2, 4]`."
    },
    {
        "id": 30,
        "topic": "Data Structures (Lists, Tuples, Dicts, Sets)",
        "q": "Why is `dict.get('key', default)` preferred over direct indexing `dict['key']`?",
        "options": [
            "It returns the default value without raising a KeyError if the key is missing",
            "It is 100x faster in memory execution",
            "It automatically converts string keys to integers",
            "It deletes the key after fetching"
        ],
        "answer": 0,
        "explanation": "`dict.get()` safely returns `None` or a custom fallback value if the key does not exist, avoiding `KeyError` crashes."
    },

    # --- File I/O & Exception Handling ---
    {
        "id": 31,
        "topic": "File I/O & Exception Handling",
        "q": "Which mode flag is used with `open()` to open a file for writing, overwriting existing content?",
        "options": ["'r'", "'w'", "'a'", "'x'"],
        "answer": 1,
        "explanation": "'w' opens file for writing, truncating/overwriting any existing content."
    },
    {
        "id": 32,
        "topic": "File I/O & Exception Handling",
        "q": "Why is using the `with open(...) as f:` context manager recommended for file operations?",
        "options": [
            "It automatically closes the file handle even if an exception occurs",
            "It encrypts the file on disk",
            "It loads the entire file into RAM instantly",
            "It prevents other programs from reading the file"
        ],
        "answer": 0,
        "explanation": "The `with` context manager guarantees automatic file closure upon block exit, preventing resource leaks."
    },
    {
        "id": 33,
        "topic": "File I/O & Exception Handling",
        "q": "Which block in a `try-except-else-finally` structure ALWAYS executes?",
        "options": ["try", "except", "else", "finally"],
        "answer": 3,
        "explanation": "The `finally` block executes unconditionally whether an exception was raised or not."
    },
    {
        "id": 34,
        "topic": "File I/O & Exception Handling",
        "q": "Which built-in exception is raised when dividing a number by zero?",
        "options": ["ArithmeticError", "ZeroDivisionError", "ValueError", "DivisionByZeroException"],
        "answer": 1,
        "explanation": "Python raises `ZeroDivisionError` when a division or modulus operation by zero is attempted."
    },
    {
        "id": 35,
        "topic": "File I/O & Exception Handling",
        "q": "Which keyword is used to manually trigger or throw an exception?",
        "options": ["throw", "raise", "trigger", "emit"],
        "answer": 1,
        "explanation": "The `raise` keyword is used to raise custom or built-in exceptions in Python."
    },

    # --- Object-Oriented Programming (OOP) ---
    {
        "id": 36,
        "topic": "Object-Oriented Programming (OOP)",
        "q": "Which magic method acts as the constructor initializer for a newly created class instance?",
        "options": ["__construct__", "__init__", "__new__", "__main__"],
        "answer": 1,
        "explanation": "`__init__()` initializes the instance attributes when a new class instance is created."
    },
    {
        "id": 37,
        "topic": "Object-Oriented Programming (OOP)",
        "q": "What does the `self` parameter represent inside instance methods?",
        "options": [
            "The current instance of the class being operated upon",
            "The parent base class",
            "A global reference variable",
            "The Python interpreter process"
        ],
        "answer": 0,
        "explanation": "`self` refers to the specific instance of the object calling the method."
    },
    {
        "id": 38,
        "topic": "Object-Oriented Programming (OOP)",
        "q": "How does class inheritance syntax look in Python?",
        "options": ["class Child extends Parent:", "class Child(Parent):", "class Child implements Parent:", "class Child : Parent"],
        "answer": 1,
        "explanation": "Inheritance is specified by passing the base class name inside parentheses after the child class name."
    },
    {
        "id": 39,
        "topic": "Object-Oriented Programming (OOP)",
        "q": "Which function is used to invoke a method from a parent superclass?",
        "options": ["parent()", "super()", "base()", "ancestor()"],
        "answer": 1,
        "explanation": "`super()` returns a proxy object delegating method calls to a parent or sibling class."
    },
    {
        "id": 40,
        "topic": "Object-Oriented Programming (OOP)",
        "q": "By convention, how are private/protected attributes indicated in Python classes?",
        "options": ["private keyword", "Leading single or double underscore (`_` or `__`)", "@private decorator", "# prefix"],
        "answer": 1,
        "explanation": "Python relies on naming conventions: a single underscore `_var` indicates protected, and double underscore `__var` triggers name mangling."
    },

    # --- Advanced Python Concepts ---
    {
        "id": 41,
        "topic": "Advanced Python Concepts",
        "q": "Which keyword turns a standard function into a Generator function?",
        "options": ["yield", "return", "generate", "async"],
        "answer": 0,
        "explanation": "Functions containing `yield` statements return a generator iterator that yields values lazily on demand."
    },
    {
        "id": 42,
        "topic": "Advanced Python Concepts",
        "q": "What is a Decorator in Python?",
        "options": [
            "A function that takes another function as argument and extends its behavior without modifying it",
            "A GUI widget styling theme",
            "A class inheritance pattern",
            "A syntax error highlighter"
        ],
        "answer": 0,
        "explanation": "Decorators wrap another function to extend or modify its behavior using `@decorator` syntax."
    },
    {
        "id": 43,
        "topic": "Advanced Python Concepts",
        "q": "What is the built-in `enumerate()` function useful for?",
        "options": [
            "Iterating over a sequence while tracking both index counter and item value",
            "Counting total prime numbers in a list",
            "Calculating list average",
            "Sorting numbers in reverse"
        ],
        "answer": 0,
        "explanation": "`enumerate(iterable)` yields tuples of `(index, item)` during iteration."
    },
    {
        "id": 44,
        "topic": "Advanced Python Concepts",
        "q": "What does `zip([1, 2], ['a', 'b'])` produce when converted to list?",
        "options": ["[(1, 'a'), (2, 'b')]", "[1, 2, 'a', 'b']", "[(1, 2), ('a', 'b')]", "{1: 'a', 2: 'b'}"],
        "answer": 0,
        "explanation": "`zip()` pairs up elements from corresponding position indices of multiple iterables."
    },
    {
        "id": 45,
        "topic": "Advanced Python Concepts",
        "q": "What does the `if __name__ == '__main__':` block accomplish?",
        "options": [
            "Executes enclosed code only when the script is run directly, not when imported as a module",
            "Defines the main class",
            "Initializes the Python garbage collector",
            "Forces synchronous execution"
        ],
        "answer": 0,
        "explanation": "`__name__` equals `'__main__'` when the script is executed directly from CLI."
    },
    {
        "id": 46,
        "topic": "Advanced Python Concepts",
        "q": "Which standard library module is used for Regular Expression pattern matching?",
        "options": ["regex", "re", "patterns", "string_match"],
        "answer": 1,
        "explanation": "The `re` module provides regular expression matching operations."
    },
    {
        "id": 47,
        "topic": "Advanced Python Concepts",
        "q": "What does `isinstance(42, int)` evaluate to?",
        "options": ["True", "False", "None", "Raises TypeError"],
        "answer": 0,
        "explanation": "`isinstance(object, classinfo)` checks whether an object is an instance of a specified class."
    },
    {
        "id": 48,
        "topic": "Advanced Python Concepts",
        "q": "What is the result of `min(['apple', 'banana', 'cherry'])`?",
        "options": ["'apple'", "'cherry'", "5", "17"],
        "answer": 0,
        "explanation": "When called on strings, `min()` returns the lexicographically (alphabetically) smallest string ('apple')."
    },
    {
        "id": 49,
        "topic": "Advanced Python Concepts",
        "q": "Which string method strips leading and trailing whitespace characters?",
        "options": ["trim()", "strip()", "clean()", "remove_whitespace()"],
        "answer": 1,
        "explanation": "`string.strip()` returns a copy of string with leading and trailing whitespace removed."
    },
    {
        "id": 50,
        "topic": "Advanced Python Concepts",
        "q": "What does `copy.deepcopy(x)` accomplish compared to `copy.copy(x)`?",
        "options": [
            "Recursively constructs clones of compound objects and all nested elements within them",
            "Converts the object to JSON",
            "Deletes original variable x",
            "Copies only top-level references"
        ],
        "answer": 0,
        "explanation": "`deepcopy()` creates a fully independent recursive clone of the object and all sub-objects nested inside it."
    }
]

def get_questions_by_topic_and_count(topic="All Topics (Comprehensive Exam)", count=30):
    """
    Returns a filtered list of questions based on topic and count limit.
    """
    if topic == "All Topics (Comprehensive Exam)":
        filtered = list(ALL_PYTHON_MCQS)
    else:
        filtered = [q for q in ALL_PYTHON_MCQS if q["topic"] == topic]
        if not filtered:
            filtered = list(ALL_PYTHON_MCQS)

    return filtered[:count]
