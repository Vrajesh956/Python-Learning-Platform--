/* ==========================================================================
   PyMaster AI - Single Page Application Core Engine (app.js)
   ========================================================================== */

// --- Safe helpers ---
// localStorage can be blocked (privacy mode), full, or hold corrupted JSON.
// Wrapping it means the app still starts instead of crashing on load.
const store = {
  get(key) { try { return localStorage.getItem(key); } catch (e) { return null; } },
  set(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* ignore */ } },
  getJSON(key, fallback) {
    try { const raw = localStorage.getItem(key); return raw ? JSON.parse(raw) : fallback; }
    catch (e) { return fallback; }
  },
  clear() { try { localStorage.clear(); } catch (e) { /* ignore */ } }
};

// Escape text before putting it into innerHTML (stops <tags> being treated as HTML).
function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

// --- Application State ---
const state = {
  theme: ['dark', 'light'].includes(store.get('pymaster_theme')) ? store.get('pymaster_theme') : 'dark',
  xp: parseInt(store.get('pymaster_xp')) || 1250,
  coins: parseInt(store.get('pymaster_coins')) || 340,
  streak: parseInt(store.get('pymaster_streak')) || 7,
  completedChapters: (() => {
    const saved = store.getJSON('pymaster_chapters', null);
    return Array.isArray(saved) ? saved : [1, 2, 3, 4, 5];
  })(),
  testsTaken: parseInt(store.get('pymaster_tests')) || 12,
  activeView: 'dashboard'
};

// --- Motivational Quotes Database ---
const MOTIVATIONAL_QUOTES = [
  { text: "Talk is cheap. Show me the code.", author: "Linus Torvalds" },
  { text: "Python is an experiment in how much freedom programmers need.", author: "Guido van Rossum" },
  { text: "Programs must be written for people to read, and only incidentally for machines to execute.", author: "Harold Abelson" },
  { text: "Simplicity is prerequisite for reliability.", author: "Edsger W. Dijkstra" },
  { text: "First, solve the problem. Then, write the code.", author: "John Johnson" },
  { text: "Make it work, make it right, make it fast.", author: "Kent Beck" },
  { text: "Knowledge is power, but practice is mastery.", author: "PyMaster AI" },
  { text: "Any fool can write code that a computer can understand. Good programmers write code that humans can understand.", author: "Martin Fowler" },
  { text: "Experience is the name everyone gives to their mistakes.", author: "Oscar Wilde" },
  { text: "The best error message is the one that never shows up.", author: "Thomas Fuchs" },
  { text: "The only way to learn a new programming language is by writing programs in it.", author: "Dennis Ritchie" },
  { text: "Consistency is key. 15 minutes of coding every day leads to mastery.", author: "PyMaster AI" }
];

