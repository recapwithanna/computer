# MODUL 2 — Database Concepts (डेटाबेस अवधारणाएँ) — विस्तृत notes (हिंदी)

> आधिकारिक पाठ्यपुस्तक (Trade Theory) के lessons 18-36 का हिंदी में विस्तार से व्याख्यान।
> सीखने के उद्देश्य: डेटाबेस सिस्टम की मूल अवधारणाओं को समझना, MySQL से डेटाबेस फ़ाइलें बनाना और प्रबंधित करना, डेटा को संभालना, संग्रहीत करना और organised करना।

---

## 2.1 डेटाबेस क्या है? (What is a Database?)

**डेटाबेस (Database)** एक **आपस में जुड़े हुए डेटा का संग्रह** है, जिससे डेटा की efficient operations (पुनर्प्राप्ति, इन्सर्ट, deletion) सम्भव होती हैं। यह जानकारी को व्यवस्थित रूप से व्यवस्थित करने का एक साधन है, जो अक्सर **टेबल (tables), schemas, वी्यू (views) और रिपोर्ट (reports)** के रूप में होता है।

### डेटाबेस की मूल भाग:
- **डेटा (Data)**: मूल तथ्य और संख्याएँ
- **टेबल (Table)**: पंक्तियों और कॉलमों से बना डेटा संग्रह
- **रिकार्ड (Record) / पंक्ति (Row)**: टेबल की एक पंक्ति, जो एक entity को दर्शाती है
- **फ़ील्ड (Field) / कॉलम (Column)**: टेबल की एक कॉलम, जो entity का एक गुण दर्शाती है

**उदाहरण**: विद्यार्थी टेबल
| Roll No (वारणांक) | Name (नाम) | Marks (मार्क्स) |
|---|---|---|
| 101 | Ram | 85 |
| 102 | Sita | 92 |

---

## 2.2 DBMS (Data Base Management System)

**DBMS** वह सॉफ्टवेयर है जिसका उपयोग **डेटाबेस को बनाना, प्रबंधित करना, बनाए रखना और access करने** के लिए किया जाता है। उदाहरण: MySQL, Oracle, MS SQL Server, PostgreSQL, SQLite।

### DBMS की कार्य-प्रणाली:
1. **डेटा परिभाषा (DDL)**: डेटाबेस संरचना को परिभाषित करना (टेबल बनाना आदि)
2. **डेटा संचालन (DML)**: डेटा में इन्सर्ट, सर्च, अपडेट, डिलीट करना
3. **डेटा नियंत्रण (DCL)**: अधिकार प्रबंधन (अधिकार देना या वापस लेना)
4. **डेटा प्रबंधन**: backup, recovery, transaction management
5. **डेटा सुरक्षा**: user authentication, access control

### DBMS के लाभ:
- डेटा redundancy को कम करना (पुनर्सेवा से बचाव)
- डेटा consistency सुनिश्चित करना
- डेटा साझा करने की सुविधा
- डेटा सुरक्षा
- डेटा integrity
- कुशल querying

---

## 2.3 RDBMS (Relational DBMS)

**RDBMS** सबसे लोकप्रिय डेटाबेस प्रकार है, जिसमें डेटा **टेबल** के रूप में संग्रहीत होता है और टेबल-तःेलब्लू के बीच **relationships** के माध्यम से जुड़े होते हैं।

### रिलेशनल मॉडल की मूल अवधारणाएँ:
- **टेबल (Table)**: दो-आयामी संरचना, पंक्ति + कॉलम
- **primary key (मूल कुंजी)**: टेबल के प्रत्येक रिकॉर्ड को समान रूप से पहचानने वाला फ़ील्ड, दोहर नहीं सकता और खाली नहीं रह सकता
- **foreign key (बाहरी कुंजी)**: एक टेबल का ऐसा फ़ील्ड जो दूसरे टेबल के primary key को refere करता है, टेबलों के बीच संबंध बनाने के लिए
- **candidate key ( उम्मीदवार कुंजी)**: रिकॉर्ड को समान रूप से पहचानने वाला न्यूनतम फ़ील्ड सेट
- **रिलेशन (Relationship)**: टेबलों के बीच संबंध

### टेबलों के बीच संबंध के प्रकार:
1. **एक-से-एक (One-to-One)**: A टेबल का एक रिकॉर्ड B टेबल के एक रिकॉर्ड के अनुरूप
2. **एक-से-कई (One-to-Many)**: A टेबल का एक रिकॉर्ड B टेबल के कई रिकॉर्ड के अनुरूप
3. **कई-से-कई (Many-to-Many)**: इस लिए middle table (संबंध टेबल) की आवश्यकता होती है

---

## 2.4 SQL (Structured Query Language)

