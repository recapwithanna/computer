#त्वरित पुनरावृत्ति notes — CITS Computer Software Applications (हिंदी)

> अंतिम परीक्षा के अंतिम round के लिए। 7 modules + soft skills के मुख्य अनिवार्य बिंदुओं को burada संक्षेप में रखा गया है.

---

## 🔷 MODUL 1 — Network Architecture (नेटवर्क आर्कीटेक्चर)

- **OSI 7परत** (नीचे से ऊपर): physical, data link, network, transport, session, presentation, applicationपरत
- **TCP/IP 4परत**: network access, internet, transport, applicationपरत
- **TCP**: विश्वसनीय, connection-oriented; **UDP**: connectionless, तेज़
- **HTTP** plain text, **HTTPS** encrypted
- **IPv4=32 bit**, **IPv6=128 bit**
- **Router=परत 3 (network), IP द्वारा; Switch=परत 2 (data link), MAC द्वारा**
- **DNS** domain name resolution; **DHCP** स्वचालित IPallocation
- **Firewall**: नेटवर्क traffic की निगरानी और नियंत्रण, rules अनुसार allow/block

---

## 🔷 MODUL 2 — Database Concepts (डेटाबेस)

- **डेटाबेस** = आपस में जुड़े data का संग्रह (टेबल, वी्यू, रिपोर्ट द्वारा व्यवस्थित)
- **DBMS** = डेटाबेस प्रबंधन सिस्टम सॉफ्टवेयर; **RDBMS** = रिलेशनल (टेबल + टेबलों के बीच संबंध)
- **SQL चार वर्ग**: DDL (CREATE/ALTER/DROP), DML (INSERT/UPDATE/DELETE/SELECT), DCL (GRANT/REVOKE), TCL (COMMIT/ROLLBACK)
- **primary key**: रिकॉर्ड को समान रूप से पहचानना, दोहर नहीं, खाली नहीं; **foreign key**: दूसरे टेबल का primary key refere, संबंध बनाना
- **टेबलों के बीच संबंध**: एक-से-एक, एक-से-कई, कई-से-कई
- **MySQL** = open-source relational डेटाबेस

---

## 🔷 MODUL 3 — JavaScript

- JS = **lightweight, weakly-typed, single-threaded** वेब scripting language
- **तीन include तरीक़े**: आंतरिक `<script>`, बाहरी `src`, inline event `onclick`
- **var** (अनुशंसित नहीं) / **let** (पुनः assign) / **const** (constant, पुनः assign नहीं)
- **`===`** strict equality (value + प्रकार); `==` केवल value
- **break** लूप से बाहर; **continue** इस बार को छोड़ता
- switch में **break** जोड़ें
- function: `function` द्वारा define, `(x) => x*x` arrow function
- **DOM**: elements प्राप्त/संशोधित + events (onclick/onload) → interactivity
- built-in objects: Array, Date, Math

---

## 🔷 MODUL 4 — PHP

- PHP = **Hyper Text Pre Processor**, **server-side script**, Rasmus Lerdorf, **1994**
- code **`<?php ?>`** में, variables **`$`** से, **echo** output, **.** concatenation
- **GET**: URL पर, असुरक्षित, length limitation, `$_GET`; **POST**: request body, सुरक्षित, `$_POST`
- फ़ाइल operations: **fopen, fwrite, fread, fclose, unlink**; modes r/w/a
- MySQL connection: **mysqli_connect**
- **Cookie client पर, Session server पर**; Session अधिक सुरक्षित

---

## 🔷 MODUL 5 — Advanced Excel

- formula **`=`** से
- **SUM/AVERAGE/MAX/MIN/COUNT**
- **IF** condition अनुसार; **AND** सभी true हों तो, **OR** कोई एक true हो तो; **IFERROR** error पर निर्दिष्ट value
- **VLOOKUP**: `=VLOOKUP(search_value, range, column, FALSE)`, FALSE exact match
- **data pivot table**: त्वरित total/analysis, formula की आवश्यकता नहीं
- charts: column (तुलना), line (trend), pie (percentage)
- **Review → Protect Sheet**, password set
- **macro** = operations automation record; **VBA** = macro language; **Alt+F11** VBE
- **Power Query** data प्राप्त/रूपांतरण; **Power BI** visualization

---

## 🔷 MODUL 6 — OOP & Java

- **OOP चार विशेषताएँ: encapsulation, inheritance, polymorphism, abstraction**
- **class** = template, **object** = instance, `new` द्वारा creation
- **JDK = JRE + development tools**, **JRE = JVM + libraries**
- **constructor**: class के समान नाम, return type नहीं, स्वचालित call
- **overloading**: एक ही class, name समान, parameter अलग; **overriding**: subclass parent method override
- **inheritance extends**, **interface implements**; **super** parent, **this** वर्तमान object
- **try-catch-finally**: catch processing, finally ज़रूर execute
- **abstract class abstract**, **interface interface**; abstract class single inheritance, interface multiple implementation
- **AWT** = GUI toolkit: Frame, Button, Label, TextField

---

## 🔷 MODUL 7 — Python

- Python = Guido van Rossum, **1991**, high-level, interpreted, cross-platform
- **indentation** द्वारा code block (बड़े पाइप नहीं)
- **def** function define; **lambda** anonymous: `lambda x: x*x`
- **list [] mutable, tuple () immutable, dict {} key-value, set {} duplicates remove**
- `range(1,6)` → 1 से 5 (**end शामिल नहीं**)
- `with open(...)` स्वचालित बंद, अनुशंसित
- import: `import m` / `from m import x` / `import m as n`
- exception: **try-except-finally** (Python में except, Java में catch)

---

## 🔷 Soft Skills (सॉफ्ट कौशल)

- **संचार-कौशल**: वेक्ट + अवक्त (आँख-संपर्क, आकृति-भाषा) + श्रवण
- **स्व-प्रबंधन और व्यक्तित्व-विकास**: समय-प्रबंधन, भावना-प्रबंधन, दायित्व
- **इन्टरव्यू-तकनीक, समूह-चर्चा, तार्किक-तर्क**
- **उद्यम-कौशल**: लागत, budget, बाजार
- **ऊर्जा और पर्यावरण**: ऊर्जा-संवर्धन, environmental, green skills

---

## ⚡ अंतिम round की self-test सूची (जो मूँह से निकल जायेगा, वही safe है)

1. OSI कितनीपरत? TCP/IP कितनीपरत?
2. Router और Switch प्रत्येक किसपरत पर हैं?
3. DBMS और RDBMS में अंतर? SQL के चार वर्ग?
4. JS के तीन include तरीक़े? let और const में अंतर?
5. PHP variable प्रारम्भिक symbol? GET और POST में अंतर? Cookie और Session में अंतर?
6. VLOOKUP के चार parameter? data pivot table का उपयोग?
7. OOP चार विशेषताएँ? JDK/JRE/JVM संबंध? overloading vs overriding?
8. abstract class और interface में अंतर?
9. Python के चार data structures और symbols? range end शामिल है या नहीं?
10. प्रत्येक भाषा में exception processing keywords? (Java/PHP/JS: try-catch-finally, Python: try-except-finally)

> यदि सब उत्तर मिलते हैं, तो परीक्षा सुरक्षित है! कोई याद नहीं आ रहा, तो संबंधित notes module में जाकर पुनः पढ़ें.