// --- 50 Question Python Question Bank ---
const QUIZ_BANK = [
  { id: 1, topic: "Basics & Syntax", q: "What is the output of print(type([]))?", options: ["<class 'tuple'>", "<class 'list'>", "<class 'set'>", "<class 'dict'>"], answer: 1, explanation: "Square brackets [] instantiate a list object in Python." },
  { id: 2, topic: "Basics & Syntax", q: "Which keyword is used to declare a function in Python?", options: ["function", "def", "fn", "define"], answer: 1, explanation: "The 'def' keyword is used to start a function definition." },
  { id: 3, topic: "Basics & Syntax", q: "Which of the following is an immutable data type?", options: ["List", "Dictionary", "Tuple", "Set"], answer: 2, explanation: "Tuples cannot be modified after creation." },
  { id: 4, topic: "Basics & Syntax", q: "What is the correct file extension for Python files?", options: ["..pyt", ".pt", ".py", ".pyw"], answer: 2, explanation: "Standard Python source files use the '.py' extension." },
  { id: 5, topic: "Basics & Syntax", q: "What does the bool(0) evaluate to in Python?", options: ["True", "False", "None", "Error"], answer: 1, explanation: "Integer 0 evaluates to False in boolean contexts." },
  
  { id: 6, topic: "Control Flow", q: "What is the output of range(5)?", options: ["0 to 5 inclusive", "0 to 4 inclusive", "1 to 5 inclusive", "1 to 4 inclusive"], answer: 1, explanation: "range(n) generates numbers from 0 up to n - 1." },
  { id: 7, topic: "Control Flow", q: "Which clause runs in a try block when no exceptions occur?", options: ["catch", "finally", "else", "except"], answer: 2, explanation: "The 'else' block executes if no exceptions were raised." },
  { id: 8, topic: "Control Flow", q: "Which statement terminates a loop immediately?", options: ["pass", "continue", "exit", "break"], answer: 3, explanation: "The 'break' statement exits the innermost loop." },
  { id: 9, topic: "Control Flow", q: "What does 'continue' do inside a loop?", options: ["Exits the loop", "Skips to the next iteration", "Restarts the loop", "Raises an error"], answer: 1, explanation: "'continue' skips the rest of the current iteration." },
  { id: 10, topic: "Control Flow", q: "What is the output of 3 == 3.0?", options: ["True", "False", "TypeError", "SyntaxError"], answer: 0, explanation: "Python performs value equality across int and float." },

  { id: 11, topic: "Functions", q: "How do you pass variable keyword arguments to a function?", options: ["*args", "**kwargs", "&args", "params[]"], answer: 1, explanation: "**kwargs collects extra keyword arguments into a dict." },
  { id: 12, topic: "Functions", q: "What does a function return if no return statement is specified?", options: ["0", "False", "None", "Empty string"], answer: 2, explanation: "Functions without an explicit return statement return None." },
  { id: 13, topic: "Functions", q: "What is a lambda function in Python?", options: ["A function with multiple statements", "An anonymous single-expression function", "A built-in math function", "A class method"], answer: 1, explanation: "Lambda functions are small inline anonymous functions." },
  { id: 14, topic: "Functions", q: "How do you call a function named calculate?", options: ["call calculate()", "calculate()", "function calculate()", "run calculate"], answer: 1, explanation: "Call functions using their identifier followed by parentheses." },
  { id: 15, topic: "Functions", q: "What is the scope of a variable defined inside a function?", options: ["Global scope", "Local scope", "Module scope", "Built-in scope"], answer: 1, explanation: "Variables declared inside functions are local to that function." },

  { id: 16, topic: "Data Structures", q: "Which method adds an element to the end of a list?", options: ["push()", "insert()", "append()", "add()"], answer: 2, explanation: "append() adds a single item to the end of a list." },
  { id: 17, topic: "Data Structures", q: "How do you access the value of key 'name' in dict d?", options: ["d['name']", "d.get('name')", "Both d['name'] and d.get('name')", "d->name"], answer: 2, explanation: "Both bracket notation and .get() retrieve dictionary values." },
  { id: 18, topic: "Data Structures", q: "What is the output of len(set([1, 2, 2, 3]))?", options: ["4", "3", "2", "Error"], answer: 1, explanation: "Sets remove duplicate values, leaving {1, 2, 3}." },
  { id: 19, topic: "Data Structures", q: "Which data structure operates on a First-In First-Out (FIFO) principle?", options: ["Stack", "Queue", "Set", "Tuple"], answer: 1, explanation: "Queues are FIFO data structures." },
  { id: 20, topic: "Data Structures", q: "What is list slicing syntax for reversing a list lst?", options: ["lst[::-1]", "lst[reverse]", "lst[-1:0]", "lst.reverse_slice()"], answer: 0, explanation: "lst[::-1] returns a reversed shallow copy of the list." },

  { id: 21, topic: "Object-Oriented Programming", q: "What is the constructor method name in Python classes?", options: ["construct()", "__init__()", "new()", "create()"], answer: 1, explanation: "__init__() initializes new class instances." },
  { id: 22, topic: "Object-Oriented Programming", q: "What does 'self' represent in a class method?", options: ["The parent class", "The current class instance", "The global module", "The Python interpreter"], answer: 1, explanation: "'self' refers to the specific instance calling the method." },
  { id: 23, topic: "Object-Oriented Programming", q: "Which keyword is used for inheritance in Python?", options: ["extends", "inherits", "class Child(Parent):", "super"], answer: 2, explanation: "Inheritance is specified by putting parent classes in parentheses." },
  { id: 24, topic: "Object-Oriented Programming", q: "What is polymorphism?", options: ["Multiple methods with same name acting differently", "Hiding internal data", "Reusing code via inheritance", "Creating static instances"], answer: 0, explanation: "Polymorphism allows different objects to respond to the same method." },
  { id: 25, topic: "Object-Oriented Programming", q: "Which decorator defines a class method?", options: ["@staticmethod", "@classmethod", "@property", "@method"], answer: 1, explanation: "@classmethod receives the class 'cls' as its first argument." },

  { id: 26, topic: "Exception Handling", q: "Which block always executes regardless of whether an exception occurred?", options: ["try", "except", "else", "finally"], answer: 3, explanation: "The 'finally' block executes clean-up code unconditionally." },
  { id: 27, topic: "Exception Handling", q: "How do you manually raise an exception in Python?", options: ["throw Exception()", "raise Exception()", "trigger Exception()", "error Exception()"], answer: 1, explanation: "The 'raise' keyword triggers an exception." },
  { id: 28, topic: "Exception Handling", q: "What exception is raised when dividing by zero?", options: ["ValueError", "ArithmeticError", "ZeroDivisionError", "NullPointerError"], answer: 2, explanation: "ZeroDivisionError occurs when the denominator is 0." },
  { id: 29, topic: "Exception Handling", q: "What is the base class for all built-in exceptions?", options: ["BaseException", "Exception", "RootError", "SystemError"], answer: 0, explanation: "BaseException is the root class of all exceptions." },
  { id: 30, topic: "Exception Handling", q: "What happens if an exception is not caught?", options: ["Program continues silently", "Program terminates with a Traceback", "Interpreter restarts", "Variable is set to None"], answer: 1, explanation: "Unhandled exceptions stop execution and print a stack trace." },

  { id: 31, topic: "File I/O", q: "Which mode opens a file for writing and truncates existing content?", options: ["'r'", "'a'", "'w'", "'x'"], answer: 2, explanation: "'w' mode opens for writing and overwrites existing file content." },
  { id: 32, topic: "File I/O", q: "What is the advantage of using 'with open(...) as f:'?", options: ["Faster execution", "Automatically closes the file after block", "Prevents syntax errors", "Encrypts file data"], answer: 1, explanation: "The context manager automatically handles file closure." },
  { id: 33, topic: "File I/O", q: "Which method reads all lines of a file into a list of strings?", options: ["f.read()", "f.readline()", "f.readlines()", "f.list()"], answer: 2, explanation: "readlines() returns a list containing each line as a string." },
  { id: 34, topic: "File I/O", q: "Which mode appends data to an existing file without overwriting?", options: ["'r'", "'a'", "'w'", "'r+'"], answer: 1, explanation: "'a' mode appends content to the end of the file." },
  { id: 35, topic: "File I/O", q: "What method writes a string to a file object?", options: ["f.print()", "f.write()", "f.append()", "f.save()"], answer: 1, explanation: "f.write(string) writes text to the file." },

  { id: 36, topic: "Modules & Packages", q: "How do you import only the 'math' module's sqrt function?", options: ["import math.sqrt", "from math import sqrt", "include sqrt from math", "using math::sqrt"], answer: 1, explanation: "'from module import symbol' imports specific items." },
  { id: 37, topic: "Modules & Packages", q: "Which special file marks a directory as a Python package?", options: ["__package__.py", "__init__.py", "main.py", "index.py"], answer: 1, explanation: "__init__.py initializes a Python package directory." },
  { id: 38, topic: "Modules & Packages", q: "What built-in function lists all attributes of a module?", options: ["help()", "dir()", "list()", "info()"], answer: 1, explanation: "dir(module) returns a list of attributes and functions." },
  { id: 39, topic: "Modules & Packages", q: "What is __name__ equal to when a file is run directly?", options: ["'__main__'", "filename", "'root'", "'__init__'"], answer: 0, explanation: "When executed directly, __name__ is set to '__main__'." },
  { id: 40, topic: "Modules & Packages", q: "Which standard library module handles JSON serialization?", options: ["marshal", "pickle", "json", "xml"], answer: 2, explanation: "The built-in 'json' module handles JSON encoding and decoding." },

  { id: 41, topic: "Advanced Python", q: "What is a decorator in Python?", options: ["A GUI widget", "A function that modifies another function", "A class destructor", "A string formatter"], answer: 1, explanation: "Decorators wrap functions to extend or alter their behavior." },
  { id: 42, topic: "Advanced Python", q: "Which keyword converts a regular function into a generator?", options: ["return", "yield", "generate", "async"], answer: 1, explanation: "The 'yield' statement produces generator objects." },
  { id: 43, topic: "Advanced Python", q: "What is list comprehension syntax for filtering even numbers?", options: ["[x for x in nums if x % 2 == 0]", "[if x % 2 == 0 for x in nums]", "filter(even, nums)", "[x % 2 == 0 in nums]"], answer: 0, explanation: "[expr for var in iterable if condition] is valid comprehension syntax." },
  { id: 44, topic: "Advanced Python", q: "What does the 'is' operator test?", options: ["Value equality", "Identity / Memory address equality", "Type matching", "String containment"], answer: 1, explanation: "'is' checks if two variables refer to the exact same object in memory." },
  { id: 45, topic: "Advanced Python", q: "What module provides asynchronous event loop utilities?", options: ["threading", "multiprocessing", "asyncio", "concurrent"], answer: 2, explanation: "asyncio is Python's standard library for async programming." },

  { id: 46, topic: "Advanced Python", q: "What is GIL in Python?", options: ["Global Interpreter Lock", "General Interface Library", "Group Inheritance Layer", "Global Index List"], answer: 0, explanation: "GIL prevents multiple native threads from executing Python bytecodes at once." },
  { id: 47, topic: "Advanced Python", q: "How do you create a generator expression?", options: ["{x for x in range(5)}", "(x for x in range(5))", "[x for x in range(5)]", "<x for x in range(5)>"], answer: 1, explanation: "Parentheses () around a comprehension create a generator expression." },
  { id: 48, topic: "Advanced Python", q: "What does functools.lru_cache do?", options: ["Caches function returns based on arguments", "Locks thread access", "Clears unused variables", "Monitors CPU usage"], answer: 0, explanation: "lru_cache provides memoization for function calls." },
  { id: 49, topic: "Advanced Python", q: "Which dunder method defines object string representation for developers?", options: ["__str__", "__repr__", "__format__", "__print__"], answer: 1, explanation: "__repr__ returns an unambiguous string representation." },
  { id: 50, topic: "Advanced Python", q: "What does contextlib.contextmanager allow you to do?", options: ["Create custom 'with' statement managers using generators", "Manage memory allocation", "Control process signals", "Schedule cron tasks"], answer: 0, explanation: "@contextmanager turns a generator function into a context manager." }
];

