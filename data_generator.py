"""
data_generator.py
Generates the 30-query parallel multilingual administrative corpus across:
  - English (en)
  - Hindi (hi)
  - Bengali (bn)
  - Tamil (ta)
Divided into 3 core citizen-service intents:
  1. Scheme enquiry (P1 - P10)
  2. Status complaint (P11 - P20)
  3. Office lookup (P21 - P30)
"""

import os
import pandas as pd

def generate_dataset(output_path="data/dataset.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    data = [
        # --- Scheme enquiry (P1 - P10) ---
        {
            "id": "P1", "intent": "Scheme enquiry",
            "en": "How do I apply for crop insurance?",
            "hi": "फसल बीमा के लिए आवेदन कैसे करें?",
            "bn": "ফসল বীমার জন্য কীভাবে আবেদন করব?",
            "ta": "பயிர் காப்பீட்டுக்கு எப்படி விண்ணப்பிக்கலாம்?"
        },
        {
            "id": "P2", "intent": "Scheme enquiry",
            "en": "What is the subsidy percentage for solar irrigation pumps?",
            "hi": "सौर सिंचाई पंपों के लिए सब्सिडी का प्रतिशत क्या है?",
            "bn": "সৌর সেচ পাম্পের জন্য ভর্তুকির শতাংশ কত?",
            "ta": "சூரிய பாசன பம்புகளுக்கான மானிய சதவீதம் என்ன?"
        },
        {
            "id": "P3", "intent": "Scheme enquiry",
            "en": "What documents are required for a Kisan Credit Card loan?",
            "hi": "किसान क्रेडिट कार्ड ऋण के लिए कौन से दस्तावेज आवश्यक हैं?",
            "bn": "কিসান ক্রেডিট কার্ড ঋণের জন্য কী কী নথি প্রয়োজন?",
            "ta": "கிசான் கிரெடிட் கார்டு கடனுக்கு என்ன ஆவணங்கள் தேவை?"
        },
        {
            "id": "P4", "intent": "Scheme enquiry",
            "en": "How can small farmers get free high-yield paddy seeds?",
            "hi": "छोटे किसान मुफ्त उच्च उपज वाले धान के बीज कैसे प्राप्त कर सकते हैं?",
            "bn": "ক্ষুদ্র কৃষকরা কীভাবে বিনামূল্যে উচ্চ ফলনশীল ধানের বীজ পেতে পারেন?",
            "ta": "சிறு விவசாயிகள் இலவச உயர் விளைச்சல் நெல் விதைகளை எவ்வாறு பெறுவது?"
        },
        {
            "id": "P5", "intent": "Scheme enquiry",
            "en": "What is the procedure to register for organic farming certification?",
            "hi": "जैविक खेती प्रमाणन के लिए पंजीकरण करने की प्रक्रिया क्या है?",
            "bn": "জৈব চাষের সার্টিফিকেশনের জন্য নিবন্ধনের পদ্ধতি কী?",
            "ta": "இயற்கை விவசாய சான்றிதழுக்கு பதிவு செய்வதற்கான நடைமுறை என்ன?"
        },
        {
            "id": "P6", "intent": "Scheme enquiry",
            "en": "Are there financial grants available for modern cold storage units?",
            "hi": "क्या आधुनिक कोल्ड स्टोरेज इकाइयों के लिए वित्तीय अनुदान उपलब्ध हैं?",
            "bn": "আধুনিক কোল্ড স্টোরেজ ইউনিটের জন্য কি আর্থিক অনুদান পাওয়া যায়?",
            "ta": "நவீன குளிர்பதனக் கிடங்கு அலகுகளுக்கு நிதி மானியங்கள் உள்ளனவா?"
        },
        {
            "id": "P7", "intent": "Scheme enquiry",
            "en": "How can women self-help groups apply for dairy farming loans?",
            "hi": "महिला स्वयं सहायता समूह डेयरी फार्मिंग ऋण के लिए कैसे आवेदन कर सकते हैं?",
            "bn": "মহিলা স্বনির্ভর গোষ্ঠীগুলি কীভাবে দুগ্ধ খামার ঋণের জন্য আবেদন করতে পারে?",
            "ta": "மகளிர் சுயஉதவிக் குழுக்கள் பால் பண்ணை கடன்களுக்கு எவ்வாறு விண்ணப்பிப்பது?"
        },
        {
            "id": "P8", "intent": "Scheme enquiry",
            "en": "What is the minimum land requirement for the drip irrigation scheme?",
            "hi": "ड्रिप सिंचाई योजना के लिए न्यूनतम भूमि की क्या आवश्यकता है?",
            "bn": "ড্রিপ সেচ প্রকল্পের জন্য ন্যূনতম জমির প্রয়োজনীয়তা কী?",
            "ta": "சொட்டு நீர் பாசன திட்டத்திற்கான குறைந்தபட்ச நில தேவை என்ன?"
        },
        {
            "id": "P9", "intent": "Scheme enquiry",
            "en": "How can coastal fishermen get safety gear subsidies?",
            "hi": "तटीय मछुआरे सुरक्षा उपकरण सब्सिडी कैसे प्राप्त कर सकते हैं?",
            "bn": "উপকূলীয় জেলেরা কীভাবে সুরক্ষা সরঞ্জামের ভর্তুকি পেতে পারেন?",
            "ta": "கடலோர மீனவர்கள் பாதுகாப்பு உபகரண மானியங்களை எவ்வாறு பெறுவது?"
        },
        {
            "id": "P10", "intent": "Scheme enquiry",
            "en": "What are the eligibility criteria for the tractor purchase grant?",
            "hi": "ट्रैक्टर खरीद अनुदान के लिए पात्रता मानदंड क्या हैं?",
            "bn": "ট্রাক্টর কেনার অনুদানের জন্য যোগ্যতার মাপকাঠি কী?",
            "ta": "டிராக்டர் வாங்குவதற்கான மானியத்திற்கான தகுதி வரம்புகள் என்ன?"
        },
        # --- Status complaint (P11 - P20) ---
        {
            "id": "P11", "intent": "Status complaint",
            "en": "Does the cold storage subsidy cover small fish vendors?",
            "hi": "क्या कोल्ड स्टोरेज सब्सिडी छोटे मछली विक्रेताओं को कवर करती है?",
            "bn": "কোল্ড স্টোরেজ ভর্তুকি কি ছোট মাছ বিক্রেতাদের অন্তর্ভুক্ত করে?",
            "ta": "குளிர்பதனக் கிடங்கு மானியம் சிறு மீன் வியாபாரிகளுக்கும் பொருந்துமா?"
        },
        {
            "id": "P12", "intent": "Status complaint",
            "en": "My boat engine subsidy is still pending after six months.",
            "hi": "मेरी नाव के इंजन की सब्सिडी छह महीने बाद भी लंबित है।",
            "bn": "ছয় মাস পরও আমার নৌকার ইঞ্জিনের ভর্তুকি বকেয়া আছে।",
            "ta": "ஆறு மாதங்களுக்குப் பிறகும் எனது படகு இயந்திர மானியம் நிலுவையில் உள்ளது."
        },
        {
            "id": "P13", "intent": "Status complaint",
            "en": "My fertilizer subsidy voucher failed biometric verification at the store.",
            "hi": "दुकान पर मेरा उर्वरक सब्सिडी वाउचर बायोमेट्रिक सत्यापन में विफल रहा।",
            "bn": "দোকানে আমার সার ভর্তুকি ভাউচার বায়োমেট্রিক যাচাইকরণে ব্যর্থ হয়েছে।",
            "ta": "கடையில் எனது உர மானிய வவுச்சர் பயோமெட்ரிக் சரிபார்ப்பில் தோல்வியடைந்தது."
        },
        {
            "id": "P14", "intent": "Status complaint",
            "en": "Flood damage compensation has not been disbursed to our village yet.",
            "hi": "हमारे गांव को बाढ़ क्षति मुआवजा अभी तक वितरित नहीं किया गया है।",
            "bn": "আমাদের গ্রামে এখনও বন্যার ক্ষতিপূরণ বিতরণ করা হয়নি।",
            "ta": "எங்கள் கிராமத்திற்கு வெள்ள நிவாரண இழப்பீடு இன்னும் வழங்கப்படவில்லை."
        },
        {
            "id": "P15", "intent": "Status complaint",
            "en": "My agricultural electricity bill does not reflect the state tariff waiver.",
            "hi": "मेरे कृषि बिजली बिल में राज्य टैरिफ छूट नहीं दिख रही है।",
            "bn": "আমার কৃষি বিদ্যুৎ বিলে সরকারি শুল্ক ছাড় প্রতিফলিত হয়নি।",
            "ta": "எனது விவசாய மின்சாரக் கட்டணத்தில் மாநில கட்டண விலக்கு குறிப்பிடப்படவில்லை."
        },
        {
            "id": "P16", "intent": "Status complaint",
            "en": "The subsidy amount credited to my account is less than approved.",
            "hi": "मेरे खाते में जमा सब्सिडी राशि स्वीकृत राशि से कम है।",
            "bn": "আমার অ্যাকাউন্টে জমা হওয়া ভর্তুকির পরিমাণ অনুমোদিত পরিমাণের চেয়ে কম।",
            "ta": "எனது கணக்கில் வரவு வைக்கப்பட்ட மானியத் தொகை அனுமதிக்கப்பட்டதை விட குறைவாக உள்ளது."
        },
        {
            "id": "P17", "intent": "Status complaint",
            "en": "My diesel subsidy claim for last month was rejected without reason.",
            "hi": "पिछले महीने का मेरा डीजल सब्सिडी दावा बिना किसी कारण के खारिज कर दिया गया।",
            "bn": "গত মাসের আমার ডিজেল ভর্তুকির দাবি বিনা কারণে বাতিল করা হয়েছে।",
            "ta": "கடந்த மாதத்திற்கான எனது டீசல் மானியக் கோரிக்கை காரணமின்றி நிராகரிக்கப்பட்டது."
        },
        {
            "id": "P18", "intent": "Status complaint",
            "en": "The automated weather station in our block is recording incorrect rainfall data.",
            "hi": "हमारे ब्लॉक का स्वचालित मौसम स्टेशन गलत वर्षा डेटा रिकॉर्ड कर रहा है।",
            "bn": "আমাদের ব্লকের স্বয়ংক্রিয় আবহাওয়া কেন্দ্র ভুল বৃষ্টির তথ্য রেকর্ড করছে।",
            "ta": "எங்கள் வட்டாரத்தில் உள்ள தானியங்கி வானிலை நிலையம் தவறான மழைப்பொழிவு தரவை பதிவு செய்கிறது."
        },
        {
            "id": "P19", "intent": "Status complaint",
            "en": "My crop insurance survey has been postponed repeatedly by field agents.",
            "hi": "फील्ड एजेंटों द्वारा मेरे फसल बीमा सर्वेक्षण को बार-बार स्थगित किया गया है।",
            "bn": "ফিল্ড এজেন্টদের দ্বারা আমার ফসল বীমা জরিপ বারবার পিছিয়ে দেওয়া হয়েছে।",
            "ta": "கள முகவர்களால் எனது பயிர் காப்பீட்டு ஆய்வு மீண்டும் மீண்டும் ஒத்திவைக்கப்பட்டுள்ளது."
        },
        {
            "id": "P20", "intent": "Status complaint",
            "en": "The solar pump installation company abandoned the site without wiring.",
            "hi": "सोलर पंप लगाने वाली कंपनी बिना वायरिंग किए ही साइट छोड़कर चली गई।",
            "bn": "সৌর পাম্প স্থাপনকারী সংস্থা ওয়্যারিং ছাড়াই কাজটি ফেলে রেখে চলে গেছে।",
            "ta": "சூரிய பம்ப் நிறுவும் நிறுவனம் வயரிங் செய்யாமல் இடத்தை விட்டுச் சென்றுவிட்டது."
        },
        # --- Office lookup (P21 - P30) ---
        {
            "id": "P21", "intent": "Office lookup",
            "en": "Which office issues a fishing licence?",
            "hi": "मछली पकड़ने का लाइसेंस कौन सा कार्यालय जारी करता है?",
            "bn": "কোন অফিস মাছ ধরার লাইসেন্স দেয়?",
            "ta": "மீன்பிடி உரிமத்தை எந்த அலுவலகம் வழங்குகிறது?"
        },
        {
            "id": "P22", "intent": "Office lookup",
            "en": "Where is the nearest veterinary dispensary for cattle health checks?",
            "hi": "मवेशियों के स्वास्थ्य परीक्षण के लिए निकटतम पशु औषधालय कहाँ है?",
            "bn": "গবাদি পশুর স্বাস্থ্য পরীক্ষার জন্য নিকটতম পশু চিকিৎসালয় কোথায়?",
            "ta": "கால்நடை பரிசோதனைக்கான அருகிலுள்ள கால்நடை மருந்தகம் எங்குள்ளது?"
        },
        {
            "id": "P23", "intent": "Office lookup",
            "en": "Who is the assistant director of agriculture in our taluk headquarters?",
            "hi": "हमारे तालुका मुख्यालय में कृषि सहायक निदेशक कौन हैं?",
            "bn": "আমাদের মহকুমা সদরে সহকারী কৃষি কর্মকর্তা কে?",
            "ta": "நமது தாலுகா தலைமையகத்தில் உள்ள வேளாண்மை உதவி இயக்குநர் யார்?"
        },
        {
            "id": "P24", "intent": "Office lookup",
            "en": "Where can I submit my soil sample for free testing?",
            "hi": "मैं मुफ्त जांच के लिए मिट्टी का नमूना कहाँ जमा कर सकता हूँ?",
            "bn": "বিনামূল্যে পরীক্ষার জন্য আমি মাটির নমুনা কোথায় জমা দিতে পারি?",
            "ta": "இலவச பரிசோதனைக்காக மண் மாதிரியை எங்கு சமர்ப்பிக்கலாம்?"
        },
        {
            "id": "P25", "intent": "Office lookup",
            "en": "What are the working hours of the district horticulture office on Saturdays?",
            "hi": "शनिवार को जिला बागवानी कार्यालय के कार्य घंटे क्या हैं?",
            "bn": "শনিবার জেলা উদ্যানপালন অফিসের কাজের সময় কী?",
            "ta": "சனிக்கிழமைகளில் மாவட்ட தோட்டக்கலை அலுவலகத்தின் வேலை நேரம் என்ன?"
        },
        {
            "id": "P26", "intent": "Office lookup",
            "en": "Which counter verifies land ownership papers for crop loans?",
            "hi": "फसल ऋण के लिए भूमि स्वामित्व दस्तावेजों का सत्यापन किस काउंटर पर होता है?",
            "bn": "ফসল ঋণের জন্য জমির মালিকানার নথি কোন কাউন্টারে যাচাই করা হয়?",
            "ta": "பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?"
        },
        {
            "id": "P27", "intent": "Office lookup",
            "en": "Where can farmers register complaints regarding substandard pesticide quality?",
            "hi": "किसान घटिया कीटनाशक गुणवत्ता के संबंध में शिकायत कहाँ दर्ज करा सकते हैं?",
            "bn": "নিম্নমানের কীটনাশক নিয়ে কৃষকরা কোথায় অভিযোগ দায়ের করতে পারেন?",
            "ta": "தரமற்ற பூச்சிக்கொல்லிகள் குறித்து விவசாயிகள் எங்கு புகார் பதிவு செய்யலாம்?"
        },
        {
            "id": "P28", "intent": "Office lookup",
            "en": "Who is the contact officer for coastal cyclone compensation?",
            "hi": "तटीय चक्रवात मुआवजे के लिए संपर्क अधिकारी कौन हैं?",
            "bn": "উপকূলীয় ঘূর্ণিঝড়ের ক্ষতিপূরণের জন্য যোগাযোগের কর্মকর্তা কে?",
            "ta": "கடலோர புயல் இழப்பீட்டிற்கான தொடர்பு அதிகாரி யார்?"
        },
        {
            "id": "P29", "intent": "Office lookup",
            "en": "Where is the regional warehouse for subsidized organic fertilizers located?",
            "hi": "सब्सिडी वाले जैविक उर्वरकों का क्षेत्रीय गोदाम कहाँ स्थित है?",
            "bn": "ভর্তুকিযুক্ত জৈব সারের আঞ্চলিক গুদাম কোথায় অবস্থিত?",
            "ta": "மானிய விலையிலான இயற்கை உரங்களுக்கான பிராந்திய கிடங்கு எங்கு அமைந்துள்ளது?"
        },
        {
            "id": "P30", "intent": "Office lookup",
            "en": "Which centre conducts free training on organic farming?",
            "hi": "जैविक खेती पर निःशुल्क प्रशिक्षण कौन सा केंद्र आयोजित करता है?",
            "bn": "জৈব চাষের উপর বিনামূল্যে প্রশিক্ষণ কোন কেন্দ্র পরিচালনা করে?",
            "ta": "இயற்கை விவசாயம் குறித்த இலவச பயிற்சியை எந்த மையம் நடத்துகிறது?"
        }
    ]
    
    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)
    print(f"Generated parallel dataset at {output_path} with shape {df.shape}")
    return df

if __name__ == "__main__":
    generate_dataset()
