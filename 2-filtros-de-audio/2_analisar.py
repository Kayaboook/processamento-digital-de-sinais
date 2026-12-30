import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile


fs, audio = wavfile.read("daizi_kaya.wav")


if len(audio.shape) > 1:
    audio = audio[:, 0]


audio = audio.astype(float)


N = len(audio)


t = np.arange(N) / fs



plt.figure(figsize=(12, 4))
plt.plot(t, audio)
plt.title("Sinal de áudio no domínio do tempo")
plt.xlabel("Tempo [s]")
plt.ylabel("Amplitude")
plt.grid()
plt.tight_layout()
plt.show()


X = np.fft.fft(audio)
X_mag = np.abs(X) / N
f = np.fft.fftfreq(N, d=1/fs)

metade = N // 2
f = f[:metade]
X_mag = X_mag[:metade]


X_mag[1:] = 2 * X_mag[1:]


X_db = 20 * np.log10(X_mag + 1e-10)

plt.figure(figsize=(12, 4))
plt.plot(f, X_db, color='red', linewidth=0.5) 
plt.title("Espectro de magnitude normalizado em dB")
plt.xlabel("Frequência [Hz]")
plt.ylabel("Magnitude [dB]")
plt.xlim(0, 5000)
plt.ylim(-80, 60)
plt.grid()
plt.tight_layout()
plt.show()