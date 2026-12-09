# प्रश्न-समाधानय — MODUL 2: Database Concepts (डेटाबेस अवधारणाएँ)

> आधिकारिक question bank के question pattern के अनुसाररचित: MCQ + theory questions, उत्तर और हिंदी में व्याख्या के साथ।

## 📝 multiple choice questions (MCQ)

**1. डेटाबेस क्या का संग्रह है?**
A. अव्यवस्थित data  B. आपस में जुड़े data  C. केवल संख्या data  D. केवल text data
**उत्तर: B**
**व्याख्या**: डेटाबेस **आपस में जुड़े data का संग्रह** है, जिससे डेटा की retrieval, insertion, deletion जैसी operations कुशल होती हैं.

**2. डेटाबेस को प्रबंधित करने वाला सॉफ्टवेयर क्या कहलाता है?**
A. DBMS  B. RDBMS  C. SQL  D. DB
**उत्तर: A**
**व्याख्या**: **DBMS (Data Base Management System)** डेटाबेस को create, manage, maintain और access करने वाला सॉफ्टवेयर है.

**3. data को टेबल के रूप मेंसंग्रहण करता और टेबलों के बीच संबंध रखने वाला डेटाबेस सिस्टम क्या है?**
A. DBMS  B. RDBMS  C. DBS  D. DDL
**उत्तर: B**
**व्याख्या**: **RDBMS (Relational DBMS)** में data टेबल के रूप मेंसंग्रहण होता है और टेबलों के बीच संबंध (relationships) होते हैं।

**4. SQL में टेबल बनाने का command क्या है?**
A. INSERT  B. CREATE  C. UPDATE  D. DROP
**उत्तर: B**
**व्याख्या**: **CREATE TABLE** टेबल बनाने के लिए; INSERT data insrt के लिए, UPDATE अपडेट के लिए, DROP हटाने के लिए।

**5. टेबल से data search करने का SQL command क्या है?**
A. FETCH  B. SELECT  C. GET  D. EXTRACT
**उत्तर: B**
**व्याख्या**: **SELECT** data search के लिए, जैसे `SELECT * FROM Students`।

**6. टेबल में data insrt करने का SQL command क्या है?**
A. ADD  B. INSERT  C. PUT  D. APPEND
**उत्तर: B**
**व्याख्या**: **INSERT INTO ... VALUES ...** data insrt के लिए।

**7. टेबल के प्रत्येक रिकॉर्ड को समान रूप से पहचानने वाला, खाली नहीं रहने वाला फ़ील्ड क्या है?**
A. foreign key  B. primary key  C. index  D. view
**उत्तर: B**
**व्याख्या**: **primary key** प्रत्येक रिकॉर्ड को समान रूप से पहचानता है, दोहर नहीं सकता और खाली नहीं रह सकता।

**8. एक टेबल में दूसरे टेबल के primary key को refere करने वाला फ़ील्ड क्या है?**
A. primary key  B. foreign key  C. candidate key  D. alias
**उत्तर: B**
**व्याख्या**: **foreign key** दूसरे टेबल के primary key को refere करता है, टेबलों के बीच संबंध बनाता है.

**9. SQL में DML classified कौनसा command है?**
A. CREATE  B. GRANT  C. SELECT  D. ALTER
**उत्तर: C**
**व्याख्या**: **SELECT, INSERT, UPDATE, DELETE** DML (data manipulation language) classified हैं; CREATE, ALTER, DROP DDL classified हैं.

**10. निम्नलिखित में relational डेटाबेस कौनसा है?**
A. MySQL  B. Notepad  C. Excel (सामान्य टेबल के रूप में)  D. PowerPoint
**उत्तर: A**
**व्याख्या**: **MySQL** एक open-source relational डेटाबेसप्रबंधन सिस्टम (RDBMS) है।

---

## 📝 theory/short answer questions

**Q1. डेटाबेस क्या है? data को किन रूपों में व्यवस्थित किया जाता है?**
**उत्तर**: डेटाबेस आपस में जुड़े data का संग्रह है, जिससे data की retrieval, insertion, deletion जैसी operations कुशल होती हैं। यह जानकारी को व्यवस्थित करने का एक साधन है, जो अक्सर **टेबल (tables), schemas, वी्यू (views), रिपोर्ट (reports)** के रूप में होता है.
**व्याख्या**: "आपस में जुड़े data का संग्रह" definition याद रखें, व्यवस्थित रूपों की सूची दें।

**Q2. DBMS की मुख्य कार्य-प्रणाली कौन-सी हैं? (सब से कम 4)**
**उत्तर**: ① data definition (DDL); ② data manipulation (DML); ③ data control (DCL, अधिकार प्रबंधन); ④ data management (backup, recovery, transaction); ⑤ data security (authentication, access control).
**व्याख्या**: 4 कार्य-प्रणाली लिखने से पूर्ण marks।

**Q3. SQL को कार्य के आधार पर चार वर्गों में बँटायें और प्रत्येक के commands लिखें.**
**उत्तर**:
- **DDL (Data Definition Language)**: CREATE, ALTER, DROP, TRUNCATE
- **DML (Data Manipulation Language)**: INSERT, UPDATE, DELETE, SELECT
- **DCL (Data Control Language)**: GRANT, REVOKE
- **TCL (Transaction Control Language)**: COMMIT, ROLLBACK, SAVEPOINT
**व्याख्या**: वर्गीकरण question अनिवार्य है, टेबल के रूप में याद करें।

**Q4. MySQL में डेटाबेस mydb बनाने और Students टेबल बनाने के पूर्ण SQL statements लिखें।**
**उत्तर**:
```sql
CREATE DATABASE mydb;
USE mydb;
CREATE TABLE Students (
    RollNo INT PRIMARY KEY,
    Name VARCHAR(50),
    Marks INT
);
```
**व्याख्या**: ध्यान दें — पहले CREATE DATABASE, फिर USE से database select, फिर CREATE TABLE और primary key परिभाषित करें।

**Q5. primary key और foreign key में क्या अंतर है?**
**उत्तर**: **primary key** टेबल के प्रत्येक रिकॉर्ड को समान रूप से पहचानता है, दोहर नहीं सकता, खाली नहीं रह सकता; **foreign key** एक टेबल का ऐसा फ़ील्ड जो दूसरे टेबल के primary key को refere करता है, टेबलों के बीच संबंध बनाने के लिए।
**व्याख्या**: "सamanya पहचानना" और "दूसरे टेबल का primary key refere करना" के अंतर कोतुलना करें.

**Q6. टेबलों के बीच तीन प्रकार के संबंध कौन-से हैं?**
**उत्तर**: **एक-से-एक (One-to-One)**, **एक-से-कई (One-to-Many)**, **कई-से-कई (Many-to-Many, middle table की आवश्यकता)**.
**व्याख्या**: तीन संबंध सभी लिखें, कई-से-कई में middle table का उल्लेख करें.

**Q7. Students टेबल में एक रिकॉर्ड insrt करने और सभी रिकॉर्ड search करने के SQL statements लिखें।**
**उत्तर**:
```sql
INSERT INTO Students (RollNo, Name, Marks) VALUES (101, 'Ram', 85);
SELECT * FROM Students;
```
**व्याख्या**: INSERT में कॉलम और value के Correspondence ध्यान दें, string single quotes में लें; SELECT * सभी रिकॉर्ड search करता है.

---

## 💡 पुनरावृत्ति सूचना
गलत प्रश्न के लिए `02_notes/module2_database_concepts.md` के संबंधित section में जाकर पुनः पढ़ें।
