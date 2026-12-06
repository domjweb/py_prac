## Part 1 — The basics

### B01 · Comments, print, running a file
- [x] Write a single-line comment and a comment at the end of a line of code
- [x] Write a docstring (triple-quoted string) at the top of the file describing what it does
- [x] `print` a string, a number, and an empty line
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