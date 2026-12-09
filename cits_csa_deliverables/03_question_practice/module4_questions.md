# प्रश्न-समाधानय — MODUL 4: PHP (PHP scripting language)

> आधिकारिक question bank के question pattern के अनुसाररचित: MCQ + theory questions, उत्तर और हिंदी में व्याख्या के साथ.

## 📝 multiple choice questions (MCQ)

**1. PHP का पूर्ण shakl क्या है?**
A. Personal Home Page  B. Hyper Text Pre Processor  C. Java Server Page  D. Pre Hyper Text
**उत्तर: B**
**व्याख्या**: PHP का पूर्ण नाम **Hyper Text Pre Processor** है।

**2. PHP किसने और कब बनाया था?**
A. Guido van Rossum, 1991  B. Rasmus Lerdorf, 1994  C. Bill Gates, 1995  D. James Gosling, 1995
**उत्तर: B**
**व्याख्या**: PHP **Rasmus Lerdorf** द्वारा **1994** में बनाया गया। (Guido van Rossum Python का संस्थापक है, ध्यान रखें)

**3. PHP एक किस प्रकार की भाषा है?**
A. client-side script  B. server-side script  C. compiled language  D. markup language
**उत्तर: B**
**व्याख्या**: PHP एक **server-side scripting language** है, code server पर चलता है, उपयोगकर्ता PHP code नहीं देखता।

**4. PHP code किन tags के बीच लिखा जाता है?**
A. `<script>...</script>`  B. `<?php ... ?>`  C. `<% ... %>`  D. `<php>...</php>`
**उत्तर: B**
**व्याख्या**: PHP code **`<?php ... ?>`** tags के बीच लिखा जाता है.

**5. PHP variables किस symbol से शुरू होते हैं?**
A. #  B. $  C. &  D. @
**उत्तर: B**
**व्याख्या**: PHP variables **`$`** से शुरू होते हैं और case-sensitive होते हैं.

**6. PHP में content output करने के लिए किस statement का उपयोग होता है?**
A. print  B. echo  C. printf  D. ऊपर दिए गए सभी (सामान्यतः echo)
**उत्तर: D**
**व्याख्या**: **echo** सबसे प्रचलित output statement है; print भी उपयोग होता है.

**7. form GET method द्वारा submit किए गए data को प्राप्त करने के लिए कौन सा superglobal array उपयोग होता है?**
A. $_POST  B. $_GET  C. $_REQUEST  D. $_SESSION
**उत्तर: B**
**व्याख्या**: GET data **`$_GET`** द्वारा प्राप्त होता है, POST data `$_POST` द्वारा।

**8. GET और POST के बारे में सही कथन कौनसा है?**
A. GET data request body में होता है, अधिक सुरक्षित  B. POST data URL पर होता है
C. GET data URL पर होता है, कम सुरक्षित  D. दोनों समान हैं
**उत्तर: C**
**व्याख्या**: **GET** data URL के पीछे attach होता है, कम सुरक्षित, length limitation है; **POST** request body में होता है, अधिक सुरक्षित।

**9. PHP में फ़ाइल लिखने के लिए (नहीं है तो create)उपयोग कौन सा file mode है?**
A. "r"  B. "w"  C. "a"  D. "r+"
**उत्तर: B**
**व्याख्या**: **"w"** write mode, फ़ाइल नहीं है तो create करता है, है तो overwrite; **"a"** append, **"r"** read-only।

**10. session data Session किस पर storage होता है?**
A. client browser  B. server  C. URL  D. डेटाबेस
**उत्तर: B**
**व्याख्या**: **Session server पर storage होता है**, Cookie (client पर) से अधिक सुरक्षित।

---

## 📝 theory/short answer questions

**Q1. PHP क्या है? इसकी विशेषताएँ और उपयोग क्या हैं?**
**उत्तर**: PHP एक **open-source server-side scripting language** है, Rasmus Lerdorf द्वारा 1994 में बनाई गई। विशेषताएँ: open-source, free, cross-platform, सरल, कई डेटाबेस का समर्थन। उपयोग: server-side scripting, interactive website, web applications का विकास।
**व्याख्या**: परिभाषा + विशेषताएँ + उपयोग, तीन भागों में उत्तर दें।

**Q2. server-side script और client-side script में क्या अंतर है?**
**उत्तर**: **server-side script** (PHP आदि) **server** पर चलता है, HTML generate करके browser को भेजता है, उपयोगकर्ता source code नहीं देखता; **client-side script** (JavaScript आदि) **उपयोगकर्ता के browser** में चलता है, source दृश्यमान होता है.
**व्याख्या**: मुख्य अंतर — **code कहाँ चलता है**।

**Q3. एक PHP programme लिखें जो "Hello PHP" output करे.**
**उत्तर**:
```php
<?php
echo "Hello PHP";
?>
```
**व्याख्या**: `<?php` tag और echo output statement ध्यान दें।

**Q4. GET और POST में क्या अंतर है?**
**उत्तर**: ① data स्थान: GET URL पर, POST request body में; ② length: GET में limitation, POST में नहीं; ③ सुरक्षा: GET कम (दृश्यमान), POST अधिक; ④ caching: GET cache होता है, POST नहीं; ⑤ उपयोग: GET data प्राप्त करना, POST sensitive data submit करना।
**व्याख्या**: स्थान, length, सुरक्षा, caching, उपयोग — पाँच कोणों से तुलना।

**Q5. PHP code लिखें जो फ़ाइल का writing और reading करता है।**
**उत्तर**:
```php
<?php
// फ़ाइल लिखना
$f = fopen("data.txt", "w");
fwrite($f, "परीक्षण content");
fclose($f);

// फ़ाइल पढ़ना
$f = fopen("data.txt", "r");
echo fread($f, filesize("data.txt"));
fclose($f);
?>
```
**व्याख्या**: writing में "w" mode, reading में "r" mode, fopen/fwrite/fread/fclose functions के जोड़े का उपयोग।

**Q6. Cookie और Session में क्या अंतर है?**
**उत्तर**: **Cookie** **client browser** पर storage होता है, कर्ट Small (लगभग 4KB), expiry time set की जा सकती है, सुरक्षा कम; **Session** **server** पर storage होता है, कर्ट Large, session के अंत पर समाप्त होता है, सुरक्षा अधिक।
**व्याख्या**: storage स्थान, कर्ट, lifecycle, सुरक्षा की तुलना।

**Q7. PHP से MySQL डेटाबेस connect करने की प्रक्रिया और मुख्य functions का उल्लेख करें।**
**उत्तर**: ① `mysqli_connect(host, user, password, database)` द्वारा कनेक्शन; ② `mysqli_query()` द्वारा SQL statement execution; ③ `mysqli_fetch_assoc()` द्वारा query परिणाम प्राप्त; ④ `mysqli_close()` द्वारा कनेक्शन बंद।
**व्याख्या**: connect, execute, परिणाम प्राप्त, बंद करने की प्रक्रिया स्पष्ट करें.

---

## 💡 पुनरावृत्ति सूचना
गलत प्रश्न के लिए `02_notes/module4_php.md` के संबंधित section में जाकर पुनः पढ़ें।
