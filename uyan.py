import speech_recognition as sr
import subprocess
import time
import os
os.environ["GEMINI_API_KEY"] = ""

JARVIS_PATH = r"C:\Users\celil\OneDrive\Desktop\Mark-XXXIX-main"
r = sr.Recognizer()

# Dinleme hassasiyetini ve hızını artırıyoruz (Çökme hatası düzeltildi!)
r.non_speaking_duration = 0.3  # <-- Python'ı çökertmemesi için eklenen dengeleyici
r.pause_threshold = 0.4
r.energy_threshold = 400

print(">>> [SİSTEM] Mikrofon kalibre ediliyor, lutfen 1 saniye sessiz kalin... <<<")

with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source, duration=1)
    print(">>> Kesintisiz Gizli Casus Devrede. Seslenmeniz yeterli. <<<")
    
    while True:
        try:
            # Sadece 4 saniyelik cümleleri dinle ve hızlıca işle
            audio = r.listen(source, timeout=5, phrase_time_limit=4)
            text = r.recognize_google(audio, language="tr-TR").lower()
            print(f"Duyulan ses: {text}")
            
            text_temiz = text.strip()
            
            # TETİKLEYİCİLER: Sadece "Jarvis" demen bile artık yeterli!
            tetikleyiciler = ["jarvis", "servis", "jervis", "carvis", "şarvis", "ceviz", "charles", "wake up", "veyk ap", "uyan"]
            
            if any(kelime in text_temiz for kelime in tetikleyiciler):
                print(">>> Sifre onaylandi! Jarvis baslatiliyor... <<<")
                os.chdir(JARVIS_PATH)
                
                # Yeni pencereyi kusursuz ve görünür şekilde ekrana fırlatan komut
                subprocess.Popen('start cmd /k "python main.py"', shell=True)
                
                # Ana beyin mikrofonu kullanabilsin diye nöbetçiyi 8 saniye dinlenmeye al
                time.sleep(8)
                print(">>> Casus tekrar dinlemede... <<<")
                
        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            pass
        except Exception as e:
            pass