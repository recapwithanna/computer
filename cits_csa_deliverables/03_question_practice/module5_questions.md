# प्रश्न-समाधानय — MODUL 5: Advanced Excel (advanced डेटा विश्लेषण)

> आधिकारिक question bank के question pattern के अनुसाररचित: MCQ + theory questions, उत्तर और हिंदी में व्याख्या के साथ.

## 📝 multiple choice questions (MCQ)

**1. Excel formula किस symbol से शुरू होता है?**
A. +  B. =  C. $  D. @
**उत्तर: B**
**व्याख्या**: Excel में प्रत्येक formula **`=`** से शुरू होता है।

**2. A1 से A5 cells का कुल योग करने की formula क्या है?**
A. =SUM(A1,A5)  B. =SUM(A1:A5)  C. =ADD(A1:A5)  D. =TOTAL(A1:A5)
**उत्तर: B**
**व्याख्या**: **=SUM(A1:A5)**, काउंटA1 से A5 तक एकtul area contiguous area दर्शाता है.

**3. condition के अनुसार अलग-अलग value return करने वाला function कौनसा है?**
A. SUM  B. IF  C. MAX  D. COUNT
**उत्तर: B**
**व्याख्या**: **IF** condition के अनुसार अलग-अलग value return करता है, जैसे `=IF(A1>=60,"पा","फेल")`.

**4. VLOOKUP function में exact match दर्शाने वाला parameter क्या है?**
A. TRUE  B. FALSE  C. YES  D. NO
**उत्तर: B**
**व्याख्या**: VLOOKUP के चौथे parameter में: **FALSE (या 0)** exact match, TRUE (या 1) approximate match।

**5. data का त्वरित total, analysis, exploration के लिए, formula लिखने की आवश्यकता बिना, कौनसा Excel tool है?**
A. data pivot table  B. chart  C. sort  D. filter
**उत्तर: A**
**व्याख्या**: **data pivot table** large data का त्वरित total, grouping, analysis करता है, formula की आवश्यकता नहीं।

**6. data percentage share दिखाने के लिए कौनसा chart सबसे उपयुक्त है?**
A. column chart  B. line chart  C. pie chart  D. scatter chart
**उत्तर: C**
**व्याख्या**: **pie chart** भागों के प्रतिशत को दिखाता है; column तुलना के लिए, line trend के लिए, scatter संबंध के लिए।

**7. Excel में VBA editor खोलने का आ sर्ट वोng क्या है?**
A. Alt+F11  B. Ctrl+F11  C. Shift+F11  D. Alt+F4
**उत्तर: A**
**व्याख्या**: **Alt+F11** press करके Visual Basic editor (VBE) खोला जाता है.

**8. पुनरावृत्ति operations को automation करने की सुविधा कौनसी है?**
A. sort  B. macro  C. filter  D. subtotal
**उत्तर: B**
**व्याख्या**: **macro** operations series को record करके automation करता है, macro VBA द्वारा लिखी जाती है।

**9. worksheet protection के लिए किस tab की सुविधा उपयोग होती है?**
A. Home  B. Data  C. Review  D. View
**उत्तर: C**
**व्याख्या**: **Review → Protect Sheet**, password set करके संशोधन से रोका जा सकता है.

**10. data trend परिवर्तन दिखाने के लिए कौनसा chart सबसे उपयुक्त है?**
A. column chart  B. line chart  C. pie chart  D. radar chart
**उत्तर: B**
**व्याख्या**: **line chart** समय के साथ परिवर्तन trend दिखाने के लिए सबसे उपयुक्त है.

---

## 📝 theory/short answer questions

**Q1. निम्नलिखित Excel functions के कार्य लिखें और उदाहरण दें: SUM, AVERAGE, IF, VLOOKUP, IFERROR।**
**उत्तर**:
- **SUM**: योग, उदाहरण `=SUM(A1:A5)`
- **AVERAGE**: औसत, उदाहरण `=AVERAGE(A1:A5)`
- **IF**: condition अनुसार value, उदाहरण `=IF(A1>=60,"पास","फेल")`
- **VLOOKUP**: vertical search, उदाहरण `=VLOOKUP("Ram",A1:B10,2,FALSE)`
- **IFERROR**: error होने पर निर्दिष्ट value, उदाहरण `=IFERROR(A1/B1,"error")`
**व्याख्या**: प्रत्येक function का कार्य और उदाहरण स्पष्ट करें।

**Q2. VLOOKUP function का syntax क्या है? प्रत्येक parameter का अर्थ?**
**उत्तर**: `=VLOOKUP(search_value, range, column_number, FALSE)`
- search_value: जो value खोजनी है
- range: search data area
- column_number: area से कौन सी कॉलम से data return करनी है
- FALSE: exact match
**व्याख्या**:चार parameter एक भी गलत नहीं होने चाहिए, FALSE exact match अनिवार्य बिंदु है.

**Q3. AND और OR function में क्या अंतर है?**
**उत्तर**: **AND** सभी conditions true हों तो true return करता है; **OR** कोई एक condition true हो तो true return करता है.
**व्याख्या**: "सभी पूरा होना" और "कोई एक पूरा होना" का अंतर.

**Q4. data pivot table creation की प्रक्रिया को संक्षेप में लिखें।**
**उत्तर**: ① data area select (heading row हो); ② **Insert → Pivot Table** पर क्लिक; ③ placement स्थान select; ④ field list में fields को rows, columns, values, filters areas में drag।
**व्याख्या**: select → insert → placement → fields drag के क्रम में उत्तर दें.

**Q5. Excel में password से worksheet protection कैसे करते हैं?**
**उत्तर**: ① workbook खोलें; ② **Review → Protect Sheet** पर क्लिक; ③ (optional) password set करें; ④ अनुमति देने वाले operations select करें; ⑤ OK पर क्लिक करें। protection के बाद अन्य उपयोगकर्ता केवल view ही कर सकते हैं, संशोधन नहीं।
**व्याख्या**: प्रक्रिया पूर्ण हो, protection का प्रभाव स्पष्ट करें।

**Q6. macro और VBA क्या हैं? एक macro record कैसे करते हैं?**
**उत्तर**: **macro** operations series का automation record है; **VBA** macros लिखने की programming language है। record प्रक्रिया: ① Developer → Record Macro; ② रिकॉर्ड की operations perform; ③ recording stop। या Alt+F11 से VBE में code भी लिख सकते हैं.
**व्याख्या**: पहले macro और VBA की परिभाषा, फिर record प्रक्रिया।

**Q7. Power Query और Power BI प्रत्येक का उपयोग क्या है?**
**उत्तर**: **Power Query** data का **प्राप्त, transformation, cleaning** के लिए (अनेक data sources से connect); **Power BI** **data visualization** और interactive reports, dashboards बनाने के लिए।
**व्याख्या**: "डेटा प्राप्त/रूपांतरण" और "विज़ुअलाइज़ेशन" का अंतर।

---

## 💡 पुनरावृत्ति सूचना
गलत प्रश्न के लिए `02_notes/module5_advanced_excel.md` के संबंधित section में जाकर पुनः पढ़ें।