// --- 16 Modules Curriculum Database ---
const CURRICULUM_CHAPTERS = [
  { id: 1, title: "1. Introduction & Environment Setup", desc: "Understand Python architecture, install interpreters, and execute first scripts." },
  { id: 2, title: "2. Variables & Primitive Data Types", desc: "Integers, Floats, Strings, Booleans, and type conversion." },
  { id: 3, title: "3. Strings & String Manipulation", desc: "Slicing, formatting, f-strings, and string methods." },
  { id: 4, title: "4. Control Flow & Conditionals", desc: "If-elif-else branching and logical operators." },
  { id: 5, title: "5. Loops & Iteration", desc: "For loops, while loops, range(), break, and continue." },
  { id: 6, title: "6. Data Structures - Lists, Tuples & Sets", desc: "Indexing, list comprehensions, tuples, and set theory." },
  { id: 7, title: "7. Dictionaries & Key-Value Mapping", desc: "Dict methods, nested dictionaries, and hash maps." },
  { id: 8, title: "8. Functions & Scope", desc: "Def, return values, *args, **kwargs, and LEGB scope rules." },
  { id: 9, title: "9. Modules & Package Management", desc: "Importing modules, pip package manager, and virtual environments." },
  { id: 10, title: "10. File Handling & I/O Operations", desc: "Reading and writing files with context managers." },
  { id: 11, title: "11. Exception Handling & Debugging", desc: "Try, except, else, finally, and custom exceptions." },
  { id: 12, title: "12. Object-Oriented Programming (OOP)", desc: "Classes, instances, attributes, methods, and self." },
  { id: 13, title: "13. Advanced OOP & Inheritance", desc: "Inheritance, encapsulation, polymorphism, and dunder methods." },
  { id: 14, title: "14. Functional Programming & Decorators", desc: "Lambda, map, filter, reduce, and decorator functions." },
  { id: 15, title: "15. Generators & Iterators", desc: "Yield keyword, custom iterators, and memory efficiency." },
  { id: 16, title: "16. AsyncIO & Advanced Patterns", desc: "Async/await, concurrency, and production architecture." }
];

