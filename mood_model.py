from textblob import TextBlob
from ytmusicapi import YTMusic
import random
import re

# YouTube Music API
ytmusic = YTMusic()

def is_turkish_text(text):
    """Metnin Türkçe olup olmadığını kontrol eder"""
    turkish_chars = ['ç', 'ğ', 'ı', 'ö', 'ş', 'ü', 'Ç', 'Ğ', 'İ', 'Ö', 'Ş', 'Ü']
    turkish_words = ['ben', 'sen', 'bir', 'bu', 'şu', 've', 'ile', 'için', 'gibi', 
                     'çok', 'çünkü', 'ama', 'fakat', 'hissediyorum', 'bugün', 'değil']
    
    text_lower = text.lower()
    has_turkish_char = any(char in text for char in turkish_chars)
    has_turkish_word = any(word in text_lower for word in turkish_words)
    
    return has_turkish_char or has_turkish_word

def predict_mood(text):
    """Metinden duygu analizi yaparak ruh halini belirler - 9 DUYGU"""
    
   
    mood_keywords = {
        "mutlu": ['mutlu', 'güzel', 'harika', 'muhteşem', 'mükemmel', 'iyi', 
                 'sevindim', 'neşeli', 'keyifli', 'eğlenceli', 'şahane', 'süper', 
                 'mutluyum', 'seviyorum', 'sevinçli', 'gülüyorum', 'mutluluk'],
        
        "üzgün": ['üzgün', 'kötü', 'berbat', 'mutsuz', 'hüzünlü', 'kırık',
                 'ağlamak', 'acı', 'yalnız', 'üzülüyorum', 'depresif', 
                 'canım sıkkın', 'kırgın', 'dertli', 'ağlıyorum', 'gözyaşı'],
        
        "kızgın": ['kızgın', 'sinirli', 'öfkeli', 'hiddetli', 'deli', 'çileden',
                  'bıktım', 'sinirim bozuk', 'deliriyorum', 'çok sinirliyim', 
                  'kudurdum', 'dayanamıyorum', 'öfkeleniyorum', 'tiksiniyorum'],
        
        "romantik": ['aşık', 'sevgili', 'sevgilim', 'aşkım', 'romantik', 'öpücük',
                    'sarılmak', 'özledim', 'seni seviyorum', 'kalbim', 'romantizm',
                    'aşk', 'tutkunum', 'canım', 'tatlım', 'hayatım'],
        
        "enerjik": ['enerjik', 'heyecanlı', 'coşkulu', 'zinde', 'dinç', 'güçlüyüm',
                   'motive', 'motiveyim', 'hazırım', 'yapabilirim', 'güçlü',
                   'enerji dolu', 'hareketli', 'tempolu', 'aktif', 'canlı'],
        
        "sakin": ['sakin', 'huzurlu', 'dingin', 'rahat', 'sessiz', 'huzur',
                 'rahatım', 'dinlenmek', 'rahatlamak', 'meditasyon', 'dinleniyorum',
                 'huzurluyum', 'yavaş', 'yumuşak', 'sükûnet'],
        
        "stresli": ['stresli', 'endişeli', 'kaygılı', 'gergin', 'tedirgin', 
                   'yorgun', 'bitkin', 'bunalmış', 'sıkışmış', 'baskı altında',
                   'yorgunum', 'tükenmiş', 'başım ağrıyor', 'sınavım var', 'iş yoğun'],
        
        "heyecanlı": ['heyecanlı', 'heyecan', '흥분', 'sabırsız', 'bekleyemiyorum',
                     'meraklı', 'coşkulu', 'çok heyecanlıyım', 'heyecanlandım',
                     'ateşliyim', 'tutkulu', 'istekliyim', 'umutlu'],
        
        "nostaljik": ['nostaljik', 'özlem', 'geçmiş', 'hatıra', 'anı', 'eskiden',
                     'özledim', 'hatırlıyorum', 'o günler', 'geçmişe dönmek',
                     'eski günler', 'anılar', 'eskiyi özledim', 'dün gibi']
    }
    
    text_lower = text.lower()
    
    
    mood_scores = {}
    for mood, keywords in mood_keywords.items():
        score = sum(1 for word in keywords if word in text_lower)
        mood_scores[mood] = score
    
    # En yüksek skora sahip duyguyu bul
    max_score = max(mood_scores.values())
    
    if max_score > 0:
        
        for mood, score in mood_scores.items():
            if score == max_score:
                return mood
    
    if is_turkish_text(text):
        sentiment = TextBlob(text).sentiment.polarity
        if sentiment > 0.3:
            return "mutlu"
        elif sentiment < -0.3:
            return "üzgün"
        elif -0.1 <= sentiment <= 0.1:
            return "sakin"
        else:
            return "belirsiz"
    else:
        
        sentiment = TextBlob(text).sentiment.polarity
        if sentiment > 0.2:
            return "mutlu"
        elif sentiment < -0.2:
            return "üzgün"
        else:
            return "belirsiz"

