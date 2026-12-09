# MODUL 5 — Advanced Excel (advanced डेटा विश्लेषण) — विस्तृत notes (हिंदी)

> आधिकारिक पाठ्यपुस्तक (Trade Theory) के lessons 63-77 का हिंदी में विस्तार से व्याख्यान।
> सीखने के उद्देश्य: advanced formulas से spreadsheets विकसित करना, advanced charts, tables, graphs को manage करना, साधारण data visualization के लिए Power Query और Power BI विकसित करना।

---

## 5.1 advanced formulas और functions

Excel formula **`=`** से शुरू होता है।

### प्रचलित मूल functions:
| function | कार्य | उदाहरण |
|---|---|---|
| SUM | total | `=SUM(A1:A5)` |
| AVERAGE | औसत | `=AVERAGE(A1:A5)` |
| MAX | अधिकतम | `=MAX(A1:A5)` |
| MIN | न्यूनतम | `=MIN(A1:A5)` |
| COUNT | संख्या (संख्याओं की) | `=COUNT(A1:A5)` |
| COUNTA | संख्या (खाली नहीं cells की) | `=COUNTA(A1:A5)` |
| ROUND | round off | `=ROUND(A1, 2)` |

### conditional और logical functions:
- **IF**: condition के अनुसार अलग-अलग value return करता है
```
=IF(A1>=60, "पास", "फेल")
```
- **IFS**: कई conditions (बहु-branch)
```
=IFS(A1>=90, "उत्कृष्ट", A1>=80, "उत्तम", A1>=60, "पास", TRUE, "फेल")
```
- **AND**: सभी conditions true हों तो true return करता है
- **OR**: कोई भी condition true हो तो true return करता है
- **NOT**: inverse करता है
- **IFERROR**: formula error होने पर निर्दिष्ट value return करता है
```
=IFERROR(A1/B1, "error")
```

### lookup और reference functions (महत्वपूर्ण):
**VLOOKUP (Vertical Lookup)**
```
=VLOOKUP(search_value, range, column_number, FALSE)
```
उदाहरण: A कॉलम में नाम, B कॉलम में मार्क्स है, नाम के आधार पर मार्क्स खोजना:
```
=VLOOKUP("Ram", A1:B10, 2, FALSE)
```
- पहला parameter: जो value खोजनी है
- दूसरा parameter: search data area
- तीसरा parameter: कौन सी कॉलम से data return करनी है
- चौथा parameter: FALSE = exact match, TRUE = approximate match

**HLOOKUP**: horizontal search (row के अनुसार)
**MATCH**: search value की position return करता है
**INDEX**: position के अनुसार value return करता है

### nested function:
function के अंदर फिर function, जैसे `=IF(SUM(A1:A5)>100, "target", "not target")`

---

## 5.2 data pivot table (Pivot Table) — महत्वपूर्ण

**Pivot Table** Excel का एक शक्तिशाली data analysis tool है, जिससे **तत्काल total, analysis, exploration** बड़ी मात्रा में डेटा का होता है, formula लिखने की आवश्यकता नहीं।

### creation की प्रक्रिया:
1. data area select करें (heading row enthalten होना चाहिए)
2. menu **Insert → Pivot Table** पर क्लिक करें
3. placement स्थान select करें
4. field list में, fields को **rows, columns, values, filters** areas में drag करें

### उपयोग:
- तत्काल sum, count, average
- category के अनुसार grouping analysis
- डेटा में नियमितता और trend का discovery

---

## 5.3 advanced charts (चार्ट)

Excel में अनेक chart typesसमर्थन करता है, data visualization के लिए:
- **column/bar chart (हस्थत)**: विभिन्न categories का तुलना
- **line chart (रेखा)**: trend परिवर्तन दिखाना
- **pie chart (पाइ)**: प्रतिशत share दिखाना
- **scatter chart (स्कैटर)**: variables के बीच संबंध