// --- Flashcards Deck ---
const FLASHCARDS = [
  { cat: "DATA TYPES", q: "List vs Tuple difference?", a: "Lists are mutable [ ], Tuples are immutable ( )." },
  { cat: "FUNCTIONS", q: "What does *args do?", a: "Collects positional arguments into a tuple." },
  { cat: "FUNCTIONS", q: "What does **kwargs do?", a: "Collects keyword arguments into a dictionary." },
  { cat: "CONTROL FLOW", q: "Purpose of 'finally' block?", a: "Executes cleanup code unconditionally after try/except." },
  { cat: "OOP", q: "What is __init__?", a: "The constructor method that initializes class instances." },
  { cat: "OOP", q: "What does 'self' represent?", a: "The current instance of the class." },
  { cat: "ADVANCED", q: "What is a decorator?", a: "A function that takes another function and extends its behavior." },
  { cat: "ADVANCED", q: "What does 'yield' do?", a: "Turns a function into a generator that emits values lazily." },
  { cat: "MEMORY", q: "What does 'is' vs '==' check?", a: "'==' checks value equality. 'is' checks memory address identity." },
  { cat: "DICTIONARY", q: "Difference between dict[key] and dict.get(key)?", a: "dict[key] raises KeyError if missing; dict.get() returns None." },
  { cat: "STRINGS", q: "How to reverse a string 's'?", a: "s[::-1] using step slice." },
  { cat: "EXCEPTIONS", q: "Base class for user-defined exceptions?", a: "Inherit from the built-in Exception class." },
  { cat: "FILE I/O", q: "Why use 'with open(...)'?", a: "Context manager automatically closes file handle safely." },
  { cat: "MODULES", q: "What is __name__ == '__main__'?", a: "Checks if script is being executed directly rather than imported." },
  { cat: "DATA STRUCTURES", q: "Time complexity of set lookup in Python?", a: "O(1) average time complexity due to hashing." }
];

// --- Active Exam Runner State ---
let examState = {
  questions: [],
  currentIndex: 0,
  score: 0,
  timerSeconds: 600,
  timerInterval: null,
  userAnswers: []
};

let currentFlashcardIndex = 0;

// --- Initialize App ---
document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  initNavigation();
  initDashboard();
  initChapters();
  initNotes();
  initFlashcards();
  initMCQSetup();
  initIDE();
  initAITutor();
  initCertificates();
  initSettings();
  updateHeaderStats();
});

// --- Theme Controller ---
function initTheme() {
  document.documentElement.setAttribute('data-theme', state.theme);
  updateThemeButtonUI();

  const themeBtn = document.getElementById('theme-toggle-btn');
  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const nextTheme = state.theme === 'dark' ? 'light' : 'dark';
      setAppTheme(nextTheme);
    });
  }
}

function updateThemeButtonUI() {
  const themeBtn = document.getElementById('theme-toggle-btn');
  if (themeBtn) {
    if (state.theme === 'dark') {
      themeBtn.innerHTML = '<i class="fa-solid fa-sun"></i> Calm Light Theme';
    } else {
      themeBtn.innerHTML = '<i class="fa-solid fa-moon"></i> Dark Theme';
    }
  }
}

function setAppTheme(newTheme) {
  state.theme = newTheme;
  store.set('pymaster_theme', newTheme);
  document.documentElement.setAttribute('data-theme', newTheme);
  updateThemeButtonUI();

  document.querySelectorAll('.theme-option-btn').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.themeVal === newTheme);
  });
}

// --- Navigation Controller ---
function initNavigation() {
  const navItems = document.querySelectorAll('.nav-item');
  navItems.forEach(item => {
    item.addEventListener('click', () => {
      const viewName = item.dataset.view;
      switchView(viewName);
    });
  });

  document.querySelectorAll('.btn-nav').forEach(btn => {
    btn.addEventListener('click', () => {
      const target = btn.dataset.target;
      if (target) switchView(target);
    });
  });
}

function switchView(viewName) {
  state.activeView = viewName;
  
  document.querySelectorAll('.nav-item').forEach(item => {
    item.classList.toggle('active', item.dataset.view === viewName);
  });

  document.querySelectorAll('.app-view').forEach(view => {
    view.style.display = 'none';
  });

  const activeViewEl = document.getElementById(`view-${viewName}`);
  if (activeViewEl) {
    activeViewEl.style.display = 'block';
  }

  const titleEl = document.getElementById('page-title');
  if (titleEl) {
    const titleMap = {
      'dashboard': 'Dashboard',
      'chapters': 'Curriculum Chapters',
      'notes': 'Rich Notes & Cheat Sheets',
      'flashcards': 'Interactive Flashcards',
      'mcq': 'MCQ Practice Test Hub',
      'ide': 'Python Code Playground',
      'ai-tutor': 'AI Tutor (Offline)',
      'certificates': 'Official Certificates',
      'settings': 'Settings & Preferences'
    };
    titleEl.textContent = titleMap[viewName] || 'PyMaster AI';
  }
}

// --- Header Stats Updater ---
function updateHeaderStats() {
  document.getElementById('header-streak').textContent = `${state.streak} Days`;
  document.getElementById('header-xp').textContent = `${state.xp.toLocaleString()} XP`;
  document.getElementById('header-coins').textContent = `${state.coins} Coins`;
}

// --- Dashboard Component ---
function initDashboard() {
  const btnShuffle = document.getElementById('btn-shuffle-quote');
  if (btnShuffle) {
    btnShuffle.addEventListener('click', shuffleQuote);
  }
  shuffleQuote();
  updateDashboardStats();
}

function shuffleQuote() {
  const random = MOTIVATIONAL_QUOTES[Math.floor(Math.random() * MOTIVATIONAL_QUOTES.length)];
  document.getElementById('quote-text').textContent = `"${random.text}"`;
  document.getElementById('quote-author').textContent = `— ${random.author}`;
}

