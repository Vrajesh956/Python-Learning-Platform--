"""
AI Coding Assistant logic powered by Groq API (Llama 3.3 70B) with offline fallback.
"""

import os
import re
import ast
import requests

class AITutorEngine:
    """Intelligent Python AI assistant supporting Groq API with offline fallback."""
    
    API_KEY = os.environ.get("GROQ_API_KEY", "")
    DEFAULT_MODEL = "llama-3.3-70b-versatile"

    @classmethod
    def set_api_key(cls, key: str):
        cls.API_KEY = key.strip()

    @classmethod
    def get_api_key(cls, db=None) -> str:
        if cls.API_KEY:
            return cls.API_KEY
        env_key = os.environ.get("GROQ_API_KEY", "")
        if env_key:
            return env_key
        if db and hasattr(db, "get_setting"):
            return db.get_setting("groq_api_key", "")
        return ""

    @classmethod
    def _generate_groq_response(cls, prompt: str, system_context: str = "", db=None) -> str:
        key = cls.get_api_key(db)
        if not key:
            return None

        # 1. Try groq SDK if installed
        try:
            from groq import Groq
            client = Groq(api_key=key)
            messages = []
            if system_context:
                messages.append({"role": "system", "content": system_context})
            messages.append({"role": "user", "content": prompt})

            completion = client.chat.completions.create(
                model=cls.DEFAULT_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=2048,
            )
            if completion and completion.choices:
                return completion.choices[0].message.content.strip()
        except Exception as e:
            print("Groq SDK call failed, trying REST API fallback:", e)

        # 2. REST API fallback (OpenAI-compatible Groq Endpoint)
        try:
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json"
            }
            messages = []
            if system_context:
                messages.append({"role": "system", "content": system_context})
            messages.append({"role": "user", "content": prompt})

            payload = {
                "model": cls.DEFAULT_MODEL,
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 2048
            }

            resp = requests.post(url, json=payload, headers=headers, timeout=15)
            if resp.status_code == 200:
                data = resp.json()
                return data["choices"][0]["message"]["content"].strip()
            else:
                print("Groq REST API Error:", resp.status_code, resp.text)
        except Exception as e:
            print("Groq REST call failed:", e)

        return None

    @classmethod
    def answer_query(cls, query: str, code_context: str = "", db=None) -> str:
        # 1. Try Groq AI
        sys_ctx = (
            "You are PyMaster AI, an ultra-fast, intelligent, and helpful Python coding tutor powered by Groq & Llama 3.3. "
            "Answer the user's question clearly with well-commented Python code blocks."
        )
        prompt = f"{query}\n\nCode Context:\n{code_context}" if code_context else query
        ai_resp = cls._generate_groq_response(prompt, sys_ctx, db)
        if ai_resp:
            return ai_resp

        # 2. Fallback to offline engine
        return cls._offline_answer_query(query, code_context)

    @classmethod
    def explain_code(cls, code: str, db=None) -> str:
        if not code.strip():
            return "Please provide some Python code in the message box to explain!"
            
        sys_ctx = (
            "You are PyMaster AI Code Explainer powered by Groq. "
            "Break down the given Python code line-by-line, explain key concepts, syntax, and performance best practices."
        )
        ai_resp = cls._generate_groq_response(code, sys_ctx, db)
        if ai_resp:
            return ai_resp

        return cls._offline_explain_code(code)

    @classmethod
    def debug_code(cls, code: str, db=None) -> str:
        if not code.strip():
            return "Please provide Python code to debug!"

        sys_ctx = (
            "You are PyMaster AI Code Debugger powered by Groq. "
            "Analyze the Python code for syntax errors, logical bugs, and edge cases. "
            "Highlight detected errors clearly and output the corrected Python code snippet."
        )
        ai_resp = cls._generate_groq_response(code, sys_ctx, db)
        if ai_resp:
            return ai_resp

        return cls._offline_debug_code(code)

    # --- Offline Fallback Engines ---
    @classmethod
    def _offline_answer_query(cls, query: str, code_context: str = "") -> str:
        query_lower = query.lower()
        
        if "debug" in query_lower or "fix" in query_lower or "error" in query_lower:
            return cls._offline_debug_code(code_context if code_context else query)
            
        if "explain" in query_lower or "what does this code do" in query_lower or "how does it work" in query_lower:
            return cls._offline_explain_code(code_context if code_context else query)

        if "list" in query_lower or "tuple" in query_lower or "dict" in query_lower or "set" in query_lower:
            return (
                "### 📦 Python Built-in Data Structures (Offline Knowledge)\n"
                "- **List `[]`**: Ordered, mutable sequence of items. Supports `.append()`, `.pop()`, `.sort()`.\n"
                "- **Tuple `()`**: Ordered, IMMUTABLE sequence. Cannot be modified after creation.\n"
                "- **Dictionary `{k: v}`**: Unordered key-value mapping. Supports `.get(key, default)`.\n"
                "- **Set `{}`**: Unordered collection of UNIQUE elements. Automatically deduplicates.\n\n"
                "```python\n"
                "# List & Dict Examples\n"
                "nums = [1, 2, 3]\n"
                "nums.append(4)\n"
                "user = {'name': 'Alex', 'xp': 250}\n"
                "print(user.get('xp', 0))  # 250\n"
                "```"
            )
            
        if "variable" in query_lower or "data type" in query_lower or "type" in query_lower:
            return (
                "### 📌 Python Variables & Data Types (Offline Knowledge)\n"
                "In Python, variables are created when you assign a value using `=`. Types are inferred dynamically.\n\n"
                "```python\n"
                "x = 10          # int\n"
                "pi = 3.14159    # float\n"
                "name = 'Alex'   # str\n"
                "is_active = True# bool\n"
                "```\n"
                "**Key Rules:**\n"
                "- Variable names must start with a letter or underscore (`_`).\n"
                "- Cannot start with a digit (`1user` is invalid).\n"
                "- Case-sensitive (`age`, `Age`, and `AGE` are distinct)."
            )
            
        if "loop" in query_lower or "for" in query_lower or "while" in query_lower or "range" in query_lower:
            return (
                "### 🔄 Loops & Iteration in Python (Offline Knowledge)\n"
                "Python provides `for` and `while` loops for iteration:\n\n"
                "```python\n"
                "# For Loop with range()\n"
                "for i in range(5):\n"
                "    print(f'Count: {i}')\n\n"
                "# While Loop\n"
                "count = 0\n"
                "while count < 3:\n"
                "    print(count)\n"
                "    count += 1\n"
                "```\n"
                "💡 **Control Statements**: Use `break` to exit early, `continue` to skip iteration."
            )
            
        if "function" in query_lower or "def" in query_lower or "lambda" in query_lower:
            return (
                "### ⚙️ Python Functions & Arguments (Offline Knowledge)\n"
                "Functions are declared using `def`. They accept parameters and return values.\n\n"
                "```python\n"
                "def calculate_total(price, tax=0.05):\n"
                "    return price * (1 + tax)\n\n"
                "# Lambda inline function\n"
                "square = lambda x: x ** 2\n"
                "print(square(4))  # 16\n"
                "```\n"
                "💡 Use `*args` for extra positional arguments and `**kwargs` for extra keyword arguments."
            )
            
        if "class" in query_lower or "oop" in query_lower or "object" in query_lower or "inherit" in query_lower:
            return (
                "### 🏗️ Object-Oriented Programming (OOP) in Python\n"
                "Python supports OOP principles: Encapsulation, Inheritance, and Polymorphism.\n\n"
                "```python\n"
                "class Student:\n"
                "    def __init__(self, name, xp=0):\n"
                "        self.name = name\n"
                "        self.xp = xp\n\n"
                "    def add_xp(self, pts):\n"
                "        self.xp += pts\n"
                "        print(f'{self.name} earned +{pts} XP!')\n\n"
                "st = Student('Alex')\n"
                "st.add_xp(50)\n"
                "```"
            )

        if "file" in query_lower or "exception" in query_lower or "try" in query_lower or "error" in query_lower:
            return (
                "### 📁 File I/O & Exception Handling (Offline Knowledge)\n"
                "Use `with open()` for safe file handling and `try-except-finally` for error safety.\n\n"
                "```python\n"
                "# File Writing & Reading\n"
                "with open('log.txt', 'w') as f:\n"
                "    f.write('Python PyMaster AI Offline Mode')\n\n"
                "# Exception Handling\n"
                "try:\n"
                "    result = 10 / 0\n"
                "except ZeroDivisionError as e:\n"
                "    print(f'Error caught: {e}')\n"
                "finally:\n"
                "    print('Cleanup complete.')\n"
                "```"
            )
            
        return (
            f"### 🐍 PyMaster AI Offline Knowledge Assistant\n"
            f"Query: **\"{query}\"**\n\n"
            "**Offline Python Quick Reference:**\n"
            "- **Syntax**: 4-space indentation for code blocks.\n"
            "- **Data Types**: `int`, `float`, `str`, `bool`, `list`, `dict`, `tuple`, `set`.\n"
            "- **Functions**: `def function_name(params): return value`.\n"
            "- **Looping**: `for item in sequence:` or `while condition:`.\n\n"
            "💡 *Tip: Optionally set a free Groq API key in AI Assistant for Llama 3.3 online responses!*"
        )


    @classmethod
    def _offline_explain_code(cls, code: str) -> str:
        if not code.strip():
            return "Please provide some Python code in the message box to explain!"
            
        lines = code.strip().split('\n')
        explanation = ["### 📖 Code Breakdown (Offline Engine)\n"]
        
        try:
            ast.parse(code)
            explanation.append(f"✅ **Syntax Check**: Code is syntactically valid with {len(lines)} lines.\n")
        except SyntaxError as e:
            explanation.append(f"⚠️ **Syntax Warning**: Syntax error detected on line {e.lineno}: `{e.msg}`\n")

        explanation.append("**Line-by-Line Explanation:**")
        for idx, line in enumerate(lines, 1):
            line_str = line.strip()
            if not line_str:
                continue
            if line_str.startswith("#"):
                explanation.append(f"- **Line {idx}**: Comment line: `{line_str}`")
            elif line_str.startswith("import ") or line_str.startswith("from "):
                explanation.append(f"- **Line {idx}**: Imports module dependencies.")
            elif line_str.startswith("def "):
                explanation.append(f"- **Line {idx}**: Defines function header.")
            elif line_str.startswith("class "):
                explanation.append(f"- **Line {idx}**: Defines class structure.")
            elif "print(" in line_str:
                explanation.append(f"- **Line {idx}**: Outputs text to console.")
            else:
                explanation.append(f"- **Line {idx}**: Executes `{line_str}`.")

        return "\n".join(explanation)

    @classmethod
    def _offline_debug_code(cls, code: str) -> str:
        if not code.strip():
            return "Please provide Python code to debug!"

        issues = []
        suggestions = []

        try:
            ast.parse(code)
        except SyntaxError as e:
            issues.append(f"❌ **SyntaxError on Line {e.lineno}**: {e.msg}")
            if "expected ':'" in str(e.msg):
                suggestions.append("Add a colon `:` at the end of block statement.")
            else:
                suggestions.append("Review syntax rules for line " + str(e.lineno))

        if not issues:
            return "### ✅ PyMaster Debugger: No syntax errors detected!"

        return "### 🛠️ PyMaster Debugger Findings:\n" + "\n".join(issues) + "\n\n" + "\n".join(suggestions)
