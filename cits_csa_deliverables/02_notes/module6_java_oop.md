# MODUL 6 — Object Oriented Programming & Java Language (OOP और Java) — विस्तृत notes (हिंदी)

> आधिकारिक पाठ्यपुस्तक (Trade Theory) के lessons 78-119 का हिंदी में विस्तार से व्याख्यान।
> यह module 6 lessons में है: OOP और Java मूल, flow control, class/overloading/inheritance, multithreading और exception, abstract class और interface, AWT।
> सीखने के उद्देश्य: Java के माध्यम से OOP concepts implement करना, Java components को पहचानना, Java (AWT, Applet) से dynamic web pages designing करना।

---

## 6.1 object-oriented programming (OOP) मूल (lessons 78-84)

### OOP क्या है?
**Object-Oriented Programming (OOP)** एक programming paradigm है, जिसमें programmed में हर चीज को **object (ऑब्जेक्ट)** के रूप में दर्शाया जाता है। यह **inheritance, data binding, polymorphism** जैसे concepts प्रदान करता है।

### OOP vs procedural programming:
- **procedural programming**: **function/procedure** के केंद्र में, steps के अनुसार execution
- **object-oriented programming**: **object** के केंद्र में, object data और behavior contain करते हैं

### OOP के लाभ:
- तेज़ और आसान execution
- programmed की संरचना स्पष्ट
- code **reusable** (inheritance)
- आसानी से maintain और extend
- वास्तविक समस्याओं के प्रति अधिक अनुकूल

### OOP की चार मूल विशेषताएँ (अनिवार्य):
1. **Encapsulation (एकीकृत)**: data और data operations methods को एक साथ bind करना, आंतरिक details को hide करना, आवश्यक interface ही expose करना (private/protected access control)
2. **Inheritance (उत्तराधिकार)**: एक class (subclass/derived) दूसरा class (superclass/base) से properties और methods प्राप्त कर सकता है, code reuse ( `extends` )
3. **Polymorphism (बहु-रूपता)**: एक ही operation को अलग-अलग objects पर लागू करने पर अलग-अलग परिणाम (method overriding, method overloading)
4. **Abstraction (अमूर्तता)**: आवश्यक विशेषताओं पर ध्यान देना, details को ignor करना (abstract class और interface द्वारा)

### class और object:
- **class (क्लास)**: object का **blueprint/template**, properties और methods को परिभाषित करता है
- **object (ऑब्जेक्ट)**: class का **instance**, वास्तव में मौजूद unit

```java
class Student {          // class: template
    int roll;            // property
    String name;
    void display() {     // method
        System.out.println(name + " - " + roll);
    }
}

// object creation
Student s = new Student();   // new keyword object create करता है
s.name = "Ram";
s.roll = 101;
s.display();
```

### Java language components:
- **JDK (Java Development Kit)**: development toolkit, compiler, JRE, development tools contain
- **JRE (Java Runtime Environment)**: runtime environment, JVM और core libraries contain
- **JVM (Java Virtual Machine)**: Java virtual machine, bytecode को machine code में परिवर्तित करके execution करता है

> **JDK = JRE + development tools (compilerआदि)**; **JRE = JVM + core libraries**

---

## 6.2 Java program flow control (lessons 85-93)

### conditional statements:
```java
int marks = 85;
if (marks >= 90) {
    System.out.println("उत्कृष्ट");
} else if (marks >= 80) {
    System.out.println("उत्तम");
} else {
    System.out.println("प्रयास करें");
}
```

### loop statements:
```java
// for
for (int i = 1; i <= 5; i++) {
    System.out.println(i);
}

// while
int i = 1;
while (i <= 5) {
    System.out.println(i);
    i++;
}

// do-while (एक बार कम से कम execute होता है)
do {
    System.out.println(i);
} while (i <= 5);
```

### break और continue:
- **break**: लूप से बाहर निकलना
- **continue**: इस बार को छोड़कर अगली बार continued

---

## 6.3 class, overloading और inheritance (lessons 94-100)

### constructor (कंस्रक्टर)
- class के समान नाम वाला, **कोई return type नहीं** वाला method
- object creation पर **स्वचालित रूप से call** होता है
- parameter भी contain कर सकता है

```java
class Student {
    String name;
    Student(String n) {   // constructor
        name = n;
    }
}
Student s = new Student("Ram");
```

### method overloading (ओवरलोडिंग)
**method overloading**: **एक ही class** में, method name **समान**, परंतु **parameter list अलग** (parameter की संख्या, प्रकार, क्रम अलग)। return type समान या अलग दोनों हो सकता है।

```java
class Calc {
    int add(int a, int b) { return a + b; }
    double add(double a, double b) { return a + b; }   // overloading
    int add(int a, int b, int c) { return a + b + c; } // overloading
}
```
> overloading में call का decision **compile time** पर होता है (compile-time polymorphism)।

### inheritance (उत्तराधिकार)
**inheritance**: एक class (subclass/derived) दूसरे class (superclass/base) से properties और methods प्राप्त करता है, code reuse होता है। **`extends`** keyword का उपयोग होता है।

```java
class Animal {
    void eat() { System.out.println("खाना खाता है"); }
}
class Dog extends Animal {   // Dog Animal से inherited करता है
    void bark() { System.out.println("भौंकता है"); }
}
// Dog objectदोनों bark और eat (inherited) कर सकता है
```

### super keyword:
- parent class के constructor और methods तक access करने के लिए
- `super()` parent constructor call करता है

### method overriding (ओवरराइटिंग)
subclass parent class में **equal signature** method को redefine करता है। **`@Override`** annotation द्वारा दर्शाया जाता है।