function updateDashboardStats() {
  const completedCount = state.completedChapters.length;
  document.getElementById('dash-chapters-completed').textContent = `${completedCount} / 16`;
  document.getElementById('dash-tests-taken').textContent = state.testsTaken;
  
  const certStatusEl = document.getElementById('dash-cert-status');
  if (completedCount >= 16) {
    certStatusEl.textContent = "UNLOCKED";
    certStatusEl.style.color = "var(--accent-emerald)";
  } else {
    certStatusEl.textContent = "Locked";
    certStatusEl.style.color = "var(--accent-coral)";
  }
}

// --- Chapters Component ---
function initChapters() {
  const container = document.getElementById('chapters-list-grid');
  if (!container) return;

  container.innerHTML = '';
  CURRICULUM_CHAPTERS.forEach(ch => {
    const isCompleted = state.completedChapters.includes(ch.id);
    const card = document.createElement('div');
    card.className = 'card-box';
    card.style.display = 'flex';
    card.style.flexDirection = 'column';
    card.style.justifyContent = 'space-between';

    card.innerHTML = `
      <div>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
          <span style="font-size: 11px; font-weight: 700; color: ${isCompleted ? 'var(--accent-emerald)' : 'var(--text-muted)'};">
            ${isCompleted ? '✓ COMPLETED' : 'MODULE ' + ch.id}
          </span>
          <span class="stat-pill xp" style="font-size: 10px; padding: 2px 8px;">+50 XP</span>
        </div>
        <div style="font-size: 15px; font-weight: 700; margin-bottom: 6px;">${ch.title}</div>
        <div style="font-size: 12px; color: var(--text-muted); line-height: 1.5; margin-bottom: 14px;">${ch.desc}</div>
      </div>
      <div>
        <button class="pill-btn btn-toggle-chapter" data-id="${ch.id}" style="width: 100%; ${isCompleted ? 'background: var(--bg-card); color: var(--accent-emerald); border-color: var(--accent-emerald);' : ''}">
          ${isCompleted ? 'Mark Incomplete' : 'Complete Module'}
        </button>
      </div>
    `;

    container.appendChild(card);
  });

  document.querySelectorAll('.btn-toggle-chapter').forEach(btn => {
    btn.addEventListener('click', (e) => {
      const chId = parseInt(e.target.dataset.id);
      if (state.completedChapters.includes(chId)) {
        state.completedChapters = state.completedChapters.filter(id => id !== chId);
      } else {
        state.completedChapters.push(chId);
        state.xp += 50;
      }
      store.set('pymaster_chapters', JSON.stringify(state.completedChapters));
      store.set('pymaster_xp', state.xp);
      updateHeaderStats();
      initChapters();
      updateDashboardStats();
      initCertificates();
    });
  });

  document.getElementById('chapter-progress-text').textContent = `${state.completedChapters.length} / 16 Completed`;
}

// --- Notes Component ---
function initNotes() {
  const listEl = document.getElementById('notes-topic-list');
  const contentEl = document.getElementById('notes-content-container');
  if (!listEl || !contentEl) return;

  const notesTopics = [
    { id: 'syntax', title: 'Python Syntax & Basics', icon: 'fa-code' },
    { id: 'datatypes', title: 'Data Types Cheat Sheet', icon: 'fa-cubes' },
    { id: 'functions', title: 'Functions & Lambda', icon: 'fa-gears' },
    { id: 'oop', title: 'Object-Oriented Design', icon: 'fa-diagram-project' },
    { id: 'advanced', title: 'Decorators & Generators', icon: 'fa-bolt' }
  ];

  listEl.innerHTML = '';
  notesTopics.forEach((t, i) => {
    const li = document.createElement('li');
    li.className = `nav-item ${i === 0 ? 'active' : ''}`;
    li.style.fontSize = '12px';
    li.innerHTML = `<i class="fa-solid ${t.icon}"></i> <span>${t.title}</span>`;
    li.addEventListener('click', () => {
      document.querySelectorAll('#notes-topic-list .nav-item').forEach(el => el.classList.remove('active'));
      li.classList.add('active');
      renderNoteTopic(t.id);
    });
    listEl.appendChild(li);
  });

  renderNoteTopic('syntax');
}

function renderNoteTopic(topicId) {
  const contentEl = document.getElementById('notes-content-container');
  let html = '';

  if (topicId === 'syntax') {
    html = `
      <h2 style="font-size: 20px; font-weight: 700; margin-bottom: 12px;">Python Syntax & Core Principles</h2>
      <p style="font-size: 13px; color: var(--text-muted); line-height: 1.6; margin-bottom: 16px;">
        Python relies on indentation using four spaces instead of curly braces to define code blocks.
      </p>

      <div class="code-box">
        <div class="code-header">
          <span>example_syntax.py</span>
          <button class="copy-btn" type="button">Copy</button>
        </div>
        <div class="code-body"># Defining a function with type hinting
def greet(name: str) -> None:
    """Prints a customized greeting message."""
    print(f"Hello, {name}! Welcome to PyMaster AI.")

greet("Developer")</div>
      </div>
    `;
  } else if (topicId === 'datatypes') {
    html = `
      <h2 style="font-size: 20px; font-weight: 700; margin-bottom: 12px;">Python Data Structures Quick Reference</h2>
      <p style="font-size: 13px; color: var(--text-muted); line-height: 1.6; margin-bottom: 16px;">
        Built-in collections: Lists (mutable), Tuples (immutable), Dictionaries (key-value), and Sets (unique).
      </p>

      <div class="code-box">
        <div class="code-header"><span>collections_demo.py</span><button class="copy-btn" type="button">Copy</button></div>
        <div class="code-body"># Lists: Ordered & Mutable
my_list = [10, 20, 30]
my_list.append(40)

# Tuples: Ordered & Immutable
my_tuple = (1, 2, 3)

# Dictionaries: Hash Maps
user = {"name": "Alice", "role": "Engineer"}

# Sets: Unique Elements
unique_ids = {101, 102, 103}</div>
      </div>
    `;
  } else {
    html = `
      <h2 style="font-size: 20px; font-weight: 700; margin-bottom: 12px;">Advanced Concepts</h2>
      <p style="font-size: 13px; color: var(--text-muted); line-height: 1.6; margin-bottom: 16px;">
        Master decorators and generators for memory-efficient Python applications.
      </p>
      <div class="code-box">
        <div class="code-header"><span>decorator_example.py</span><button class="copy-btn" type="button">Copy</button></div>
        <div class="code-body">def my_decorator(func):
    def wrapper():
        print("Something before function.")
        func()
        print("Something after function.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()</div>
      </div>
    `;
  }

  contentEl.innerHTML = html;
  attachCopyButtons(contentEl);
}

