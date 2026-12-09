# MODUL 4 — PHP (Hyper Text Pre Processor) — विस्तृत notes (हिंदी)

> आधिकारिक पाठ्यपुस्तक (Trade Theory) के lessons 47-62 का हिंदी में विस्तार से व्याख्यान।
> सीखने के उद्देश्य: server पर फ़ाइलें बनाना/खोलना/पढ़ना/लिखना/हटाना/बंद करना, server-side scripting विकसित करना, interactive website और web applications बनाना।

---

## 4.1 PHP क्या है? (What is PHP?)

**PHP (Hyper Text Pre Processor)** एक व्यापक रूप से उपयोग होने वाली **open-source server-side scripting language** है। यह मूल रूप से वेब विकास के लिए बनाई गई थी, अब यह एक general-purpose programming language भी बन गई है।

- **सं संस्थापक**: Rasmus Lerdorf, **1994**
- **विशेषताएँ**: open-source, free, cross-platform, सरल,कई डेटाबेस का समर्थन
- **उपयोग**: server-side scripting, interactive website, web applications का विकास

### server-side vs client-side script:
- **server-side script (PHPआदि)**: code **server** पर चलता है, HTML generate करके browser को भेजता है। उपयोगकर्ता PHP code नहीं देखता।
- **client-side script (JavaScriptआदि)**: code **उपयोगकर्ता के browser** में चलता है।

---

## 4.2 PHP environment setup

PHP को web server और डेटाबेस के साथ काम करना होता है, प्रचलित integrated environment:
- **XAMPP** (Windows/Linux/Mac)
- **WAMP** (Windows)
- **LAMP** (Linux)

XAMPP में शामिल है: Apache (web server), MySQL (डेटाबेस), PHP, phpMyAdmin।

### PHP चलाने की प्रक्रिया:
1. XAMPP install करें, Apache और MySQL services start करें
2. PHP फ़ाइलें `htdocs` डायरेक्टरी में रखें
3. browser में `http://localhost/फ़ाइलनाम.php`access करें, परिणाम देख सकते हैं

---

## 4.3 PHP syntax basics

### PHP code को include करने का तरीका
PHP code `<?php ... ?>` tags के बीच लिखा जाता है:
```php
<?php
  echo "Hello PHP";   // echo output देने के लिए
?>
```

### variables
- PHP variables **`$`** से शुरू होते हैं, case-sensitive
- पूर्व-परिभाषा की आवश्यकता नहीं, आस्ते प्रकार निर्धारित होता है

```php
<?php
$name = "Ram";
$age = 20;
echo $name . " की उम्र " . $age;   // . string concatenation operator
?>
```

### data types
- **String**: `"Hello"`
- **Integer**: `10`
- **Float**: `3.14`
- **Boolean**: `true` / `false`
- **Array**: array
- **NULL**: शून्य

### operators
```php
$x = 10; $y = 3;
echo $x + $y;   // 13
echo $x % $y;   // 1 (modulus)
echo $x > $y;   // true
```

---

## 4.4 conditions और loops

### conditional statements
```php
<?php
$marks = 85;
if ($marks >= 90) {
    echo "उत्कृष्ट";
} else if ($marks >= 80) {
    echo "उत्तम";
} else {
    echo "प्रयास करें";
}
?>
```

### switch
```php
switch ($day) {
    case 1: echo "सोमवार"; break;
    default: echo "अन्य";
}
```

### loops
```php
// for
for ($i = 1; $i <= 5; $i++) {
    echo $i . " ";
}

// while
$i = 1;
while ($i <= 5) {
    echo $i . " ";
    $i++;
}

// foreach (array traversal, प्रचलित)
$colors = array("लाल", "हरा", "नीला");
foreach ($colors as $color) {
    echo $color . " ";
}
```

---

## 4.5 functions

PHP में बहुत सारे built-in functions हैं, custom functions भी बना सकते हैं:
```php
<?php
function add($a, $b) {
    return $a + $b;
}
echo add(5, 3);   // 8

// built-in functions के उदाहरण
echo strtoupper("hello");   // HELLO (uppercase)
echo strlen("hello");       // 5 (string length)
?>
```

---

## 4.6 arrays

### indexed array (संख्या index)
```php
$arr = array("सेब", " केले", "अनानास");
echo $arr[0];   // सेब
```

