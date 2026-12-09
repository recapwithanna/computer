# प्रश्न-समाधानय — MODUL 3: Introduction to JavaScript (JavaScript का परिचय)

> आधिकारिक question bank के question pattern के अनुसाररचित: MCQ + theory questions, उत्तर और हिंदी में व्याख्या के साथ।

## 📝 multiple choice questions (MCQ)

**1. JavaScript एक किस प्रकार की भाषा है?**
A. compiled, strong-typed  B. lightweight, weakly-typed (dynamic)  C. केवल server के लिए  D. Java से समान
**उत्तर: B**
**व्याख्या**: JavaScript एक **lightweight, weakly-typed (dynamic)** scripting language है, प्रकार execution time पर निर्धारित होता है.

**2. HTML में बाहरी JS फ़ाइल शामिल करने के लिए कौनसा attribute उपयोग होता है?**
A. href  B. src  C. link  D. url
**उत्तर: B**
**व्याख्या**: बाहरी script के लिए `<script src="xxx.js"></script>`, **src** फ़ाइल path निर्धारित करता है।

**3. जिस constant पर पुनः assignment नहीं की जा सकती, उसे declare करने के लिए क्या उपयोग होता है?**
A. var  B. let  C. const  D. static
**उत्तर: C**
**व्याख्या**: **const** constant declare करता है, assignment के बाद संशोधित नहीं होता; **let** variable संशोधित हो सकता है.

**4. strict equality (value और प्रकार दोनों समान) दर्शाने वाला operator कौनसा है?**
A. ==  B. =  C. ===  D. !==
**उत्तर: C**
**व्याख्या**: `===` value और प्रकार **दोनों** समान होने पर true देता है; `==` केवल value की तुलना करता है (type conversion करता है)।

**5. लूप से तुरंत बाहर निकलने के लिए कौनसा keyword उपयोग होता है?**
A. continue  B. break  C. return  D. exit
**उत्तर: B**
**व्याख्या**: **break** लूप से तुरंत बाहर निकलता है; **continue** केवल इस बार को छोड़ता है।

**6. switch statement में fall-through (अगले case में प्रवेश) से बचने के लिए क्या उपयोग होता है?**
A. return  B. break  C. continue  D. exit
**उत्तर: B**
**व्याख्या**: switch के प्रत्येक case के बाद **break** जोड़ें, अन्यथा यह अगले case में प्रवेश करेगा।

**7. webpage पर content output करने की JS statement क्या है?**
A. print()  B. echo  C. document.write()  D. printf()
**उत्तर: C**
**व्याख्या**: **document.write()** JS द्वारा webpage पर content output करता है; echo PHP का है।

**8. पेज पर id "btn" वाला element प्राप्त करने के लिए क्या उपयोग होता है?**
A. document.getElementById("btn")  B. document.getElementsByName("btn")
C. document.querySelectorAll("btn")  D. document.body
**उत्तर: A**
**व्याख्या**: **getElementById** id के आधार पर एक element प्राप्त करता है, सबसे प्रचलित DOM प्राप्त करना विधि है.

**9. बटन पर mouse click पर trigger होने वाला event कौनसा है?**
A. onload  B. onclick  C. onchange  D. onmouseover
**उत्तर: B**
**व्याख्या**: **onclick** mouse click पर trigger होता है; onload पेज loaded होने पर, onchange content changed होने पर, onmouseover mouse पर आने पर।

**10. निम्नलिखित में JS built-in object कौनसा है?**
A. Math  B. String  C. Array  D. सभी ऊपर दिए गए
**उत्तर: D**
**व्याख्या**: Array, Date, Math सभी JS standard library objects हैं.

---

## 📝 theory/short answer questions

**Q1. JavaScript की मुख्य विशेषताएँ क्या हैं?**
**उत्तर**: lightweight, cross-platform, single-threaded, interpreter-based; weakly/dynamically typed; client-side और server-side विकास दोनों के लिए उपयुक्त; built-in standard library objects (Array, Date, Math).
**व्याख्या**: विशेषताएँ रेखांकित करें।

**Q2. HTML में JavaScript शामिल करने के तीन तरीके कौन-से हैं? प्रत्येक का उदाहरण दें।**
**उत्तर**:
1. **आंतरिक script**: `<script> document.write("Hello"); </script>`
2. **बाहरी script**: `<script src="myscript.js"></script>`
3. **inline event**: `<button onclick="alert('Hi')">क्लिक</button>`
**व्याख्या**: तीन तरीके सभी लिखना आना चाहिए, बाहरी script का src attribute ध्यान दें।

**Q3. var, let, const के बीच क्या अंतर है?**
**उत्तर**: **var** पुराना तरीका, function-level scope, variable hoisting, अनुशंसित नहीं; **let** block-level scope, पुनः assignment possible; **const** block-level scope, constant, declaration के बाद पुनः assignment नहीं.
**व्याख्या**: scope और पुनः assignment की क्षमता के अंतर पर ध्यान दें.

**Q4. एक JS programme लिखें: variable score की value देखते हुए, यदि ≥90 तो "उत्कृष्ट", ≥80 तो "उत्तम", अन्यथा "प्रयास करें" output करें।**
**उत्तर**:
```javascript
let score = 85;
if (score >= 90) {
    console.log("उत्कृष्ट");
} else if (score >= 80) {
    console.log("उत्तम");
} else {
    console.log("प्रयास करें");
}
```
**व्याख्या**: if-else if-else की संरचना और conditions के सीमा-बिंदु ध्यान दें.

**Q5. DOM क्या है? JavaScript DOM के माध्यम से page interactivity कैसे लाती है?**
**उत्तर**: **DOM (Document Object Model)** HTML का programming interface है। JS DOM के माध्यम से elements को **प्राप्त और संशोधित** करती है, और **events** (जैसे onclick) के साथ interactivity लाती है — उपयोगकर्ता के कार्य पर page तुरंत respond करता है, पूरी page re-load की आवश्यकता नहीं होती।
**व्याख्या**: key words — "HTML programming interface", "elements प्राप्त/संशोधित", "event response".

**Q6. JS function बनाएँ जो दो parameters ले और उनका योग return करे; serta arrow function से square बनाने वाला function लिखें।**
**उत्तर**:
```javascript
function add(a, b) {
    return a + b;
}
const square = (x) => x * x;
```
**व्याख्या**: सामान्य function function द्वारा defined, arrow function `(x) => expression` संक्षिप्तचक्र पर।

**Q7. break और continue में क्या अंतर है?**
**उत्तर**: **break** लूप से **पूरी तरह बाहर** निकलता है, शेष लूप नहीं चलता; **continue** इस **बार** को छोड़कर सीधे अगली बार continued जाता है.
**व्याख्या**: "पूरी तरह बाहर निकलना" और "इस बार को छोड़ना" का अंतर।

---

## 💡 पुनरावृत्ति सूचना
गलत प्रश्न के लिए `02_notes/module3_javascript.md` के संबंधित section में जाकर पुनः पढ़ें।
