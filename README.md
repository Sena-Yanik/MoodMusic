# 🎧 MoodMusic – Ruh Haline Göre Şarkı Öneri Uygulaması

MoodMusic, kullanıcının yazdığı metni analiz ederek ruh halini belirleyen ve bu duyguya uygun **YouTube Music** şarkılarını öneren bir **Flask tabanlı web uygulamasıdır**.  
Uygulama, metin duygu analizi, Türkçe dil tespiti ve dinamik müzik önerilerini birleştirir.

---

## 🚀 Özellikler

- 🧠 **Duygu Analizi:** Metin içeriğini analiz ederek 9 farklı ruh halinden birini tahmin eder.  
- 🎵 **Şarkı Önerisi:** Tahmin edilen duyguya göre YouTube Music’ten rastgele şarkılar getirir.  
- 🇹🇷  **Türkçe Dil Desteği:** Türkçe ve İngilizce metinleri algılar.  
- 💬 **Geribildirim:** Boş girişlerde veya bağlantı hatalarında kullanıcıyı bilgilendirir.  
- 🌐 **Basit Arayüz:** `index.html`, `result.html` ve `style.css` ile sade, kullanıcı dostu bir arayüz.

---

## 🧩 Kullanılan Teknolojiler

| Katman | Teknoloji |
|--------|------------|
| Backend | Flask (Python) |
| NLP | TextBlob |
| API | YTMusic API |
| Frontend | HTML5, CSS3 |
| Framework | Jinja2 (Flask Template Engine) |

---

## 💡 Nasıl Çalışır?

1. Kullanıcı, ana sayfadaki metin kutusuna ruh halini yansıtan bir cümle yazar.  
2. `mood_model.py` dosyasındaki `predict_mood()` fonksiyonu metni analiz eder ve duyguyu belirler.  
3. Belirlenen duyguya göre `get_random_song()` fonksiyonu YouTube Music üzerinden uygun şarkıları arar.  
4. Bulunan rastgele bir şarkı `result.html` sayfasında başlık, sanatçı ve görseliyle birlikte gösterilir.

---

## 🧠 Desteklenen Ruh Halleri

- 😊 **Mutlu**
- 😢 **Üzgün**
- 😡 **Kızgın**
- 💘 **Romantik**
- ⚡ **Enerjik**
- 🧘 **Sakin**
- 😰 **Stresli**
- 🤩 **Heyecanlı**
- 🕰️ **Nostaljik**

---

## ⚙️ Kurulum

### 1. Gerekli kütüphaneleri yükleyin
```bash
pip install flask textblob ytmusicapi
```


## 🔗 İletişim

👩‍💻 **Sena Yanık**  
💼 [LinkedIn Profilim](https://www.linkedin.com/in/sena-yan%C4%B1k-03036327b/)
