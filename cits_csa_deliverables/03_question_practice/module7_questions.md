# प्रश्न-समाधानय — MODUL 7: Python (Python language)

> आधिकारिक question bank के question pattern के अनुसाररचित: MCQ + theory questions, उत्तर और हिंदी में व्याख्या के साथ.

## 📝 multiple choice questions (MCQ)

**1. Python किसने और कब design किया था?**
A. Guido van Rossum, 1991  B. Rasmus Lerdorf, 1994  C. James Gosling, 1995  D. Bjarne Stroustrup, 1985
**उत्तर: A**
**व्याख्या**: Python **Guido van Rossum** द्वारा **1991** में design किया गया. (PHP Rasmus Lerdorf 1994 का है, confuse न करें.)

**2. Python programme code block को दर्शाने के लिए क्या उपयोग करता है?**
A. बड़े पाइप {}  B. indentation  C. round brackets ()  D. square brackets []
**उत्तर: B**
**व्याख्या**: Python **indentation** द्वारा code block को दर्शाता है (बड़े पाइप नहीं), एक code block का indentation बराबर होना चाहिए.

**3. function define करने के लिए कौनसा keyword है?**
A. function  B. def  C. fn  D. func
**उत्तर: B**
**व्याख्या**: Python में **`def`** द्वारा function define किया जाता है, जैसे `def add(a, b):`.

**4. निम्नलिखित में Python anonymous function (lambda) कौनसा है?**
A. `def f(x): return x`  B. `lambda x: x*x`  C. `function x: x`  D. `=> x*x`
**उत्तर: B**
**व्याख्या**: **lambda** anonymous function define करता है,अलॉन `lambda parameter: expression`.

**5. Python में immutable (संशोधन-अयोग्य) data structure कौनसा है?**
A. list  B. tuple  C. dict  D. set
**उत्तर: B**
**व्याख्या**: **tuple** immutable है, creation के बाद संशोधित नहीं होता; list, dict, set mutable हैं.

**6. square brackets `[]` द्वारा दर्शाया गया data structure कौनसा है?**
A. tuple  B. list  C. dict  D. set
**उत्तर: B**
**व्याख्या**: **list `[]`** द्वारा, tuple `()`, dict और set `{}` द्वारा.

**7. dictionary (डिक्शनरी) में elements किस रूप में storage होते हैं?**
A. केवल index  B. key-value pair  C. केवल value  D. केवल key
**उत्तर: B**
**व्याख्या**: **डिक्शनरी key-value pair** रूप में data storage करती है, key द्वारा access की जाती है.

**8. `range(1, 6)` द्वारा generate की गई series क्या है?**
A. 1 से 6 (6 सहित)  B. 1 से 5 (6 अला phng)  C. 0 से 5  D. 1 से 10
**उत्तर: B**
**व्याख्या**: `range(1,6)` **1, 2, 3, 4, 5** generate करता है, **end point 6 शामिल नहीं**.

**9. math module import करने और उसके function उपयोग करने की सही विधि क्या है?**
A. `import math` और फिर `math.sqrt(16)`  B. `use math`  C. `include math`  D. `with math:`
**उत्तर: A**
**व्याख्या**: **`import math`** module import करता है, `math.sqrt()` द्वारा call; `from math import sqrt` भी उपयोग होता है.

**10. Python में exception processing की संरचना क्या है?**
A. try-catch  B. try-except-finally  C. try-finally  D. catch-finally
**उत्तर: B**
**व्याख्या**: Python **try-except-finally** द्वारा exception processing करता है (ध्यान दें: Java में catch है, Python में except है).

**11. Python में फ़ाइल reading के लिए अनुशंसित विधि क्या है?**
A. मैन्युअल fclose  B. with open statement  C. read all command  D. open only
**उत्तर: B**
**व्याख्या**: **`with open(...)`** स्वचालित रूप से फ़ाइल बंद करता है, उपयोग अनुशंसित, बंद करना भूलने से बचता है.

**12. निम्नलिखित में Python built-in module कौनसा नहीं है?**
A. math  B. random  C. datetime  D. stringx
**उत्तर: D**
**व्याख्या**: **math, random, datetime** सभी built-in modules हैं, stringx नहीं.

---

## 📝 theory/short answer questions

**Q1. Python की विशेषताएँ क्या हैं? इसके अनुप्रयोग क्षेत्र कौन-से हैं?**
**उत्तर**: विशेषताएँ: high-level, syntax संक्षिप्त, easy to learn, interpreted, cross-platform, standard library समृद्ध. अनुप्रयोग: console program, GUI program, web programming, data analysis, artificial intelligence/machine learning, automation scripts.
**व्याख्या**: विशेषताएँ और अनुप्रयोग क्षेत्र separately सूची दें.

**Q2. Python में list और tuple में क्या अंतर है?**
**उत्तर**: **list** `[]` द्वारा, **mutable**, addition/removal/modification possible; **tuple** `()` द्वारा, **immutable**, creation के बाद संशोधन नहीं. list उन data के लिए उपयुक्त जहाँ बदलाव आवश्यक हो, tuple उन data के लिए जहाँ data स्थिर हो.
**व्याख्या**: symbol, mutability, उपयोग के संदर्भ की तुलना.

**Q3. एक Python function बनाएँ जो दो संख्याएँ ले और उनका योग return करे; साथ ही lambda द्वारा square बनाने वाला function लिखें.**
**उत्तर**:
```python
def add(a, b):
    return a + b

square = lambda x: x * x
```
**व्याख्या**: def द्वारा function definition, lambda द्वारा anonymous function, दो विधियाँ दोनों आनी चाहिए.

**Q4. Python programme लिखें जो for loop द्वारा 1 से 5 तक की संख्याएँ output करे.**
**उत्तर**:
```python
for i in range(1, 6):
    print(i)
```
**व्याख्या**: ध्यान दें range(1,6) end point 6 शामिल नहीं करता, ठीक 1 से 5 output करता है.

**Q5. Python में फ़ाइल reading और writing की विधियाँ संक्षेप में लिखें.**
**उत्तर**:
```python
# writing
with open("data.txt", "w", encoding="utf-8") as f:
    f.write("यह लिखा गया content है\n")

# reading
with open("data.txt", "r", encoding="utf-8") as f:
    print(f.read())
```
**व्याख्या**: with open स्वचालित रूप से फ़ाइल प्रबंधित करता है, "w" writing, "r" reading, encoding specified के लिएgarbled text से बचाव.

**Q6. Python कितने प्रकार से module import करता है? उदाहरण सहित समझाएँ.**
**उत्तर**:
1. `import math` — पूरा module import, `math.sqrt()` द्वारा call
2. `from math import pi` — विशिष्ट सामग्री import, सीधे `pi` उपयोग
3. `import math as m` — alias (अलॉन), `m.sqrt()` द्वारा call
**व्याख्या**: तीन import विधियाँ सभी आनी चाहिए, अनिवार्य प्रश्न है.

**Q7. Python exception processing क्या है? संरचना लिखें.**
**उत्तर**: exception processingprogram execution time error को catch और processing की mechanism है. संरचना:
```python
try:
    # error हो सकने वाला code
except ZeroDivisionError as e:
    # अवरोध processing
finally:
    # अवरोध की परवाह बिना ज़रूर execute
```
**व्याख्या**: try में error हो सकने वाला code, except avrodh catch processing, finally ज़रूर execute.

---

## 💡 पुनरावृत्ति सूचना
गलत प्रश्न के लिए `02_notes/module7_python.md` के संबंधित section में जाकर पुनः पढ़ें.
