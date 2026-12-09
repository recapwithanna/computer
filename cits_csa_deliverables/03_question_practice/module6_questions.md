# प्रश्न-समाधानय — MODUL 6: OOP & Java (object-oriented programming और Java)

> आधिकारिक question bank के question pattern के अनुसाररचित: MCQ + theory questions, उत्तर और हिंदी में व्याख्या के साथ.

## 📝 multiple choice questions (MCQ)

**1. object-oriented programming की चार मूल विशेषताओं मेंनीचे दिए में से कौनसी शामिल नहीं है?**
A. encapsulation  B. inheritance  C. polymorphism  D. compilation
**उत्तर: D**
**व्याख्या**: OOP की चार मूल विशेषताएँ **encapsulation, inheritance, polymorphism, abstraction** हैं, "compilation" OOP विशेषता नहीं।

**2. Java में object creation के लिए कौनसा keyword उपयोग होता है?**
A. class  B. new  C. int  D. extends
**उत्तर: B**
**व्याख्या**: object creation **`new`** द्वारा, जैसे `Student s = new Student();`।

**3. निम्नलिखित में Java virtual machine कौनसा है?**
A. JDK  B. JRE  C. JVM  D. JAR
**उत्तर: C**
**व्याख्या**: **JVM (Java Virtual Machine)** Java virtual machine है, bytecode को machine code में परिवर्तित करके execution करता है।

**4. JDK, JRE, JVM के बीच संबंध क्या है?**
A. JVM = JDK + JRE  B. JDK = JRE + development tools, JRE = JVM + libraries  C. JRE = JDK + JVM  D. तीनोंअसंबंधित
**उत्तर: B**
**व्याख्या**: **JDK = JRE + development tools**, **JRE = JVM + core libraries**।

**5. class के समान नाम वाला, कोई return type नहीं वाला, object creation पर स्वचालित रूप से call होने वाला method क्या है?**
A. सामान्य method  B. constructor  C. static method  D. abstract method
**उत्तर: B**
**व्याख्या**: **constructor** class के समान नाम वाला, return type नहीं, object creation पर स्वचालित call होता है.

**6. एक ही class में method name समान, parameter list अलग, इसे क्या कहते हैं?**
A. method overriding  B. method overloading  C. method covering  D. method hiding
**उत्तर: B**
**व्याख्या**: **method overloading**: एक ही class में method name समान, parameter अलग (संख्या/प्रकार/क्रम).

**7. subclass parent class से inherited करने के लिए कौनसा keyword है?**
A. implements  B. extends  C. inherits  D. super
**उत्तर: B**
**व्याख्या**: उत्तराधिकार के लिए **`extends`**; interface implementation के लिए **`implements`**।

**8. parent class के constructor और methods तक access करने के लिए कौनसा keyword है?**
A. this  B. super  C. new  D. final
**उत्तर: B**
**व्याख्या**: **super** parent class के constructor और methods तक access करता है; **this** वर्तमान object तक।

**9. try-catch-finally में, अवरोध की परवाह बिना ज़रूर execute होने वाला क्या है?**
A. try  B. catch  C. finally  D. throw
**उत्तर: C**
**व्याख्या**: **finally** अवरोध की परवाह बिना ज़रूर execute होता है, resources release के लिए प्रचलित।

**10. instantiate नहीं किया जा सकने वाली class को declare करने के लिए कौनसा keyword है?**
A. interface  B. abstract  C. static  D. final
**उत्तर: B**
**व्याख्या**: **abstract** abstract class declare करता है, सीधा object creation नहीं, केवल inherited किया जाता है.

**11. interface implement करने के लिए कौनसा keyword है?**
A. extends  B. implements  C. imports  D. uses
**उत्तर: B**
**व्याख्या**: class interface को **`implements`** द्वारा implement करती है, एक class कई interfaces implement कर सकती है.

