# MODUL 1 — Network Architecture (नेटवर्क आर्कीटेक्चर) — विस्तृत notes (हिंदी)

> आधिकारिक पाठ्यपुस्तक (Trade Theory) के lessons 1-17 का हिंदी में विस्तार से व्याख्यान।
> सीखने के उद्देश्य: LAN setup और नेटवर्क उपकरणों का configuration, नेटवर्क एप्लिकेशनों का प्रबंधन, नेटवर्क सुरक्षा।

---

## 1.1 Layering (परत-करण) क्या है?

**Layering (परत-करण)** का अर्थ है जटिल नेटवर्क संचार सिस्टम को **कई परतों (layers)** में व्यवस्थित करना, जहाँ हरपरत की अपनी एक विशिष्ट कार्य और जिम्मेदारी होती है। यह अवधारणा modular design और interoperability (विभिन्न डिवाइसआपस में संवाद क्षमता) के लिए आवश्यक है।

सबसे प्रचलित परत-आधारित मॉडल **OSI मॉडल (Open Systems Interconnection)** है, जिसमें **सातपरत** हैं।

### OSI सात-परत मॉडल (नीचे से ऊपर तक)

| परत संख्या | परत का नाम (अंग्रेज़ी) | मुख्य कार्य |
|---|---|---|
| 7 | Application Layer | अनुप्रयोग — उपयोगकर्ताओं के अनुप्रयोगों के लिए नेटवर्क सेवाओं का प्रबंध (HTTP, FTP, SMTP आदि) |
| 6 | Presentation Layer | डेटा format परिवर्तन, encoding, encryption/decryption |
| 5 | Session Layer | session का निर्माण, प्रबंधन और समाप्ति |
| 4 | Transport Layer | end-to-end कनेक्शन, विश्वसनीय डेटा ट्रांसफर (TCP), flow control |
| 3 | Network Layer | logical addressing, routing (IP protocol यह पर है) |
| 2 | Data Link Layer | physical addressing (MAC), frame ट्रांसफर और verification |
| 1 | Physical Layer | physical media (wire, signal, bit stream) |

**याद रखने का सूत्र (नीचे से ऊपर):** physical → data link → network → transport → session → presentation → application

### TCP/IP मॉडल (4)

वास्तविक इंटरनेट मुख्य रूप से TCP/IP मॉडल का उपयोग करता है, जो चारों में है:
1. **Network Access Layer** — OSI के physical और data link के समकक्ष
2. **Internet Layer** — OSI के network के समकक्ष (IP protocol)
3. **Transport Layer** — TCP, UDP
4. **Application Layer** — HTTP, FTP आदि (OSI के session, presentation, applicationतीन परतों को एक साथ समेटता है)

---

## 1.2 Protocols (प्रोटोकॉल)

**Protocol (प्रोटोकॉल)**एक समूह rules और conventions का संग्रह है, जो तय करता है कि डिवाइस या सिस्टमआपस में डेटा कैसे साझा और संचार करता है। प्रोटोकॉल एक मानक तरीका प्रदान करते हैं जिससे विभिन्न सिस्टमआपस में समझ और इंटरैक्शन कर सकें।

**प्रोटोकॉल की विशेषताएँ:**
- प्रोटोकॉल नेटवर्क stack के एक विशिष्टपरत पर चलते हैं
- प्रत्येकपरत की कार्य-प्रणाली स्पष्ट रूप से निर्धारित होती है और ऊपर-नीचे कीों से स्वतंत्र रूप से काम कर सकती है

### प्रचलित प्रोटोकॉलों की व्याख्या

#### इंटरनेट प्रोटोकॉल
- **HTTP (Hypertext Transfer Protocol)**: वेब पेज और अन्य संसाधनों को World Wide Web पर ट्रांसफर करने के लिए उपयोग किया जाता है। यह **encrypted नहीं** है, plain text protocol है।
- **HTTPS (HTTP Secure)**: HTTP का encrypted संस्करण, जो online banking, e-commerce जैसी गतिविधियों के लिए सुरक्षित संचार सुनिश्चित करता है।
- **TCP/IP (Transmission Control Protocol / Internet Protocol)**: इंटरनेट और अधिकांश नेटवर्क का backbone। TCP **विश्वसनीय, connection-oriented** डेटा ट्रांसफर प्रदान करता है; IP **routing और addressing** के लिए जिम्मेदार है।

#### नेटवर्क प्रोटोकॉल
- **Ethernet (एथेरनेट)**: यह प्रोटोकॉल तय करता है कि डेटा physical नेटवर्क medium (जैसे wired connection) पर कैसे रखा जाए।
- **IPv4 and IPv6**: Internet Protocol के दो संस्करण, जो नेटवर्क पर डेटा packets को route करने के लिए उपयोग होते हैं। IPv4 32-bit address (जैसे 192.168.1.1) का उपयोग करता है, IPv6 128-bit address का उपयोग करता है, जिसमें addresses की संख्या अधिक अधिक है।

#### अन्य प्रचलित प्रोटोकॉल
- **FTP**: फ़ाइल ट्रांसफर प्रोटोकॉल
- **SMTP**: साधारण मेल ट्रांसफर प्रोटोकॉल (ईमेल भेजने के लिए)
- **POP3 / IMAP**: ईमेल प्राप्त करने के प्रोटोकॉल
- **DNS**: Domain Name System, domain name को IP address में परिवर्तित करता है
- **DHCP**: Dynamic Host Configuration Protocol, स्वचालित रूप से IP addressव्यवस्थित करना करता है

---

## 1.3 नेटवर्क उपकरण (Network Devices)

