# प्रश्न-समाधानय — MODUL 1: Network Architecture (नेटवर्क आर्कीटेक्चर)

> आधिकारिक question bank (Trade Theory Set 1/2/3) के question pattern के अनुसाररचित: multiple choice questions (MCQ) + short answer/theory questions, सभी के उत्तर और हिंदी में व्याख्या।

## 📝 multiple choice questions (MCQ)

**1. OSI मॉडल में कुल कितनीपरत हैं?**
A. 4परत  B. 5परत  C. 6परत  D. 7परत
**उत्तर: D**
**व्याख्या**: OSI (Open Systems Interconnection) मॉडल में **7परत** हैं। यह नेटवर्क आर्कीटेक्चर का सबसे मूल concept है, अनिवार्य है।

**2. निम्नलिखित में OSI मॉडल की सबसे नीचे वालीपरत कौनसी है?**
A. Transportपरत  B. Physicalपरत  C. Applicationपरत  D. Networkपरत
**उत्तर: B**
**व्याख्या**: OSI मॉडल के नीचे से पहलेपरत **Physicalपरत** है, जो physical medium पर bit stream के ट्रांसफर के लिए जिम्मेदार है।

**3. TCP/IP मॉडल में कुल कितनीपरत हैं?**
A. 4परत  B. 5परत  C. 6परत  D. 7परत
**उत्तर: A**
**व्याख्या**: TCP/IP मॉडल **4परत** में बँटा गया है: network accessपरत, internetपरत, transportपरत, applicationपरत।

**4. HTTPS और HTTP के बीच मुख्य अंतर क्या है?**
A. HTTPS तेज़ है  B. HTTPS encrypted है  C. HTTPS सरल है  D. दोनों में कोई अंतर नहीं
**उत्तर: B**
**व्याख्या**: HTTPS HTTP का **encrypted संस्करण** है, जो online banking, e-commerce जैसी गतिविधियों के लिए सुरक्षित संचार सुनिश्चित करता है; HTTP plain text है।

**5. डेटा के विश्वसनीय ट्रांसफर के लिए कौनसा प्रोटोकॉल ज़िम्मेदार है?**
A. IP  B. TCP  C. FTP  D. DNS
**उत्तर: B**
**व्याख्या**: **TCP** विश्वसनीय, connection-oriented डेटा ट्रांसफर प्रदान करता है; **IP** routing और addressing के लिए जिम्मेदार है.

**6. IPv4 address की aids कितने bit की है?**
A. 16 bit  B. 32 bit  C. 64 bit  D. 128 bit
**उत्तर: B**
**व्याख्या**: IPv4 **32-bit** address है (जैसे 192.168.1.1); **IPv6 128-bit** है।

**7. Router OSI के किसपरत पर कार्य करता है?**
A.परत 1  B.परत 2  C.परत 3  D.परत 4
**उत्तर: C**
**व्याख्या**: Router **networkपरत (परत 3)** पर कार्य करता है, IP address के आधार पर data packets forward करता है और विभिन्न नेटवर्कों को जोड़ता है.

**8. Switch OSI के किसपरत पर कार्य करता है?**
A.परत 1  B.परत 2  C.परत 3  D.परत 4
**उत्तर: B**
**व्याख्या**: Switch **data linkपरत (परत 2)** पर कार्य करता है, MAC address के आधार पर डेटा forward करता है।

**9. निम्नलिखित में domain name को IP address में परिवर्तित करने वाला प्रोटोकॉल कौनसा है?**
A. DHCP  B. DNS  C. FTP  D. SMTP
**उत्तर: B**
**व्याख्या**: **DNS (Domain Name System)** domain name (जैसे example.com) को IP address में परिवर्तित करता है।

**10. स्वचालित रूप से IP addressव्यवस्थित करना करने वाला प्रोटोकॉल कौनसा है?**
A. DNS  B. DHCP  C. IP  D. TCP
**उत्तर: B**
**व्याख्या**: **DHCP (Dynamic Host Configuration Protocol)** स्वचालित रूप से नेटवर्क में उपकरणों को IP addressव्यवस्थित करना करता है.