// Copies the text of each code box's body to the clipboard when its Copy button is clicked.
function attachCopyButtons(root) {
  root.querySelectorAll('.code-box').forEach(box => {
    const btn = box.querySelector('.copy-btn');
    const body = box.querySelector('.code-body');
    if (!btn || !body) return;
    btn.addEventListener('click', () => copyText(body.textContent, btn));
  });
}

function copyText(text, btn) {
  const done = () => {
    const original = btn.textContent;
    btn.textContent = 'Copied!';
    setTimeout(() => { btn.textContent = original; }, 1200);
  };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(done).catch(() => fallbackCopy(text, done));
  } else {
    fallbackCopy(text, done);
  }
}

function fallbackCopy(text, done) {
  const ta = document.createElement('textarea');
  ta.value = text;
  ta.style.position = 'fixed';
  ta.style.opacity = '0';
  document.body.appendChild(ta);
  ta.select();
  try { if (document.execCommand('copy')) done(); } catch (e) { /* ignore */ }
  document.body.removeChild(ta);
}

// --- Flashcards Component ---
function initFlashcards() {
  const fcCard = document.getElementById('active-flashcard');
  if (!fcCard) return;

  fcCard.addEventListener('click', () => {
    fcCard.classList.toggle('flipped');
  });

  document.getElementById('btn-fc-prev').addEventListener('click', () => {
    if (currentFlashcardIndex > 0) {
      currentFlashcardIndex--;
      renderFlashcard();
    }
  });

  document.getElementById('btn-fc-next').addEventListener('click', () => {
    if (currentFlashcardIndex < FLASHCARDS.length - 1) {
      currentFlashcardIndex++;
      renderFlashcard();
    }
  });

  renderFlashcard();
}

function renderFlashcard() {
  const card = FLASHCARDS[currentFlashcardIndex];
  document.getElementById('fc-category').textContent = card.cat;
  document.getElementById('fc-question').textContent = card.q;
  document.getElementById('fc-answer').textContent = card.a;
  document.getElementById('fc-counter').textContent = `Card ${currentFlashcardIndex + 1} / ${FLASHCARDS.length}`;
  document.getElementById('active-flashcard').classList.remove('flipped');
}

// --- MCQ Practice Test Launcher ---
function initMCQSetup() {
  setupPillGroup('pill-group-questions');
  // Both timer rows are ONE choice, so selecting in either row deselects the other.
  setupPillGroup(['pill-group-timer-row1', 'pill-group-timer-row2']);
  setupPillGroup('pill-group-topics');

  document.getElementById('btn-start-mcq-exam').addEventListener('click', launchMCQExam);
  document.getElementById('btn-exam-quit').addEventListener('click', quitMCQExam);
  document.getElementById('btn-exam-next').addEventListener('click', nextMCQQuestion);
  document.getElementById('btn-restart-exam').addEventListener('click', resetMCQExam);
}

function setupPillGroup(groupIds) {
  const ids = Array.isArray(groupIds) ? groupIds : [groupIds];
  const buttons = ids.flatMap(id => {
    const group = document.getElementById(id);
    return group ? [...group.querySelectorAll('.pill-btn')] : [];
  });

  buttons.forEach(btn => {
    btn.addEventListener('click', () => {
      buttons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    });
  });
}

function launchMCQExam() {
  const qBtn = document.querySelector('#pill-group-questions .pill-btn.active');
  const count = parseInt(qBtn ? qBtn.dataset.val : 20);

  let timerVal = 10;
  const tBtn = document.querySelector('#pill-group-timer-row1 .pill-btn.active, #pill-group-timer-row2 .pill-btn.active');
  if (tBtn) timerVal = parseInt(tBtn.dataset.val);

  const topicBtn = document.querySelector('#pill-group-topics .pill-btn.active');
  const topicFilter = topicBtn ? topicBtn.dataset.topic : 'ALL';

  let filtered = QUIZ_BANK;
  if (topicFilter !== 'ALL') {
    filtered = QUIZ_BANK.filter(q => q.topic === topicFilter);
    if (filtered.length === 0) filtered = QUIZ_BANK;
  }

  const shuffled = [...filtered].sort(() => 0.5 - Math.random());
  const selectedQuestions = shuffled.slice(0, Math.min(count, shuffled.length));

  examState = {
    questions: selectedQuestions,
    currentIndex: 0,
    score: 0,
    timerSeconds: timerVal > 0 ? timerVal * 60 : null,
    timerInterval: null,
    userAnswers: []
  };

  document.getElementById('mcq-setup-screen').style.display = 'none';
  document.getElementById('mcq-results-screen').style.display = 'none';
  document.getElementById('mcq-runner-screen').style.display = 'block';

  document.getElementById('exam-topic-badge').textContent = `Topic: ${topicFilter}`;
  
  if (examState.timerSeconds !== null) {
    startExamTimer();
  } else {
    document.getElementById('exam-timer-display').textContent = 'Unlimited';
  }

  renderExamQuestion();
}

