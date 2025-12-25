import sounddevice as sd
import wavio
import speech_recognition as sr
from gtts import gTTS
from playsound3 import playsound
import os
import webbrowser as web
import random
import time
from datetime import datetime
import json

def record_audio(filename="ses.wav", duration=4, fs=44100):
    print("🎤 Dinliyorum...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    wavio.write(filename, recording, fs, sampwidth=2)
    print("✅ Kayıt tamamlandı.")

    return filename

def recognize_audio(file):
    r = sr.Recognizer()
    with sr.AudioFile(file) as source:
        audio = r.record(source)
        try:
            text = r.recognize_google(audio, language="tr-TR")
            print("🗣️ Sen dedin ki:", text)
            return text.lower()
        except sr.UnknownValueError:
            print("❌ Sesi anlayamadım.")
            return ""
        except sr.RequestError:
            print("⚠️ İnternet bağlantısı yok veya servis erişilemedi.")
            return ""

def speak(text):
    tts = gTTS(text=text, lang="tr")
    tts.save("voice.mp3")
    playsound("voice.mp3")
    os.remove("voice.mp3")

def delete_audio_file(filename):
    if os.path.exists(filename):
        try:
            os.remove(filename)
        except Exception as e:
            print()

def record_voice(filename="query.wav", duration=4, fs=44100):
    print("🔎 Ne aramamı istersiniz? Dinliyorum...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    wavio.write(filename, recording, fs, sampwidth=2)

    r = sr.Recognizer()
    with sr.AudioFile(filename) as source:
        audio = r.record(source)
        try:
            text = r.recognize_google(audio, language="tr-TR")
            print("🔍 Aranacak ifade:", text)
            return text.lower()
        except:
            print("❌ Arama ifadesini anlayamadım.")
            return ""

def yukı():
    while True:
        file = record_audio()
        command = recognize_audio(file)

        if "selam yuki" == command or "merhaba yuki" == command:
            selechi = ["selam","sanada selam aşkım","selam hayatım","sanada selam canım","merhaba ali"]
            selechi = random.choice(selechi)
            speak(selechi)

        elif "yuki nasılsın" == command or "nasılsın yuki" == command or "hey yuki nasılsın" == command:
            how_are_you = ["iyim sen nasılsın aşkım","iyim iyi olalım aşkım sen nasılsın","bir az keyıfim yok bu aralar","iyi sen canımın içi hehehe"]
            selec_how_are_you = random.choice(how_are_you)
            speak(selec_how_are_you)

        elif "teşekkürler yuki" == command or "yuki teşekkürler" == command:
            speak("Rica ederim")

        elif "google'da ara" == command:
            speak("Ne aramamı istersiniz!")
            google_src = record_voice()
            google_url = "https://www.google.com/search?q={}".format(google_src)
            web.get().open(google_url)
            speak("{} Için Google da bulabildiklerim şunlar".format(google_src))

        elif "müzik ara" == command or "müzik aç" == command:
            music = ["müziği açıyorum iyi dinlemeler aşkım","müziği açıyorum hayatım","müziği açıyorum biricik sevgilim","müziği açıyorum aşkım","müziği açıyorum iyi dinlemeler dilerim benim minoşum","tamam müziği açıyorum iyi dinlemeler yanağın dan öptüm"]
            music = random.choice(music)
            speak(music)
            musıcName = record_voice()
            time.sleep(3)
            musıc_url = "https://www.youtube.com/results?search_query={}".format(musıcName)
            web.get().open_new(musıc_url)
            speak("{} için Youtube müzik de bulabildiklerim şunlar.".format(musıcName))

        elif "uygulama aç" == command:
            speak("hangi uygulama'yı açmamı istersin canım")
            pogram_voice = record_voice()

            if pogram_voice == "steam":
                os.startfile("Steam.exe")

            if pogram_voice == "dicord":
                os.startfile("discord.exe")

            elif pogram_voice == "google chrome":
                os.startfile("chrome.exe")

            else:
                speak("tekrar edermisiniz.")
        
            # saat kodları eklenecek...

        elif "yuki not et" == command or "not al yuki" == command:
            speak("dosya adı ne olsun canım")
            not_file = record_voice() + ".txt"
            speak("Ne not etmemi istiyorsun söyle canımın içi")
            endfile = record_voice()
            file = open(not_file, "w", encoding="utf-8")
            file.writelines(endfile)
            speak("not etme işlemi başarıyla gerçekleştirildi canım")

        elif "yuki anime sitelerini aç" == command or "yuki anime sitesi' aç" == command:
            anime_voice = [
                "hangilerini açmamı istersiniz.",
                "hangi siteyi tercih edersiniz.",
                "bana şu siteler den birini açmamı söyliye bilirsin 1 open anime 2 animecik 3 anizm bunlar dan birini seçebilirsin."
            ]

            anime_voice = random.choice(anime_voice)
            speak(anime_voice)
            anime_voice = record_voice()

            if anime_voice == "open anime":
                speak(anime_voice + "yi açıyorum")
                web.get().open("https://openani.me/")
            
            elif anime_voice == "animeler":
                web.get().open("https://animecix.tv/")
                speak(anime_voice + "'ri açıyorum")

            elif anime_voice == "anizm":
                web.get().open("https://anizm.net/")
                speak("anizm'mi açıyorum")

        elif "hangi gündeyiz" == command:
            today = time.strftime("%A")
            today.capitalize()
            
            if today == "Sunday":
                today = "bu gün günlerden Pazar"

            elif today == "Monday":
                today = "bu gün günlerden Pazartesi"

            elif today == "Tueaday":
                today = "bu gün günlerden Salı"

            elif today == "Wednesday":
                today = "bu gün günlerden Çarşamba"

            elif today == "Thursday":
                today = "bu gün günlerden Perşembe"

            elif today == "Friday":
                today = "bu gün günlerden Cuma"

            elif today == "Saturday":
                today = "bu gün günlerden Cumartesi"

            elif today == "Sunday":
                today = "bu gün günlerden Pazar"
                
            speak(today)

        # elif "sayaç başlat" == command:
        #     cevap = [
        #         "şu kadar geri sayım başlatıyorum aşkım",
        #         "geri sayıma hemen başlıyorum hayatım",
        #     ]

        #     cevap = random.choice(cevap)

        #     speak("Kaç saniyelik sayaç başlatmamı istersin aşkım?")
        #     sayac_cevap = record_voice()

        #     sayilar = re.findall(r"+", sayac_cevap)

        #     if sayilar:
        #         sure = int(sayilar[0])
        #         speak(f"{sure + cevap}")
        #         for i in range(sure, 0, -1):
        #             print(f"⏳ {i}")
        #             time.sleep(1)
        #         speak("Süre doldu aşkım")
        #     else:
        #         speak("Sayıyı anlayamadım, tekrar söyler misin canım?")

        elif "bugünlük yeter yuki" == command or "görüşürüz aşkım" == command or "görüşürüz" == command:
            bay = ["Görüşürüz canımın içi","Görüşürüz hayatım","Görüşürüz seni seviyorum aliGameAz","Görüşürüz aşkım","Görüşürüz aşkım kendine iyi bak","Görüşürüz aşkım kendine iyi bak benim minoşum","Öptüm","Görüşürüz bitanem","Görüşürüz benim biriçik aşkım"]
            bay = random.choice(bay)
            speak(bay)
            delete_audio_file("ses.wav")
            delete_audio_file("query.wav")
            exit()

        else:
            print("Ne söylediğini düyamıyorum lütfen tekrar dan ne istediğini söyler misin.")

        delete_audio_file("ses.wav")
        delete_audio_file("query.wav")

if __name__ == "__main__":
    yukı()