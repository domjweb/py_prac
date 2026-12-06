# 01a — Basics Walkthrough

**EPS:** §3A (repetition) · **Level:** 1 → early 2 · **Time:** 15–25 min per section; spread across as many sessions as you need.
**Comes after:** [01_SETUP_TOOLCHAIN.md](01_SETUP_TOOLCHAIN.md) · **Comes before:** [02_ASSESSMENT.md](02_ASSESSMENT.md)

The assessment asks you to *solve* small problems. This page comes first: it only asks you to **do each basic thing once**, so that nothing in the assessment is the first time you've typed it. There's no problem solving here, only "can I write this and see it work?"

## How to work through it

1. Code goes in `3_mac_python_practice/basics\`, one file per section: `b01_comments_print.py`, `b02_numbers.py`, and so on.
2. Every item ends with a `print(...)`, so you can **see** the result. Run with `uv run python basics/b01_comments_print.py`.
3. Before running a line, predict what it will print. If you were wrong, that's the most useful moment on the page: add a comment saying what surprised you.
4. Items marked ⚠ are **meant** to raise an error. Run them, read the traceback, then comment the line out and note the error type next to it.
5. Use docs and notes freely here; this is the Guided pass. Tick `[x]` an item once you've done it, and add `(m)` if you did it from memory.
6. A section is done when every item is ticked. Sections can be done out of order, but B01–B07 come before B08 onward.

---

## Part 1 — The basics

### B01 · Comments, print, running a file
- [ ] Write a single-line comment and a comment at the end of a line of code
- [ ] Write a docstring (triple-quoted string) at the top of the file describing what it does
- [ ] `print` a string, a number, and an empty line
- [ ] `print` several values in one call, then change the separator with `sep=` and the line ending with `end=`
- [ ] Comment out a line so it doesn't run, then run the file to confirm

### B02 · Variables and numbers
- [ ] Create an `int` and a `float`; print each with `type()`
- [ ] Use every arithmetic operator: `+ - * / // % **`; predict each result first
- [ ] Show that `/` always gives a `float` and `//` doesn't (try `7 / 2` and `7 // 2`)
- [ ] Use `%` to test whether a number is even
- [ ] Use `round()`, `abs()`, `min()`, `max()`
- [ ] Reassign a variable, then update it in place with `+=` and `*=`
- [ ] Convert between types: `int("42")`, `float("3.5")`, `str(10)`, `int(3.9)` (what happens to the `.9`?)
- [ ] ⚠ `int("hello")`: which error type?

### B03 · Strings
- [ ] Create strings with single quotes, double quotes, and triple quotes (multi-line)
- [ ] Join two strings with `+`; repeat one with `*`
- [ ] `len()` of a string
- [ ] **Index:** first character, last character with `[-1]`
- [ ] **Slice:** first 3 characters, everything from index 2, every second character `[::2]`, the string reversed `[::-1]`
- [ ] Methods: `.upper()`, `.lower()`, `.strip()`, `.replace()`, `.split()`, `.startswith()`, `.find()`
- [ ] `" ".join(...)` a list of words back into a sentence
- [ ] Check whether a word is inside a string with `in`
- [ ] f-strings: insert a variable, round a float with `:.2f`, right-align a value with `:>8`
- [ ] ⚠ Try to change one character: `s[0] = "X"`. Which error, and what does it tell you about strings?
- [ ] ⚠ `"age: " + 30`: which error, and two ways to fix it?

### B04 · Booleans, None, comparisons
- [ ] Print the result of each comparison: `== != < > <= >=`
- [ ] Combine conditions with `and`, `or`, `not`
- [ ] Truthiness: print `bool()` of `0`, `1`, `""`, `"a"`, `[]`, `[0]`, `None`
- [ ] Assign `None` to a variable and check it with `is None`
- [ ] Compare strings: `"apple" < "banana"`, `"Apple" == "apple"`

### B05 · Conditionals
- [ ] `if` on its own
- [ ] `if / else`
- [ ] `if / elif / else` with at least three branches
- [ ] A nested `if` inside another `if`
- [ ] A one-line conditional expression: `label = "even" if n % 2 == 0 else "odd"`

### B06 · Loops
- [ ] `for` over `range(5)`, `range(2, 10)`, `range(10, 0, -2)`; predict each first
- [ ] `for` over the characters of a string
- [ ] `while` loop counting down to 0
- [ ] `break` out of a loop early; `continue` to skip one item
- [ ] Accumulator: sum the numbers 1–100 in a loop (then check against `sum(range(1, 101))`)
- [ ] `enumerate()` to print index and value together
- [ ] A loop inside a loop (print a small multiplication table)

### B07 · Functions
- [ ] Define a function with no parameters and call it
- [ ] Define one with parameters that **returns** a value; print the result
- [ ] Show the difference between `return` and `print` inside a function (what does the call give back in each case?)
- [ ] Give a parameter a default value; call it with and without that argument
- [ ] Call a function using keyword arguments in a different order
- [ ] Return two values at once and unpack them: `low, high = min_max(nums)`
- [ ] Add a docstring and simple type hints: `def area(w: float, h: float) -> float:`
- [ ] Call one of your functions from inside another
- [ ] Scope: create a variable inside a function and try to print it outside. ⚠ Which error?

---

## Part 2 — Data structures

Do the same things with each structure: **create it, read from it, change it, loop over it, check membership.** Noticing what each one *can't* do is part of the exercise.

