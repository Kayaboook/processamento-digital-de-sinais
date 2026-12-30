import sounddevice as sd
from scipy.io.wavfile import write

fs = 44100
tempo = 8# segundos
print("A Gravar...")
audio = sd.rec(int(tempo * fs), samplerate=fs, channels=1, dtype='int16')
sd.wait()  # Espera até terminar
write('daizi_kaya.wav', fs, audio)
print("Concluído")