function startExamTimer() {
  clearInterval(examState.timerInterval);
  updateTimerDisplay();
  
  examState.timerInterval = setInterval(() => {
    if (examState.timerSeconds <= 0) {
      clearInterval(examState.timerInterval);
      finishExam();
    } else {
      examState.timerSeconds--;
      updateTimerDisplay();
    }
  }, 1000);
}

function updateTimerDisplay() {
  if (examState.timerSeconds === null) return;
  const mins = Math.floor(examState.timerSeconds / 60);
  const secs = examState.timerSeconds % 60;
  document.getElementById('exam-timer-display').textContent = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
}

function renderExamQuestion() {
  const q = examState.questions[examState.currentIndex];
  document.getElementById('exam-q-counter').textContent = `Question ${examState.currentIndex + 1} / ${examState.questions.length}`;
  document.getElementById('exam-question-text').textContent = `${examState.currentIndex + 1}. ${q.q}`;

  const optionsContainer = document.getElementById('exam-options-container');
  optionsContainer.innerHTML = '';
  document.getElementById('exam-explanation-box').style.display = 'none';

  q.options.forEach((optText, index) => {
    const label = document.createElement('label');
    label.className = 'option-item';
    label.innerHTML = `
      <input type="radio" name="exam-option" value="${index}">
      <span>${escapeHtml(optText)}</span>
    `;
    label.addEventListener('click', () => {
      document.querySelectorAll('.option-item').forEach(el => el.style.borderColor = 'var(--border-color)');
      label.style.borderColor = 'var(--primary)';
    });
    optionsContainer.appendChild(label);
  });
}

function nextMCQQuestion() {
  const selected = document.querySelector('input[name="exam-option"]:checked');
  if (!selected) {
    alert("Please select an answer option to proceed!");
    return;
  }

  const answerIndex = parseInt(selected.value);
  const currentQ = examState.questions[examState.currentIndex];
  
  if (answerIndex === currentQ.answer) {
    examState.score++;
  }

  examState.userAnswers.push(answerIndex);
  examState.currentIndex++;

  if (examState.currentIndex < examState.questions.length) {
    renderExamQuestion();
  } else {
    finishExam();
  }
}

function finishExam() {
  clearInterval(examState.timerInterval);
  state.testsTaken++;
  const total = examState.questions.length;
  const percent = Math.round((examState.score / total) * 100);
  const xpReward = examState.score * 10;
  
  state.xp += xpReward;
  store.set('pymaster_xp', state.xp);
  store.set('pymaster_tests', state.testsTaken);
  updateHeaderStats();

  document.getElementById('mcq-runner-screen').style.display = 'none';
  document.getElementById('mcq-results-screen').style.display = 'block';

  document.getElementById('result-score-percent').textContent = `${percent}%`;
  document.getElementById('result-score-detail').textContent = `${examState.score} / ${total}`;
  document.getElementById('result-xp-reward').textContent = `+${xpReward} XP`;
  updateDashboardStats();
}

function quitMCQExam() {
  if (confirm("Are you sure you want to exit the current exam? Progress will be lost.")) {
    clearInterval(examState.timerInterval);
    resetMCQExam();
  }
}

function resetMCQExam() {
  document.getElementById('mcq-runner-screen').style.display = 'none';
  document.getElementById('mcq-results-screen').style.display = 'none';
  document.getElementById('mcq-setup-screen').style.display = 'block';
}

// --- Code IDE Component ---
function initIDE() {
  const btnRun = document.getElementById('btn-ide-run');
  const btnClear = document.getElementById('btn-ide-clear');
  const templateSelect = document.getElementById('ide-template-select');
  
  if (btnRun) btnRun.addEventListener('click', runIDECode);
  if (btnClear) btnClear.addEventListener('click', () => {
    document.getElementById('ide-code-input').value = '';
    document.getElementById('ide-console-output').textContent = '>>> Console cleared.';
  });

  if (templateSelect) {
    templateSelect.addEventListener('change', (e) => {
      const val = e.target.value;
      const codeInput = document.getElementById('ide-code-input');
      if (val === 'hello') {
        codeInput.value = `print("Hello, PyMaster AI!")\nprint("Build Python apps with ease.")`;
      } else if (val === 'loops') {
        codeInput.value = `# Loop demonstration\nfor i in range(1, 6):\n    print(f"Iteration {i}: Square = {i**2}")`;
      } else if (val === 'functions') {
        codeInput.value = `def add_numbers(a, b):\n    return a + b\n\nresult = add_numbers(15, 25)\nprint(f"Sum: {result}")`;
      } else if (val === 'class') {
        codeInput.value = `class Student:\n    def __init__(self, name):\n        self.name = name\n    def greet(self):\n        return f"Student {self.name} ready!"\n\ns = Student("Alex")\nprint(s.greet())`;
      }
    });
  }
}