def get_random_song(mood):
    mood_queries = {
        "mutlu": [
            "mutlu türkçe şarkılar", "neşeli türkçe müzik", "eğlenceli türkçe pop",
            "türkçe dans şarkıları", "hareketli türkçe şarkılar", "türkçe parti müzikleri",
            "enerjik türkçe pop", "pozitif türkçe müzik", "türkçe hareketli müzik"
        ],
        
        "üzgün": [
            "hüzünlü türkçe şarkılar", "üzgün türkçe müzik", "ağlatan türkçe şarkılar",
            "duygusal türkçe baladlar", "türkçe ayrılık şarkıları", "melankolik türkçe müzik",
            "türkçe slow şarkılar", "yalnızlık türkçe şarkılar", "türkçe hüzünlü baladlar"
        ],
        
        "kızgın": [
            "sert türkçe şarkılar", "güçlü türkçe rock", "türkçe rock müzik",
            "enerjik türkçe rock", "türkçe metal şarkılar", "agresif türkçe müzik",
            "türkçe rap şarkılar", "sert türkçe rap", "öfkeli türkçe şarkılar"
        ],
        
        "romantik": [
            "romantik türkçe şarkılar", "aşk şarkıları türkçe", "sevgiliye türkçe şarkılar",
            "türkçe aşk baladları", "romantik türkçe pop", "duygusal aşk şarkıları",
            "türkçe sevgi şarkıları", "özlem türkçe şarkılar", "romantik türkçe slow"
        ],
        
        "enerjik": [
            "enerjik türkçe şarkılar", "tempolu türkçe müzik", "hareketli türkçe pop",
            "türkçe workout şarkılar", "motivasyon türkçe müzik", "güçlü türkçe şarkılar",
            "hızlı türkçe pop", "türkçe dans müziği", "dinamik türkçe şarkılar"
        ],
        
        "sakin": [
            "sakin türkçe şarkılar", "huzurlu türkçe müzik", "rahatlatıcı türkçe şarkılar",
            "akustik türkçe müzik", "türkçe slow pop", "yumuşak türkçe şarkılar",
            "dinlendirici türkçe müzik", "türkçe akustik baladlar", "hafif türkçe pop"
        ],
        
        "stresli": [
            "rahatlatıcı türkçe şarkılar", "sakinleştirici türkçe müzik", "huzur veren türkçe şarkılar",
            "türkçe meditasyon müziği", "sessiz türkçe şarkılar", "yumuşak türkçe baladlar",
            "türkçe rahatlama müziği", "dingin türkçe şarkılar", "stres azaltan türkçe müzik"
        ],
        
        "heyecanlı": [
            "heyecanlı türkçe şarkılar", "coşkulu türkçe müzik", "ateşli türkçe pop",
            "tutkulu türkçe şarkılar", "enerjik türkçe dans", "hareketli türkçe müzik",
            "tempolu türkçe pop", "dinamik türkçe şarkılar", "canlı türkçe müzik"
        ],
        
        "nostaljik": [
            "nostaljik türkçe şarkılar", "eski türkçe pop", "90lar türkçe şarkılar",
            "2000ler türkçe pop", "klasik türkçe şarkılar", "hatıra türkçe müzik",
            "eski türkçe slow şarkılar", "geçmişten türkçe şarkılar", "retro türkçe pop"
        ],
        
        "belirsiz": [
            "popüler türkçe şarkılar", "türkçe pop müzik", "türkçe hit şarkılar",
            "türkçe müzik", "güncel türkçe şarkılar", "trend türkçe müzik"
        ]
    }
    
    
    queries = mood_queries.get(mood, ["popüler türkçe şarkılar"])
    
    
    query = random.choice(queries)
    
    random_limit = random.randint(60, 100)
    
    try:
        # YouTube Music'ten arama yap
        print(f"🔍 YouTube Music'te aranıyor: '{query}' (Limit: {random_limit})")
        search_results = ytmusic.search(query, filter="songs", limit=random_limit)
        
        if not search_results or len(search_results) < 5:
            print("❌ Yeterli sonuç bulunamadı, başka bir terimle deneniyor...")
            query = random.choice(queries)
            random_limit = random.randint(60, 100)
            search_results = ytmusic.search(query, filter="songs", limit=random_limit)
        
        if not search_results:
            print("❌ Hala sonuç yok, genel arama yapılıyor...")
            query = "türkçe pop şarkılar"
            search_results = ytmusic.search(query, filter="songs", limit=100)
        
        if not search_results:
            print("❌ Hiç sonuç bulunamadı!")
            return None
        
        start_index = random.randint(0, max(0, len(search_results) - 20))
        end_index = min(start_index + 20, len(search_results))
        selected_pool = search_results[start_index:end_index]
        
        selected_song = random.choice(selected_pool)
        
        
        title = selected_song.get('title', 'Bilinmeyen Şarkı')
        artists = selected_song.get('artists', [])
        video_id = selected_song.get('videoId', '')
        
        thumbnails = selected_song.get('thumbnails', [])
        thumbnail = thumbnails[-1].get('url', '') if thumbnails else ''
        
        if artists:
            artist_names = ', '.join([artist['name'] for artist in artists])
        else:
            artist_names = 'Bilinmeyen Sanatçı'
        
        song_data = {
            'title': title,
            'artist': artist_names,
            'video_id': video_id,
            'link': f"https://music.youtube.com/watch?v={video_id}" if video_id else None,
            'youtube_link': f"https://www.youtube.com/watch?v={video_id}" if video_id else None,
            'thumbnail': thumbnail,
            'query': query,
            'language': 'Türkçe'
        }
        
        print(f"✅ Şarkı bulundu: {title} - {artist_names} (Türkçe) [Index: {start_index}-{end_index}]")
        return song_data
    
    except Exception as e:
        print(f"❌ YouTube Music API Hatası: {e}")
        return None