# MODUL 3 — Introduction to JavaScript (JavaScript का परिचय) — विस्तृत notes (हिंदी)

> आधिकारिक पाठ्यपुस्तक (Trade Theory) के lessons 37-46 का हिंदी में विस्तार से व्याख्यान।
> सीखने के उद्देश्य: JS methods का उपयोग करके साफ़, maintainable code लिखना, JS से वेब पेज बनाना, interactive features बनाना।

---

## 3.1 JavaScript क्या है? (What is JavaScript?)

**JavaScript (JS)** एक **lightweight, cross-platform, single-threaded, interpreter-based programming language** है, जिसे **वेब पेज की scripting language** कहा जाता है। यह मुख्य रूप से वेब विकास के लिए उपयोग की जाती है और कई non-browser environments में भी इसका उपयोग होता है।

### JavaScript की प्रमुख विशेषताएँ:
- **weakly/dynamically typed (नरम-प्रकार/सामयिक प्रकार)**: variable का प्रकार execution time पर आअt चला है, पूर्व-परिभाषा की आवश्यकता नहीं
- **client-side और server-side विकास दोनों के लिए उपयुक्त** (जैसे Node.js)
- **imperative और declarative**, दोनों प्रकार की भाषा है
- built-in standard library objects: **Array, Date, Math** आदि
- **single-threaded**: एक समय में केवल एक कार्य

> 💡 ध्यान दें: Java और JavaScript ** दो अलग-अलग भाषाएँ** हैं, केवल नाम ना है।

---

## 3.2 HTML में JavaScript include करने के तीन तरीके

**तरीका 1: आंतरिक script (Internal Script)**
HTML फ़ाइल में सीधे `<script>` tag के अंदर लिखना:
```html
<script>
  document.write("Hello JavaScript");
</script>
```

**तरीका 2: बाहरी script (External Script)**
JS को अलग `.js` फ़ाइल में लिखकर `src` attribute से refer करना (recommended, reuse और maintainable):
```html
<script src="myscript.js"></script>
```

**तरीका 3: inline event script (अन्तःकार्य script)**
HTML event attribute में सीधे लिखना:
```html
<button onclick="alert('Hello')">Click Me</button>
```

---

## 3.3 variables और data types

### variable erklarने के तीन तरीके:
- **var**: पुराना तरीका, variable hoisting है, function-level scope है (new code में अनुशंसित नहीं)
- **let**: block-level scope, पुनः value assign की जा सकती है (अनुशंसित)
- **const**: block-level scope, **constant (स्थिर)**, declaration के बाद पुनः assign नहीं की जा सकती (स्थिर value के लिए अनुशंसित)

```javascript
let name = "Ram";      // variable, संशोधित हो सकता है
const age = 20;        // constant, संशोधित नहीं हो सकता
name = "Sita";         // वैध
age = 25;              // error! const में पुनः assign नहीं
```

### मूल data types:
- **Number (संख्या)**: integers और floating-point, जैसे `10`, `3.14`
- **String (शब्दकोश)**: quotes के अंदर text, जैसे `"Hello"`
- **Boolean (boolean)**: `true` या `false`
- **Null (शून्य)**: "no value" दर्शाता है
- **Undefined (अपरिभाषित)**: variable declared लेकिन value नहीं
- **Object (object)**: जटिल data संरचना

---

## 3.4 operators और expressions

| प्रकार | operators | विवरण |
|---|---|---|
| गणितीय (arithmetic) | `+` `-` `*` `/` `%` | addition, subtraction, multiplication, division, modulus |
| तुलना (comparison) | `>` `<` `>=` `<=` `==` `!=` `===` `!==` | तुलना; `===` strict equality (value और प्रकार दोनों समान) |
| तार्किक (logical) | `&&` (और) `\|\|` (या) `!` (नहीं) | logical judgments |
| assignment | `=` `+=` `-=` `*=` `/=` | assignment |

```javascript
let x = 10;
x += 5;   // x = x + 5 के समान, परिणाम 15
```

---

## 3.5 conditional statements