**SQL** डेटाबेस के साथ इंटरैक्शन करने की मानक भाषा है। SQL को कार्य के आधार पर beberapa वर्गों में बँटा गया है:

### SQL statement वर्गीकरण:

| वर्ग | पूरा नाम | कार्य | प्रचलित commands |
|---|---|---|---|
| **DDL** | Data Definition Language | डेटाबेस संरचना को परिभाषित/संशोधित करना | CREATE, ALTER, DROP, TRUNCATE |
| **DML** | Data Manipulation Language | टेबल में डेटा को संचालित करना | INSERT, UPDATE, DELETE, SELECT |
| **DCL** | Data Control Language | अधिकार प्रबंधन | GRANT, REVOKE |
| **TCL** | Transaction Control Language | transaction प्रबंधन | COMMIT, ROLLBACK, SAVEPOINT |

### प्रचलित SQL commands का विस्तार (अनिवार्य):

**1. CREATE TABLE (टेबल बनाना)**
```sql
CREATE TABLE Students (
    RollNo INT PRIMARY KEY,
    Name VARCHAR(50),
    Marks INT
);
```

**2. INSERT (डेटा इन्सर्ट करना)**
```sql
INSERT INTO Students (RollNo, Name, Marks) VALUES (101, 'Ram', 85);
```

**3. SELECT (डेटाखोज करना)**
```sql
SELECT Name, Marks FROM Students WHERE Marks > 80;
SELECT * FROM Students;
```

**4. UPDATE (डेटा अपडेट करना)**
```sql
UPDATE Students SET Marks = 90 WHERE RollNo = 101;
```

**5. DELETE (डेटा हटाना)**
```sql
DELETE FROM Students WHERE RollNo = 101;
```

**6. ALTER TABLE (टेबल संरचना संशोधित करना)**
```sql
ALTER TABLE Students ADD Age INT;
```

**7. DROP TABLE (टेबल हटाना)**
```sql
DROP TABLE Students;
```

---

## 2.5 MySQL practical (महत्वपूर्ण)

**MySQL** सबसे लोकप्रिय open-source relational डेटाबेस है,जो इस module में अनिवार्य practical tool है।

### उपयोग कीचरण:
1. **installation**: MySQL Server install करें, या XAMPP में समेट चुके MySQL का उपयोग करें
2. **service start**: MySQL service started करें
3. **login**: root user और password के माध्यम से login करें (command line या phpMyAdmin)
4. **डेटाबेस बनाना**:
```sql
CREATE DATABASE mydb;
USE mydb;
```
5. **टेबल बनाना, डेटा इन्सर्ट करना, डेटा सर्च करना** (ऊपरोक्त SQL उदाहरणों में देखें)

### practical मुख्य बिंदु:
- डेटाबेस बनाने के बाद `USE` से database select करें
- प्रत्येक statement का अंत semicolon `;` से करें
- string values को single quotes `' '` में लें
- SQL keyword case-insensitive हैं, परंतु स्पष्टता के लिए uppercase का उपयोग करें

---

## 2.6 डेटा का संचालन, संग्रहण और organisation

- **डेटा संग्रहण**: डेटा टेबल के रूप में disk पर संग्रहीत होता है, indexing द्वारा retrieval को तेज किया जाता है
- **डेटा organisation**: primary key, foreign key, index द्वारा डेटा को व्यवस्थित किया जाता है, जिससे संरचना स्पष्ट होती है
- **डेटा access और विश्लेषण**: query, view, report के माध्यम से डेटा को access और विश्लेषण किया जाता है, decision-making में सहायता मिलती है

---

## 📌 इस module के अनिवार्य बिंदु (परीक्षा में बार-बार आते हैं)

1. डेटाबेस एक **आपस में जुड़े डेटा का संग्रह** है, जिसे टेबल, वी्यू, रिपोर्ट के रूप में व्यवस्थित किया जाता है।
2. **DBMS** डेटाबेस को प्रबंधित करने वाला सॉफ्टवेयर है; **RDBMS** ऐसा DBMS है जिसमें डेटा टेबल के रूप मेंसंग्रहण होता है और टेबलों के बीच संबंध होते हैं।
3. SQL के चार वर्ग: **DDL, DML, DCL, TCL**।
4. **primary key** रिकॉर्ड को समान रूप से पहचानता है, खाली नहीं रह सकता; **foreign key** दूसरे टेबल के primary key को refere करता है।
5. टेबलों के बीच तीन संबंध: **एक-से-एक, एक-से-कई, कई-से-कई**।
6. प्रचलित commands: CREATE, INSERT, SELECT, UPDATE, DELETE, ALTER, DROP।
7. MySQL एक **open-source** relational डेटाबेस है।

---

## 🎯 इस module का अभ्यास (03_question_practice/module2_questions.md में देखें)
