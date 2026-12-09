# MODUL 7 — Programming Language (Python) — विस्तृत notes (हिंदी)

> आधिकारिक पाठ्यपुस्तक (Trade Theory) के lessons 120-137 का हिंदी में विस्तार से व्याख्यान।
> सीखने के उद्देश्य: Python से basic programs बनाना, मूल अवधारणाओं को समझना और basic applications विकसित करना, built-in modules से जटिल computing problems समाधानना।

---

## 7.1 Python का परिचय और इतिहास

**Python** एक बहुत लोकप्रिय programming language है, जो **Guido van Rossum** द्वारा **1991** में designed की गई। अतः यह दुनिया में सबसे लोकप्रिय और व्यापक उपयोग में आने वाली languages में से एक है।

### Python की विशेषताएँ:
- **high-level language**: मानवीय भाषा के निकट, abstraction का स्तर cao
- **syntax संक्षिप्त**: कम lines में concepts को व्यक्त कर सकता है
- **easy to learn**: syntax स्पष्ट, programming newcomers के लिए उपयुक्त
- **interpreted language**: line-by-line execution, compilation की आवश्यकता नहीं
- **cross-platform**: एक ही code nhiu platforms पर चलता है
- **powerful standard library और third-party libraries**

### अनुप्रयोग क्षेत्र:
- console programs
- GUI (graphic interface) programs
- web programming
- data analysis
- artificial intelligence, machine learning, automation scripts

---

## 7.2 environment setup

1. **download और install**: python.org से संबंधित system के लिए Python install package download करें, install के दौरान Add to PATH select करें
2. **chalane के तरीके**:
   - **IDLE**: Python द्वाराअपने साथ integrated development environment
   - **command line**: सीधे `python` type करके interactive environment में प्रवेश
   - **Jupyter Notebook**: data analysis के लिए उपयुक्त
   - **PyCharm, VS Code**: professional IDE

---

## 7.3 basic syntax

### indentation rules (Python विशेषता, अनिवार्य)
- Python **indentation (चौक/अवराम)** द्वारा code block को दर्शाता है, **बड़े पाइप `{}`** द्वारा नहीं
- एक code block का indentation बराबर होना चाहिए (usually 4 spaces)

```python
if True:
    print("यह code block के अंदर है")   # 4 spaces indentation
print("यह code block के बाहर है")
```

### variables और data types
Python variables में **pre-declaration की आवश्यकता नहीं**, interpreter आस्ते प्रकार निर्धारित करता है:
```python
name = "Ram"       # string str
age = 20           # integer int
price = 3.14       # float
is_student = True  # boolean bool
```

### प्रचलित data types:
- **int (पूर्णांक)**: `10`
- **float (आसन्न)**: `3.14`
- **str (शब्दकोश)**: `"Hello"`
- **bool (boolean)**: `True` / `False`

---

## 7.4 operators

| प्रकार | operators | विवरण |
|---|---|---|
|गणितीय (arithmetic) | `+` `-` `*` `/` `%` `**` `//` | addition, subtraction, multiplication, division, modulus, power, integer division |
| तुलना (comparison) | `>` `<` `>=` `<=` `==` `!=` | तुलना |
| logic (logical) | `and` `or` `not` | logical operations |
| assignment | `=` `+=` `-=` `*=` `/=` | assignment |

```python
x = 10
y = 3
print(x ** y)   # 1000 (power)
print(x // y)   # 3 (integer division)
print(x % y)    # 1 (modulus)
```

---

## 7.5 control flow

### conditional statements
```python
marks = 85
if marks >= 90:
    print("उत्कृष्ट")
elif marks >= 80:
    print("उत्तम")
else:
    print("प्रयास करें")
```

### loop statements
```python
# for loop
for i in range(1, 6):     # 1 से 5
    print(i)

# while loop
i = 1
while i <= 5:
    print(i)
    i += 1
```

### break और continue:
- **break**: लूप से बाहर निकलना
- **continue**: इस बार को छोड़कर अगली बार continued

---

## 7.6 functions (फंक्शन)

```python
# def द्वारा function definition
def add(a, b):
    return a + b

result = add(5, 3)
print(result)   # 8

# default parameters के साथ
def greet(name, msg="नमस्ते"):
    print(msg, name)

greet("Ram")          # नमस्ते Ram
greet("Sita", "हैलो")   # हैलो Sita
```

