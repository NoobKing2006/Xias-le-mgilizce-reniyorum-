import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
lvl = input("Zorluk seviyesi seçin (kolay, orta, zor yada imkansız): ").lower()
seviyeye_göre_kelimeler = {
    "kolay": ["kedi", "köpek", "elma", "süt", "güneş"],
    "orta": ["muz", "okul", "arkadaş", "pencere", "sarı"],
    "zor": ["teknoloji", "üniversite", "bilgi", "telaffuz", "hayal"],
    "imkansız":["extraterrestrial","otorhinolaryngologist","unadulterated","handkerchief","precocious "]
}
puan = 0
kelime = random.choice(seviyeye_göre_kelimeler[lvl])
duration = 5
sample_rate = 44100
print(f"Lütfen aşağıdaki kelimeyi Türkçe telaffuz edin: {kelime}")
print("Şimdi Konuşmaya başla!")
recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
sd.wait()
wav.write('kayit.wav', sample_rate, recording)
print("Kayıt tamamlandı, şimdi işleniyor...")
recognizer = sr.Recognizer()
with sr.AudioFile('kayit.wav') as source:
    audio = recognizer.record(source=source)

try:
    text = recognizer.recognize_google(audio, language='en-US')
    laguange = "tr"
    translator = Translator()
    translated = translator.translate(text=text,dest=laguange)
    print("Tanımlanan Metin: " + text)
except sr.UnknownValueError:
    print("Konuşma tanınamadı.")
except sr.RequestError as e:
    print(f"Hizmet hatası: {e}")




for i in range(1):
    if kelime.lower() == translated.text.lower():
        print("YES BE! Doğru kelimeyi söyledin! VUHHUU!:D")
        if lvl == "kolay":
            puan += 5
        elif lvl == "orta":
            puan += 10 
        elif lvl == "zor":
            puan += 15
        else:
            puan += 25
        print(f"Toplam Puanınız: {puan}")
    else:
        print(f"Aga Be... :( Doğru kelime buydu knk ya {kelime}, Ama sen bunu dedin:( {text}. Maalesef... Maalesef Oyun Bitti.")