function runIDECode() {
  const code = document.getElementById('ide-code-input').value;
  const consoleOut = document.getElementById('ide-console-output');
  consoleOut.textContent = ">>> Running script...\n";

  setTimeout(() => {
    try {
      let mockOutput = [];
      const lines = code.split('\n');
      
      lines.forEach(line => {
        const trimmed = line.trim();
        if (trimmed.startsWith('print(')) {
          const content = trimmed.substring(6, trimmed.length - 1).replace(/['"]/g, '');
          mockOutput.push(content);
        }
      });

      if (mockOutput.length === 0) {
        mockOutput.push("Script executed cleanly with 0 stdout outputs.");
      }

      consoleOut.textContent = `>>> Output (simulated preview):\n${mockOutput.join('\n')}\n\n[Process Finished - Exit Code 0]\nNote: this is a simulated preview - variables, f-strings and expressions are not evaluated.`;
    } catch (err) {
      consoleOut.textContent = `>>> SyntaxError / Execution Error:\n${err.message}`;
    }
  }, 400);
}

// --- AI Tutor Component ---
function initAITutor() {
  const btnSend = document.getElementById('btn-ai-send');
  const inputEl = document.getElementById('ai-user-input');
  
  if (btnSend) btnSend.addEventListener('click', sendAIMessage);
  if (inputEl) {
    inputEl.addEventListener('keypress', (e) => {
      if (e.key === 'Enter') sendAIMessage();
    });
  }
}

function sendAIMessage() {
  const inputEl = document.getElementById('ai-user-input');
  const query = inputEl.value.trim();
  if (!query) return;

  const historyEl = document.getElementById('ai-chat-history');

  // Add User Message
  const userMsg = document.createElement('div');
  userMsg.style.display = 'flex';
  userMsg.style.justifyContent = 'flex-end';
  userMsg.innerHTML = `
    <div style="background-color: var(--primary); color: #ffffff; padding: 12px 16px; border-radius: var(--radius-md); font-size: 13px; max-width: 80%;">
      ${escapeHtml(query)}
    </div>
  `;
  historyEl.appendChild(userMsg);
  inputEl.value = '';

  // Generate Offline Response
  setTimeout(() => {
    const aiMsg = document.createElement('div');
    aiMsg.style.display = 'flex';
    aiMsg.style.gap = '10px';
    
    let replyText = getAITutorResponse(query);

    aiMsg.innerHTML = `
      <div style="font-size: 20px;">🤖</div>
      <div style="background-color: var(--bg-card); border: 1px solid var(--border-color); padding: 12px 16px; border-radius: var(--radius-md); font-size: 13px; line-height: 1.5; max-width: 80%;">
        ${replyText}
      </div>
    `;
    historyEl.appendChild(aiMsg);
    historyEl.scrollTop = historyEl.scrollHeight;
  }, 500);
}

function getAITutorResponse(q) {
  const lower = q.toLowerCase();
  if (lower.includes('decorator')) {
    return `<strong>Decorators in Python:</strong><br>A decorator takes a function as an argument, adds extra behavior, and returns a new function.<br><br><code>@my_decorator<br>def hello(): print("hi")</code>`;
  } else if (/\b(loops?|for|while)\b/.test(lower)) {
    return `<strong>Loops in Python:</strong><br>Use <code>for item in iterable:</code> to iterate over lists or <code>range()</code>. Use <code>while condition:</code> for conditional iterations.`;
  } else if (lower.includes('list') || lower.includes('tuple')) {
    return `<strong>Lists vs Tuples:</strong><br>Lists <code>[1, 2, 3]</code> are mutable (modifiable). Tuples <code>(1, 2, 3)</code> are immutable and faster for read-only data.`;
  } else if (lower.includes('class') || lower.includes('oop') || lower.includes('object')) {
    return `<strong>Object-Oriented Programming (OOP):</strong><br>Classes define blueprints with <code>class MyClass:</code> and constructors <code>def __init__(self):</code>.`;
  } else {
    return `Python is a high-level, interpreted programming language known for clean readable syntax. Keep practicing with our <strong>MCQ Practice Test Hub</strong> and <strong>Code IDE</strong>!`;
  }
}

// --- Certificates Component ---
function initCertificates() {
  const completedCount = state.completedChapters.length;
  document.getElementById('cert-chapter-count').textContent = completedCount;
  
  const fillPct = Math.round((completedCount / 16) * 100);
  document.getElementById('cert-progress-fill').style.width = `${fillPct}%`;

  const btnDownload = document.getElementById('btn-download-cert');
  const lockWarn = document.getElementById('cert-lock-warning');

  if (completedCount >= 16) {
    btnDownload.disabled = false;
    btnDownload.style.opacity = '1';
    btnDownload.style.cursor = 'pointer';
    btnDownload.textContent = '🎓 Download Official Certificate (PDF)';
    lockWarn.style.backgroundColor = 'rgba(16,185,129,0.1)';
    lockWarn.style.borderColor = 'var(--accent-emerald)';
    lockWarn.style.color = 'var(--accent-emerald)';
    lockWarn.innerHTML = '✓ Congratulations! All 16 modules completed. Your certificate is unlocked.';

    btnDownload.onclick = () => {
      alert("Certificate generated successfully! PyMaster AI Graduation Certificate downloading...");
    };
  } else {
    btnDownload.disabled = true;
    btnDownload.onclick = null;
    btnDownload.style.opacity = '0.5';
    btnDownload.style.cursor = 'not-allowed';
    btnDownload.innerHTML = '<i class="fa-solid fa-download"></i> Download Official Certificate (Locked)';
    lockWarn.style.backgroundColor = 'rgba(239,68,68,0.1)';
    lockWarn.style.borderColor = 'var(--accent-coral)';
    lockWarn.style.color = 'var(--accent-coral)';
    lockWarn.innerHTML = '<i class="fa-solid fa-lock"></i> Complete all 16 curriculum chapters to unlock your verified graduation certificate.';
  }
}

// --- Settings Component ---
function initSettings() {
  document.querySelectorAll('.theme-option-btn').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.themeVal === state.theme);
    btn.addEventListener('click', () => {
      setAppTheme(btn.dataset.themeVal);
    });
  });

  const btnReset = document.getElementById('btn-reset-data');
  if (btnReset) {
    btnReset.addEventListener('click', () => {
      if (confirm("Reset all learning progress, XP, and chapter completions?")) {
        store.clear();
        state.xp = 1250;
        state.coins = 340;
        state.streak = 7;
        state.completedChapters = [1, 2, 3, 4, 5];
        state.testsTaken = 12;
        updateHeaderStats();
        initChapters();
        updateDashboardStats();
        initCertificates();
        alert("Progress reset to default state.");
      }
    });
  }
}
