from flask import Flask, render_template, request, flash, redirect, url_for
from mood_model import predict_mood, get_random_song

app = Flask(__name__)
app.secret_key = 'soundmood_secret_key_2024'  
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    user_input = request.form.get('text', '').strip()
    
    # Boş input kontrolü
    if not user_input:
        flash('Lütfen bir şeyler yaz!', 'error')
        return redirect(url_for('home'))
    
    
    mood = predict_mood(user_input)
    print(f"🎭 Tespit edilen ruh hali: {mood}") #mood tahmini
    
    
    song = get_random_song(mood)
    
    #şarkı bulunamazsa tekrar dener
    max_retries = 3
    retry_count = 0
    
    while song is None and retry_count < max_retries:
        print(f"🔄 Tekrar deneniyor... ({retry_count + 1}/{max_retries})")
        song = get_random_song(mood)
        retry_count += 1
    
   
    if song is None:
        flash('Şu anda şarkı önerisi yapılamıyor. Lütfen daha sonra tekrar dene.', 'error')
        return redirect(url_for('home'))
    
    return render_template('result.html', mood=mood, song=song)

if __name__ == "__main__":
    app.run(debug=True)