### associative array (key-value)
```php
$student = array(
    "name" => "Ram",
    "age" => 20
);
echo $student["name"];   // Ram
```

---

## 4.7 form processing (GET और POST)

PHP का व्यापक रूप से HTML formसबमिट data को processing करने के लिए उपयोग किया जाता है।

### GET method
- data URL के पीछे attach होता है, length limitation है, **unsafe**,थोड़ा non-sensitive data के लिए उपयुक्त
- `$_GET` से प्राप्त करता है
```php
<?php
echo $_GET["username"];
?>
```

### POST method
- data request body में होता है, **safer**, length limitation नहीं, sensitive data (passwordआदि) के लिए उपयुक्त
- `$_POST` से प्राप्त करता है

### GET vs POST (अनिवार्य तुलना)

| तुलना | GET | POST |
|---|---|---|
| data स्थान | URL के पीछे | request body |
| length | limitation है | limitation नहीं |
| सुरक्षा | कम (दृश्यमान) | अधिक |
| caching | cache होता है | cache नहीं होता |
| उपयोग | data प्राप्त करना | sensitive dataसबमिट |

---

## 4.8 file operations (महत्वपूर्ण — objective में स्पष्ट रूप सेअपेक्षा है)

PHP server पर फ़ाइलों पर **create, open, read, write, delete, close** operations कर सकता है।

```php
<?php
// फ़ाइल लिखना (create/write)
$file = fopen("data.txt", "w");   // w = write, नहीं है तो create
fwrite($file, "यह लिखा गया content है");
fclose($file);                     // फ़ाइल बंद

// फ़ाइल पढ़ना
$file = fopen("data.txt", "r");   // r = read only
$content = fread($file, filesize("data.txt"));
echo $content;
fclose($file);

// फ़ाइल हटाना
unlink("data.txt");
?>
```

### file modes:
- `r`: read only
- `w`: write (overwrite/create)
- `a`: append
- `r+` / `w+` / `a+`: read-write combinations

---

## 4.9 database connection (MySQL)

PHP **mysqli** extension द्वारा MySQL डेटाबेस से connect करता है:

```php
<?php
$conn = mysqli_connect("localhost", "root", "", "mydb");
if ($conn) {
    echo "डेटाबेस कनेक्शन सफल";
} else {
    echo "कनेक्शन असफल";
}

// data search
$result = mysqli_query($conn, "SELECT * FROM Students");
while ($row = mysqli_fetch_assoc($result)) {
    echo $row["Name"] . " ";
}

mysqli_close($conn);
?>
```

---

## 4.10 Cookie और Session

### Cookie
- **client (browser)** पर storage small data, उपयोगकर्ता की जानकारी याद रखने के लिए
- setting: `setcookie("username", "Ram", time() + 3600);`
- reading: `$_COOKIE["username"]`

### Session
- **server-side** user session data, अधिक सुरक्षित
- session start: `session_start();`
- storage: `$_SESSION["username"] = "Ram";`

### Cookie vs Session (अनिवार्य तुलना)

| तुलना | Cookie | Session |
|---|---|---|
| स्थान | client browser | server |
| सुरक्षा | कम | अधिक |
| kapasidad | छोटा (लगभग 4KB) | बड़ा |
| lifecycle | expiry set की जा सकती है | session के अंत पर समाप्त |

---

## 📌 इस module के अनिवार्य बिंदु

1. PHP एक **open-source server-side scripting language** है, Rasmus Lerdorf द्वारा 1994 में बनाई गई।
2. PHP code `<?php ... ?>` tags के बीच लिखा जाता है; variables **`$`** से शुरू होते हैं।
3. **echo** output देता है; **.** string concatenation operator है।
4. **GET** data URL पर, असुरक्षित; **POST** request body में, सुरक्षित। `$_GET` और `$_POST` से प्राप्त।
5. फ़ाइल operations: **fopen, fwrite, fread, fclose, unlink**।
6. MySQL connection: **mysqli_connect**।
7. **Cookie client पर, Session server पर**; Session अधिक सुरक्षित।
8. `foreach` array traversal के लिए उपयोग होता है।

---

## 🎯 इस module का अभ्यास (03_question_practice/module4_questions.md में देखें)