> **overloading vs overriding**:
- overloading: समान class में, method name समान, parameter अलग; compile-time polymorphism
- overriding: subclass में, method name और parameter दोनों समान, parent method को override; run-time polymorphism

---

## 6.4 multithreading और exception handling (lessons 101-108)

### multithreading (बहु-थ्रेडिंग)
**multithreading**: एक programmed एक साथ कई threads का execution, programmed efficiency और response speed को बढ़ाता है।

- **thread (थ्रेड)**: programmed execution का न्यूनतम unit
- Java **Thread class** या **Runnable interface** द्वारा thread creation करता है

```java
class MyThread extends Thread {
    public void run() {
        System.out.println("थ्रेड चल रहा है");
    }
}
MyThread t = new MyThread();
t.start();   // thread start
```

### exception handling (अवरोध प्रबंधन) — महत्वपूर्ण
**exception (अवरोध)** programmed execution time error condition है (जैसे division zero, फ़ाइल नहीं है)।

**try-catch-finally structure:**
```java
try {
    int x = 10 / 0;     // exception throw करेगा
} catch (ArithmeticException e) {
    System.out.println("अवरोध कैच हुआ: " + e);
} finally {
    System.out.println("अवरोध की परवाह नहीं यह ज़रूर चलता");
}
```

- **try**: error हो सकने वाला code
- **catch**: exception को catch और processing
- **finally**: अवरोध की परवाह नहीं ज़रूर execute होता है (resources release के लिए प्रचलित)
- **throw**: सक्रिय रूप से exception throw करना

### exception types:
- **checked exception**: compile time checked, processing अनिवार्य (जैसे IOException)
- **unchecked exception**: runtime exception, जैसे ArithmeticException, NullPointerException

---

## 6.5 abstract class और interface (lessons 109-115)

### abstract class (अमूर्त class)
- **`abstract`** keyword द्वारा declared
- **instantiate नहीं किया जा सकता** (सीधा object creation नहीं), केवल parent class मेंकर inherited किया जाता है
- abstract methods (केवल declaration, implementation नहीं) और सामान्य methods दोनो contain कर सकता है

```java
abstract class Shape {
    abstract double area();   // abstract method, केवल declaration
}
class Circle extends Shape {
    double r;
    Circle(double r) { this.r = r; }
    double area() { return 3.14 * r * r; }   // abstract method implement
}
```

### interface (इंटरफ़ेस)
- **`interface`** keyword द्वारा declared
- **पूरी तरह अमूर्त** class, methods के group का specification परिभाषित करता है
- interface को implement करने के लिए **`implements`** keyword
- interface में methods default abstract होते हैं (Java 8 के बाद default methods भी हो सकते हैं)

```java
interface Drawable {
    void draw();   // interface में method
}
class Rectangle implements Drawable {
    public void draw() { System.out.println("चौक बनाना"); }
}
```

### abstract class vs interface (अनिवार्य):

| तुलना | abstract class | interface |
|---|---|---|
| keyword | abstract | interface |
| inheritance keyword | extends (एक उत्तराधिकार) | implements (कई implementation) |
| member variables | विभिन्न प्रकार के हो सकते हैं | default public static final (constant) |
| methods | abstract और concrete methods दोनो | मुख्य रूप से abstract methods (default methods भी) |
| instantiate | नहीं | नहीं |
| multiple inheritance | support नहीं (single inheritance) | support (multiple implementation) |

---

## 6.6 Abstract Windowing Toolkit (AWT) (lessons 116-119)

**AWT (Abstract Windowing Toolkit)** Java का GUI (graphic user interface) toolkit है, window, button, textbox जैसे interface components बनाने के लिए, **dynamic web pages/graphic interfaces** designing के लिए।

### प्रचलित components:
- **Frame (विंडो)**: top-level window
- **Button (बटन)**
- **Label (लेबल)**
- **TextField (टेक्स्ट बॉक्स)**
- **TextArea (टेक्स्ट एरिया)**
- **Checkbox, Choice** आदि

### layout managers (लेआउट प्रबंधक):
components को container में arrangement controls करते हैं:
- **FlowLayout**: flow के अनुसार arrangement (default)
- **GridLayout**: grid arrangement
- **BorderLayout**: border arrangement

### Applet:
- web page में embedded Javaछोटा प्रोग्राम (अब कम उपयोग होता है, परंतु पाठ्यक्रम में अपेक्षित)
- web page में `<applet>` या `<object>` tag द्वारा embedded

```java
import java.awt.*;
public class MyFrame extends Frame {
    public MyFrame() {
        setTitle("मेरे पहला विंडो");
        setSize(300, 200);
        add(new Button("क्लिक करें"));
        setVisible(true);
    }
    public static void main(String[] args) {
        new MyFrame();
    }
}
```

---

## 📌 इस module के अनिवार्य बिंदु

1. OOP की चार विशेषताएँ: **encapsulation, inheritance, polymorphism, abstraction**।
2. **class** template है, **object** instance है; `new` द्वारा object creation।
3. **JDK** = JRE + development tools; **JRE** = JVM + libraries।
4. **constructor** class के समान नाम वाला, return type नहीं, object creation पर स्वचालित call।
5. **overloading**: समान class में method name समान, parameter अलग; **overriding**: subclass parent method को override।
6. उत्तराधिकार के लिए `extends`, interface implementation के लिए `implements`।
7. **try-catch-finally**: catch exception processing, finallyज़रूर execute।
8. **abstract class** `abstract`, **interface** `interface`; interface multiple implementation support करता है।
9. **AWT** Java का GUI toolkit, components: Frame, Button, Label आदि।

---

## 🎯 इस module का अभ्यास (03_question_practice/module6_questions.md में देखें)