### if / else if / else
```javascript
let marks = 85;
if (marks >= 90) {
  console.log("उत्कृष्ट");
} else if (marks >= 80) {
  console.log("उत्तम");
} else {
  console.log("प्रयास करें");
}
```

### switch
```javascript
let day = 3;
switch (day) {
  case 1: console.log("सोमवार"); break;
  case 2: console.log("मंगलवार"); break;
  default: console.log("अन्य");
}
```
> ध्यान: प्रत्येक case के बाद `break` जोड़ें, अन्यwise यह अगले case में प्रवेश कर जाएगा (fall-through)।

---

## 3.6 loop statements

**for loop:**
```javascript
for (let i = 1; i <= 5; i++) {
  console.log(i);
}
```

**while loop:**
```javascript
let i = 1;
while (i <= 5) {
  console.log(i);
  i++;
}
```

**do-while loop** (कम से कम एक बार execute होता है):
```javascript
let i = 6;
do {
  console.log(i);
} while (i <= 5);
```

**break और continue:**
- `break`: लूप से तुरंत **बाहर निकलना**
- `continue`: इस बार को **छोड़कर** अगली बार continued

---

## 3.7 functions (फंक्शन)

**function** विशेष कार्य करने वाला code block है, जिसे बार-बार call किया जा सकता है।

```javascript
// parameter और return value के साथ
function add(a, b) {
  return a + b;
}
let result = add(5, 3);   // 8

// arrow function (संक्षिप्त ढंग)
const square = (x) => x * x;
console.log(square(4));   // 16
```

**function के अवयव**: function का नाम, parameter (input), return value (output), function body

---

## 3.8 arrays और objects

### array (अराय)
```javascript
let colors = ["लाल", "हरा", "नीला"];
colors.length;      // array length 3
colors[0];          // पहला तत्व "लाल"
colors.push("पीला");  // अंत में जोड़ना
colors.pop();       // अंत से हटाना
```

### object (ऑब्जेक्ट)
```javascript
let student = {
  name: "Ram",
  age: 20,
  marks: 85
};
console.log(student.name);      // "Ram"
console.log(student["marks"]);  // 85
```

### built-in objects:
- **Array**: array operations
- **Date**: date and time
- **Math**: math functions and constants (जैसे Math.random(), Math.max(), Math.PI)

---

## 3.9 DOM operations और events (interactive features का मूल)

**DOM (Document Object Model)** HTML का programming interface है, JS DOM के माध्यम से वेब पेज के elements कोसंचालन करती है।

```javascript
// elements प्राप्त करना
let btn = document.getElementById("mybtn");
let para = document.getElementById("msg");

// content संशोधित करना (interactivity)
btn.onclick = function () {
  para.innerHTML = "आपने बटन पर क्लिक किया!";
};
```

### प्रचलित events:
- **onclick**: mouse click पर trigger
- **onload**: page loaded होने पर trigger
- **onchange**: content changed होने पर trigger
- **onmouseover / onmouseout**: mouse पर आने/जाने पर trigger

**इस प्रकार JS page पर interactivity लाती है**: उपयोगकर्ता बटन पर क्लिक करता है तो page तुरंत respond करता है, पूरी page re-load की आवश्यकता नहीं होती।

---

## 📌 इस module के अनिवार्य बिंदु

1. JS एक **lightweight, weakly-typed, single-threaded** वेब scripting language है।
2. JS include के **तीन तरीके**: आंतरिक script, बाहरी script, inline event।
3. **let** पुनः assign हो सकता है, **const** स्थिर है; **var** अनुशंसित नहीं।
4. `===` **strict equality** (value और प्रकार दोनों); `==` केवल value।
5. switch में **break** जोड़ें।
6. `break` लूप से बाहर, `continue` इस बार को छोड़ता है।
7. function में parameter और return value होते हैं; arrow function `(x) => x*x`।
8. DOM operations से JS **page interactivity** लाती है; प्रचलित events: onclick, onload।

---

## 🎯 इस module का अभ्यास (03_question_practice/module3_questions.md में देखें)