| उपकरण | हिंदी | कार्य |
|---|---|---|
| Router (राउटर) | राउटर | विभिन्न नेटवर्कों को जोड़ता है, network पर data packets को forward करता है, IP address के आधार पर path चुनता है |
| Switch (स्विच) | स्विच | LAN के अंदर कई उपकरणों को जोड़ता है, MAC address के आधार पर डेटा forward करता है |
| Hub (हब) | हब | साधारण multi-port repeater, signal को सभी ports पर broadcast करता है (कम प्रभावी) |
| Bridge (ब्रिज) | ब्रिज | दो network segments को जोड़ता है, MAC address के आधार पर filter और forward करता है |
| Gateway (गेटल) | गेटवे | दो अलग-अलग protocol वाले नेटवर्कों को जोड़ता है, translator के रूप में कार्य करता है |
| Modem (मॉडम) | मॉडम | digital signals और analog signals कोआपस में रूपांतरित करता है, broadband access के लिए उपयोग |

### Router vs Switch (अनिवार्य तुलना)
- **Router**: **Network (परत 3)** पर कार्य करता है, IP address का उपयोग करता है, विभिन्न नेटवर्कों को जोड़ सकता है, इंटरनेट से सीधे जुड़ सकता है।
- **Switch**: **Data Link (परत 2)** पर कार्य करता है, LAN के अंदर उपकरणों को जोड़ता है, MAC address का उपयोग करता है, इंटरनेट से सीधे नहीं जुड़ सकता।

---

## 1.4 LAN का setup और configuration

**LAN (Local Area Network, लोकल एरिया नेटवर्क)** एक छोटे क्षेत्र (office, home, lab) में कंप्यूटरों को जोड़ने वाला नेटवर्क है।

### LAN निर्माण के चरण:
1. **कार्य योजना (planning)**: जुड़ने वाले उपकरणों की संख्या, वायरिंग की स्थानता तय करें
2. **उपकरण चयन**: switch (या router), नेटवर्क वायर (Cat5/Cat6), network card
3. **physical connection**: नेटवर्क वायर से प्रत्येक कंप्यूटर को switch से जोड़ें
4. **IP address configuration**:
   - मैन्युअल configuration: प्रत्येक कंप्यूटर के लिए static IP (जैसे 192.168.1.10, 192.168.1.11), subnet mask (255.255.255.0), default gateway, DNS setting
   - स्वचालित configuration: DHCP server से स्वचालित allocation
5. **connection test**: ping command का उपयोग करके उपकरणों के बीच connectivity test करें
6. **sharing setup**: फ़ाइल sharing, printer sharing set up करें

---

## 1.5 नेटवर्क एप्लिकेशनों का प्रबंधन

- नेटवर्क **सेवाओं** की installation और configuration: जैसे फ़ाइल sharing service, printing service, web service (Apache/IIS)
- नेटवर्क **applications**: नेटवर्क आधारित अनुप्रयोगों का deployment और प्रबंधन
- **users और permissions management**: विभिन्न उपयोगकर्ताओं के लिए नेटवर्क संसाधनों के access rightsव्यवस्थित करना करें
- **network monitoring**: नेटवर्क traffic, उपकरणों की स्थिति की निगरानी करें, समस्याओं का समय पर detection करें

---

## 1.6 नेटवर्क सुरक्षा (Network Security)

**नेटवर्क सुरक्षा** का अर्थ है नेटवर्क और उसके डेटा को attack, damage या unauthorized access से बचाना।

### प्रमुख सुरक्षा उपाय:
1. **Firewall (फायरवॉल)**: नेटवर्क के अंदर और बाहर आने-जाने वाले traffic की निगरानी और नियंत्रण करता है, rules के अनुसार data packets को allow या block करता है। hardware firewall और software firewall होते हैं।
2. **Data Protection (डेटा सुरक्षा)**: डेटा का backup लें, sensitive डेटा को encrypt करें, डेटा हानि और disclosure से बचें।
3. **Malware Prevention**: antivirus software, anti-malware software का उपयोग, virus, Trojan, ransomware से बचाव।
4. **Access Control**: strong passwords, user authentication, permission management का उपयोग करें।
5. **Network Monitoring**: abnormal गतिविधि और संभावित attack का detection करें।

### प्रचलित नेटवर्क सुरक्षा threats:
- **Virus / Worm**: हानिकारक programmes जो damage पहुंचाते हैं या फैलते हैं
- **Trojan (ट्रोजन)**: सामान्य programme के रूप में hide होकर रहने वाला malware
- **Phishing (फिशिंग)**: विश्वसनीय संस्था के रूप मेंछलाव देकर करके उपयोगकर्ता की जानकारी निकालना
- **DDoS attack**: बड़ी मात्रा में traffic के माध्यम से server को अक्षम करना
- **Man-in-the-Middle (MITM) attack**: दो संवादक के बीच डेटा intercept करना

---

## 📌 इस module के अनिवार्य बिंदु (परीक्षा में बार-बार आते हैं)

1. OSI मॉडल में **7** हैं; TCP/IP मॉडल में **4** हैं।
2. HTTP plain text है, HTTPS **encrypted** है।
3. TCP **विश्वसनीय**, connection-oriented डेटा ट्रांसफर प्रदान करता है; IP **routing** के लिए जिम्मेदार है।
4. IPv4 32-bit है, IPv6 128-bit है।
5. Router **network** पर कार्य करता है, Switch **data link** पर कार्य करता है।
6. Protocol डिवाइसों के बीच संचार की **rules का समूह** है।
7. Firewall नेटवर्क traffic की **मॉनिटरिंग और नियंत्रण** करता है।

---

## 🎯 इस module का अभ्यास (03_question_practice/module1_questions.md में देखें)

पढ़ने के तुरंत बाद प्रश्न-समाधान करके स्मृति को मजबूत करें।