### creation की प्रक्रिया:
1. data area select करें
2. **Insert → Chart**, type select करें
3. title, axes, legend को customize करें

---

## 5.4 data management

- **sort (क्रमबद्ध)**: किसी कॉलम के अनुसार ascending/descending arrangement
- **filter (फ़िल्टर)**: conditions के अनुसार आवश्यक पंक्तियाँ दिखाना
- **subtotal (खण्ड-जमा)**: category के अनुसार grouping total
- **data validation**: cells में entrant content को restrict करना, जैसे केवल date, dropdown list
- **conditional formatting**: conditions के अनुसार स्वचालित रूप से cells को color करना, डेटा कोस्पष्ट display करता है

---

## 5.5 sheet protection (worksheet protection) — पाठ्यक्रम में स्पष्ट रूप से अपेक्षित

**sheet protection** के माध्यम से अन्य उपयोगकर्ताओं को data, formatting या अन्य content में संशोधन करने से रोका जा सकता है; साथ ही **password set** भी किया जा सकता है, ताकि केवल password-जानने वाले उपयोगकर्ता ही संशोधन कर सकें।

### setting की प्रक्रिया:
1. worksheet protection करने वाले Excel workbook खोलें
2. **Review → Protect Sheet** पर क्लिक करें
3. (optional) password set करें
4. उपयोगकर्ता को अनुमति देने वाले operations select करें
5. **OK** पर क्लिक करें

> protection के बाद, अन्य उपयोगकर्ता केवल view ही कर सकते हैं, संशोधन नहीं कर सकते, इससे डेटा सुरक्षा होती है।

---

## 5.6 VBA और macro (मूल)

**macro (माकरें)** operations series का automation record है, **VBA (Visual Basic for Applications)** macros लिखने की भाषा है।

### मूल प्रक्रिया:
1. **macro record**: **Developer → Record Macro**, operations perform करें, recording stop करें
2. **VBE खोलना**: **Alt+F11** press करके Visual Basic editor खोलें
3. **module insert**: VBE में right-click → Insert → Module
4. module में VBA code लिखें

```vba
Sub Hello()
    MsgBox "VBA से Hello"
End Sub
```

### उपयोग:
- पुनरावृत्ति operations को automation
- डेटा कोbulk processing
- जटिल features की creation

---

## 5.7 Power Query और Power BI (साधारण data visualization)

### Power Query
- Excel में built-in **डेटा प्राप्त, transformation, cleaning** tool
- अनेक data sources (फ़ाइल, डेटाबेस, webpage) से connect कर सकता है, डेटा को clean और integrate कर सकता है
- **Data → Get Data → From...** से खोलें

### Power BI
- Microsoft का **business intelligence** tool, **data visualization** और reports के लिए
- Excel डेटा Power BI में import कर सकते हैं, interactive charts और dashboards बना सकते हैं
- data presentation और decision analysis के लिए उपयुक्त

> सीखने की अपेक्षा: साधारण **Power Query डेटा प्राप्त** और **Power BI visualization** कर सकते हों।

---

## 📌 इस module के अनिवार्य बिंदु

1. Excel formula **`=`** से शुरू होता है।
2. **IF** condition के अनुसार value return करता है; **AND** सभी true हों तो true, **OR** कोई एक true हो तो true।
3. **VLOOKUP** syntax: `=VLOOKUP(search_value, range, column, FALSE)`; FALSE exact match।
4. **Pivot Table** data का तत्काल total/analysis करने के लिए, formula की आवश्यकता नहीं।
5. प्रचलित charts: column (तुलना), line (trend), pie (percentage)।
6. **sheet protection**: Review → Protect Sheet, password set करके संशोधन से रोका जा सकता है।
7. **macro** operations का automation record है, **VBA** macro writing language है, **Alt+F11** से VBE खुलता है।
8. **Power Query** डेटा प्राप्त/transformation, **Power BI** visualization।

---

## 🎯 इस module का अभ्यास (03_question_practice/module5_questions.md में देखें)