### B08 · Lists
- [ ] Create an empty list and a list of 5 items; print `len()`
- [ ] **Index:** first, last, second-to-last
- [ ] **Slice:** first 3, last 2, every other item, reversed copy with `[::-1]`
- [ ] Add: `.append()`, `.insert()`, `.extend()`
- [ ] Remove: `.remove(value)`, `.pop()`, `.pop(0)`, `del items[1]`
- [ ] Change one item by index: `items[0] = ...`
- [ ] Check membership with `in`; find position with `.index()`; count with `.count()`
- [ ] `sorted(items)` vs `items.sort()`: which one changes the list and which returns a new one?
- [ ] `sum()`, `min()`, `max()` on a list of numbers
- [ ] Loop over it with `for`, then with `enumerate()`
- [ ] A list of lists (a 3×3 grid); print one row, then one single cell
- [ ] **Aliasing:** `b = a`, then `b.append(99)`, then print `a`. Then repeat with `b = a.copy()`. Explain the difference in a comment.
- [ ] ⚠ `items[100]`: which error?

### B09 · Tuples
- [ ] Create a tuple; index and slice it like a list
- [ ] Create a one-item tuple. Why is `(5)` not a tuple but `(5,)` is?
- [ ] Unpack: `x, y = (3, 4)`
- [ ] Swap two variables in one line: `a, b = b, a`
- [ ] ⚠ Try to change an item: which error? When would you *want* something that can't change?

### B10 · Dictionaries
- [ ] Create an empty dict and one with 3 key/value pairs
- [ ] Read a value by key; read a missing key safely with `.get(key, default)`
- [ ] ⚠ Read a missing key with `d["nope"]`: which error?
- [ ] Add a new pair; change an existing value; delete one with `del` and one with `.pop()`
- [ ] Print `.keys()`, `.values()`, `.items()`
- [ ] Loop over it three ways: over keys, over values, over `key, value` in `.items()`
- [ ] Check whether a **key** exists with `in`. Does `in` check keys or values?
- [ ] ⚠ **Slicing:** try `d[0:2]`. Dicts aren't sliced; you look things up by key. Then get "the first two pairs" anyway with `list(d.items())[:2]`
- [ ] Nested dict: a dict whose values are dicts; read one inner value
- [ ] A **list of dicts** (3 people with `name` and `age`); loop and print each name
- [ ] Count letters in a word using a dict (`counts[ch] = counts.get(ch, 0) + 1`)
- [ ] `sorted(d)` and `sorted(d.items(), key=lambda kv: kv[1])`: sort by key, then by value

### B11 · Sets
- [ ] Create a set; add and remove items (`.add`, `.remove`, `.discard`); what's the difference between `remove` and `discard` for a missing item?
- [ ] Create an empty set. Why does `{}` give you a dict, not a set?
- [ ] Remove duplicates from a list with `set()`. What happened to the order?
- [ ] Union `|`, intersection `&`, difference `-` of two sets
- [ ] Membership with `in`
- [ ] ⚠ Try `s[0]`: which error, and why can't sets be indexed?

### B12 · Comprehensions
- [ ] List comprehension: squares of 1–10
- [ ] With a condition: only the even squares
- [ ] Transform strings: lower-case every word in a list
- [ ] Dict comprehension: `{word: len(word) for word in words}`
- [ ] Set comprehension: the unique first letters of a list of words
- [ ] Rewrite one comprehension as a normal `for` loop, and one loop as a comprehension

### B13 · Converting between types and structures
- [ ] `list("hello")`, `"".join([...])`, `"a,b,c".split(",")`
- [ ] `list(d)`, `list(d.values())`, `dict(zip(keys, values))`
- [ ] `tuple(a_list)`, `list(a_tuple)`, `set(a_list)`, `sorted(a_set)`
- [ ] Check types with `type()` and `isinstance()`

---

## Part 3 — Putting the pieces in place

### B14 · Input and handling errors
- [ ] Ask for a name with `input()` and greet the user
- [ ] Ask for a number and convert it with `int()`
- [ ] ⚠ Type a word instead of a number: which error?
- [ ] Wrap the conversion in `try / except ValueError` and print a friendly message
- [ ] Loop until the user enters a valid number
- [ ] Trigger and read one traceback for each: `NameError`, `TypeError`, `IndexError`, `KeyError`, `ValueError`, `ZeroDivisionError`, `AttributeError`. For each, add a comment saying in plain words what went wrong.

### B15 · Modules and imports
- [ ] `import math`; use `math.sqrt` and `math.pi`
- [ ] `from random import choice, randint`; pick a random item from a list
- [ ] Put two functions in your own file `helpers.py` and import them into another file
- [ ] Add `if __name__ == "__main__":` to `helpers.py`. Run it directly, then import it, and note the difference.

### B16 · Files (text)
- [ ] Write 3 lines to a text file using `pathlib.Path(...).write_text(...)`
- [ ] Read it back with `.read_text()` and print it
- [ ] Read it line by line with `with open(...) as f:` and a `for` loop
- [ ] Append a line with mode `"a"`
- [ ] ⚠ Open a file that doesn't exist: which error?

### B17 · Classes (first look)
- [ ] Define a class with `__init__` that stores two attributes
- [ ] Create two instances with different values; print an attribute of each
- [ ] Add a method that uses `self`; call it
- [ ] Add `__repr__` and print an instance before and after adding it
- [ ] Change an attribute on one instance and confirm the other didn't change

---

## When you're done

- Every box ticked means you've done each basic once. That's **Guided**, not fluent, and that's the point.
- Log it in [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md): which sections felt easy, which surprised you, and which ⚠ errors were new to you.
- Go on to [02_ASSESSMENT.md](02_ASSESSMENT.md). You don't need everything here to feel solid first.
- Later, use this page for **recall**: pick a random section, start from a blank file, write it without looking, and mark the items you did from memory with `(m)`.