### lambda function (anonymous function):
- walang name वाला संक्षिप्त function, **`lambda`** द्वारा defined
- साधारण, एक बार के उपयोग के लिए उपयुक्त

```python
square = lambda x: x * x
print(square(4))   # 16
```

---

## 7.7 चार मूल data structures (महत्वपूर्ण)

### 1. list (लीस्ट) — mutable, square brackets `[]`
```python
fruits = ["सेब", "केला", "अनानास"]
fruits.append("पीला")      # अंत में जोड़ना
fruits[0]                  # पहला तत्व "सेब"
len(fruits)                # length 4
fruits.remove("केला")     # हटाना
```

### 2. tuple (टफल) — immutable, round brackets `()`
```python
points = (10, 20)
points[0]                  # 10
# points[0] = 15           # error! tuple संशोधित नहीं होता
```

### 3. dictionary (डिक्शनरी) — key-value, curly brackets `{}`
```python
student = {"name": "Ram", "age": 20}
print(student["name"])     # Ram
student["marks"] = 85      # key-value जोड़ना
```

### 4. set (सेट) — unordered, no duplicates, curly brackets `{}`
```python
nums = {1, 2, 2, 3}
print(nums)               # {1, 2, 3} (duplicate removed)
```

### list vs tuple vs dict (अनिवार्य):

| तुलना | list | tuple | dict |
|---|---|---|---|
| symbol | `[]` | `()` | `{}` |
| mutability | mutable | **immutable** | mutable |
| elements | index द्वारा access | index द्वारा access | key द्वारा access |
| duplicates | duplicates allowed | duplicates allowed | key duplicate नहीं |

---

## 7.8 file operations

```python
# फ़ाइल लिखना
with open("data.txt", "w", encoding="utf-8") as f:
    f.write("यह लिखा गया content है\n")

# फ़ाइल पढ़ना
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# line-by-line पढ़ना
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())
```

**with statement** स्वचालित रूप से फ़ाइल बंद करता है, उपयोग अनुशंसित है।

---

## 7.9 modules और packages

**module (मोड्यूल)**: एक `.py` फ़ाइल एक module है। **package (पैकेज)**: कई modules contain directory।

### module import करने के तरीके:
```python
import math            # पूरा module import
print(math.sqrt(16))   # 4.0

from math import pi    # module से विशिष्ट सामग्री import
print(pi)

import math as m       # alias (नाम)
print(m.sqrt(9))       # 3.0
```

### प्रचलित built-in modules:
- **math**: mathematical functions
- **random**: random numbers
- **datetime**: date and time
- **os**: operating system functions
- **sys**: Python interpreter related

> सीखने की अपेक्षा: **built-in modules** का उपयोग करके जटिल computing problems समाधानना।

---

## 7.10 exception handling

```python
try:
    x = 10 / 0
except ZeroDivisionError as e:
    print("zero division अवरोध कैच गया:", e)
finally:
    print("अवरोध की परवाह नहीं यह ज़रूर चलता")
```

- **try**: error हो सकने वाला code
- **except**: exception catch और processing
- **finally**:ज़रूर execute

---

## 📌 इस module के अनिवार्य बिंदु

1. Python **Guido van Rossum** द्वारा **1991** में design किया गया, high-level, interpreted, cross-platform language है।
2. Python **indentation** द्वारा code block को दर्शाता है (बड़े पाइप नहीं)।
3. **lambda** anonymous function है, जैसे `square = lambda x: x*x`।
4. **list mutable `[]`, tuple immutable `()`, dictionary key-value `{}`, set duplicates remove `{}`**।
5. `range(1, 6)` 1 से 5 generate करता है।
6. function **`def`** द्वारा defined, `return` द्वारा value return करता है.
7. फ़ाइल operations में **`with open(...)`** अनुशंसित, स्वचालित रूप से फ़ाइल बंद करता है.
8. module import: `import module`, `from module import content`, `import module as alias`।
9. exception handling: **try-except-finally**।

---

## 🎯 इस module का अभ्यास (03_question_practice/module7_questions.md में देखें)