**12. Java GUI toolkit AWT का पूर्ण नाम क्या है?**
A. Abstract Windowing Toolkit  B. Advanced Window Tool Kit
C. Application Window Toolkit  D. Abstract Widget Toolkit
**उत्तर: A**
**व्याख्या**: **AWT (Abstract Windowing Toolkit)**, graphic interfaces बनाने के लिए।

---

## 📝 theory/short answer questions

**Q1. OOP की चार मूल विशेषताएँ कौन-सी हैं? संक्षेप में समझाएँ।**
**उत्तर**:
- **Encapsulation**: data और methods को bind करना, आंतरिक details को hide करना, access control (privateआदि) द्वारा डेटा को सुरक्षा
- **Inheritance**: subclass parent class से properties और methods प्राप्त करना, code reuse (extends)
- **Polymorphism**: एक ही operation अलग-अलग objects पर अलग-अलग परिणाम (overloading, overriding)
- **Abstraction**: आवश्यक विशेषताओं पर ध्यान, details को ignor (abstract class, interface)
**व्याख्या**: प्रत्येक विशेषता के लिए एक वाक्य, यह high-frequency अनिवार्य प्रश्न है.

**Q2. class और object में क्या अंतर है? उदाहरण दें.**
**उत्तर**: **class** object काआकृती/template है, properties और methods परिभाषित करता है; **object** class काinstance है। जैसे "Student" class है, `Student s = new Student();` द्वारा बना s एक object है.
**व्याख्या**: class "template", object "instance", new द्वारा creation.

**Q3. method overloading और method overriding में क्या अंतर है?**
**उत्तर**: **overloading**: **एक ही class** में, method name समान, **parameter list अलग**, compile-time polymorphism; **overriding**: **subclass** में, method name और **parameter दोनों समान**, parent method override, runtime polymorphism, @Override द्वारा दर्शाया जाता है.
**व्याख्या**: नाम revy वर्ग, parameter की अपेक्षा, polymorphism प्रकार की तुलना।

**Q4. abstract class और interface में क्या अंतर है?**
**उत्तर**: ① declare keyword अलग: abstract / interface; ② abstract class extends single inheritance, interface implements multiple implementation; ③ abstract class में concrete methods और विभिन्न variables हो सकते हैं, interface मुख्य रूप से abstract methods (variables constants होते हैं); ④ दोनों सीधे instantiate नहीं किए जा सकते।
**व्याख्या**: keyword, inheritance/implementation विधि, members, instantiation — चार कोणों से तुलना।

**Q5. try-catch-finally संरचना लिखें और प्रत्येक भाग का कार्य बताएँ।**
**उत्तर**:
```java
try {
    // error हो सकने वाला code
} catch (Exception e) {
    // अवरोध को catch और processing
} finally {
    // अवरोध की परवाह बिना ज़रूर execute
}
```
**try** error हो सकने वाला code, **catch** अवरोध को catch और processing, **finally** ज़रूर execute (जैसे resources release)।
**व्याख्या**: संरचना सही हो, प्रत्येक भाग का कार्य स्पष्ट।

**Q6. Java में multithreading की अवधारणा और thread creation की विधियों को समझाएँ।**
**उत्तर**: **multithreading** एक programmed एक साथ कई threads का execution, efficiency और response speed को बढ़ाता है। creation विधियाँ: ① **Thread class inherited** और run() method override, start() द्वारा start; ② **Runnable interface implement**.
**व्याख्या**: अवधारणा और दो creation विधियों स्पष्ट करें.

**Q7. AWT क्या है? कुछ प्रचलित AWT components का नाम दें.**
**उत्तर**: **AWT (Abstract Windowing Toolkit)** Java का GUI toolkit है, graphic interfaces बनाने के लिए। प्रचलित components: **Frame (विंडो), Button (बटन), Label (लेबल), TextField (टेक्स्ट बॉक्स), TextArea (टेक्स्ट एरिया)**.
**व्याख्या**: परिभाषा + components उदाहरण।

---

## 💡 पुनरावृत्ति सूचना
गलत प्रश्न के लिए `02_notes/module6_java_oop.md` के संबंधित section में जाकर पुनः पढ़ें।