---

## 📝 theory/short answer questions (उत्तर और व्याख्या के साथ)

**Q1. OSI मॉडल के सातपरत क्या हैं? (नीचे से ऊपर तक)**
**उत्तर**: Physicalपरत → Data Linkपरत → Networkपरत → Transportपरत → Sessionपरत → Presentationपरत → Applicationपरत।
**व्याख्या**: यह paling frequent fill-in-the-blank question है, क्रम के साथ याद करना अनिवार्य।

**Q2. protocol (प्रोटोकॉल) क्या है?**
**उत्तर**: प्रोटोकॉल device या system के बीच डेटा कैसे साझा और संचार किया जाए, इसकी **rules और conventions का समूह** है, जो एक मानक तरीका प्रदान करता है और नेटवर्क stack की एक विशिष्टपरत पर चलता है.
**व्याख्या**: key words — "rules और conventions", "मानक", "परत पर चलना"।

**Q3. Router और Switch में क्या अंतर है?**
**उत्तर**:
- Router **networkपरत (परत 3)** पर कार्य करता है, IP address के आधार पर डेटा forward करता है, **विभिन्न नेटवर्कों** को जोड़ता है, इंटरनेट से जुड़ सकता है।
- Switch **data linkपरत (परत 2)** पर कार्य करता है, MAC address के आधार पर डेटा forward करता है, **LAN के अंदर** उपकरणों को जोड़ता है.
**व्याख्या**: यह high-frequency तुलना question है, कार्य-layer और addressing method के अंतर को याद रखें।

**Q4. प्रचलित नेटवर्क प्रोटोकॉल के नाम और उनका उपयोग लिखें ( vahintaan 4).**
**उत्तर**:
- HTTP/HTTPS: वेब पेज ट्रांसफर
- TCP/IP: इंटरनेट पर डेटा का विश्वसनीय ट्रांसफर और routing
- FTP: फ़ाइल ट्रांसफर
- SMTP: ईमेल भेजना
- DNS: domain name resolution
- DHCP: स्वचालित IP addressव्यवस्थित करना
**व्याख्या**: 4 का नाम और उपयोग लिखने से पूर्ण marks मिलते हैं।

**Q5. firewall क्या है? यह नेटवर्क सुरक्षा कैसे करता है?**
**उत्तर**: **Firewall** नेटवर्क के अंदर-बाहर आने-जाने वाले traffic की निगरानी और नियंत्रण करने वाला सुरक्षा उपकरण/सॉफ्टवेयर है, जो pre-set rules के अनुसार data packets को **allow या block** करता है, unauthorized access और network attack से बचाता है, इससे नेटवर्क सुरक्षा होती है।
**व्याख्या**: key words — "traffic की निगरानी और नियंत्रण", "rules अनुसार allow/block".

**Q6. LAN (लोकल एरिया नेटवर्क) कोनिर्माण करने के चरण कौन-से हैं?**
**उत्तर**: ① planning (कार्य योजना); ② उपकरण selection (switch, वायर, network card); ③ physical connection; ④ IP address configuration (मैन्युअल या DHCP); ⑤ connectivity test (ping); ⑥ resource sharing setup.
**व्याख्या**: planning → connection → configuration → test के क्रम में उत्तर दें, तर्क स्पष्ट होना चाहिए।

**Q7. network सुरक्षा के तीन संभावित threats का नाम दें।**
**उत्तर**: virus/worm, Trojan, phishing, DDoS attack, man-in-the-middle attack (इनमें से कोई 3).
**व्याख्या**: 3 threats का नाम और संक्षिप्त विवरण लिखें।

---

## 💡 पुनरावृत्ति सूचना
यदि कोई प्रश्न गलत है, तो `02_notes/module1_network_architecture.md` के संबंधित section में जाकर पुनः पढ़ें।
