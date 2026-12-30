import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy import signal


fs, audio = wavfile.read("daizi_kaya.wav")
if len(audio.shape) > 1:
    audio = audio[:, 0]
audio = audio.astype(float)

fc = 3400
fc_norm = fc / (fs / 2)
t = np.arange(len(audio)) / fs


b_butter, a_butter = signal.butter(5, fc_norm, btype='low', analog=False, output='ba')
b_cheby,  a_cheby  = signal.cheby1(5, 3, fc_norm, btype='low', analog=False, output='ba')
b_ellip,  a_ellip  = signal.ellip(5, 3, 60, fc_norm, btype='low', analog=False, output='ba')

audio_butter = signal.filtfilt(b_butter, a_butter, audio)
audio_cheby  = signal.filtfilt(b_cheby,  a_cheby,  audio)
audio_ellip  = signal.filtfilt(b_ellip,  a_ellip,  audio)


plt.figure(figsize=(12, 4))
plt.plot(t, audio, color='black', linewidth=0.5)
plt.title('Sinal Original')
plt.xlabel('Tempo (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.tight_layout()
plt.savefig('g1_sinal_original.png', dpi=150, bbox_inches='tight')
plt.show()


w, h = signal.freqz(b_butter, a_butter)
freqs = (w / np.pi) * (fs / 2)
mag   = 20 * np.log10(np.abs(h) + 1e-10)

plt.figure(figsize=(10, 4))
plt.plot(freqs, mag, color='blue')
plt.axvline(fc, color='red', linestyle='--', label=f'fc = {fc} Hz')
plt.title('Resposta em Frequência - Filtro Butterworth (Ordem 5, fc=3400 Hz)')
plt.xlabel('Frequência (Hz)')
plt.ylabel('Amplitude (dB)')
plt.xlim(0, fs / 2)
plt.ylim(-100, 10)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('g2_resp_freq_butterworth.png', dpi=150, bbox_inches='tight')
plt.show()


plt.figure(figsize=(12, 4))
plt.plot(t, audio_butter, color='blue', linewidth=0.5)
plt.title('Sinal Filtrado - Butterworth')
plt.xlabel('Tempo (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.tight_layout()
plt.savefig('g3_sinal_butterworth.png', dpi=150, bbox_inches='tight')
plt.show()


w, h = signal.freqz(b_cheby, a_cheby)
freqs = (w / np.pi) * (fs / 2)
mag   = 20 * np.log10(np.abs(h) + 1e-10)

plt.figure(figsize=(10, 4))
plt.plot(freqs, mag, color='green')
plt.axvline(fc, color='red', linestyle='--', label=f'fc = {fc} Hz')
plt.title('Resposta em Frequência - Filtro Chebyshev Tipo I (Ordem 5, ripple=3 dB)')
plt.xlabel('Frequência (Hz)')
plt.ylabel('Amplitude (dB)')
plt.xlim(0, fs / 2)
plt.ylim(-100, 10)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('g4_resp_freq_chebyshev.png', dpi=150, bbox_inches='tight')
plt.show()


plt.figure(figsize=(12, 4))
plt.plot(t, audio_cheby, color='green', linewidth=0.5)
plt.title('Sinal Filtrado - Chebyshev Tipo I')
plt.xlabel('Tempo (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.tight_layout()
plt.savefig('g5_sinal_chebyshev.png', dpi=150, bbox_inches='tight')
plt.show()

w, h = signal.freqz(b_ellip, a_ellip)
freqs = (w / np.pi) * (fs / 2)
mag   = 20 * np.log10(np.abs(h) + 1e-10)

plt.figure(figsize=(10, 4))
plt.plot(freqs, mag, color='red')
plt.axvline(fc, color='darkred', linestyle='--', label=f'fc = {fc} Hz')
plt.title('Resposta em Frequência - Filtro Elíptico (Ordem 5, rp=3 dB, rs=60 dB)')
plt.xlabel('Frequência (Hz)')
plt.ylabel('Amplitude (dB)')
plt.xlim(0, fs / 2)
plt.ylim(-100, 10)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('g6_resp_freq_eliptico.png', dpi=150, bbox_inches='tight')
plt.show()


plt.figure(figsize=(12, 4))
plt.plot(t, audio_ellip, color='red', linewidth=0.5)
plt.title('Sinal Filtrado - Elíptico')
plt.xlabel('Tempo (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.tight_layout()
plt.savefig('g7_sinal_eliptico.png', dpi=150, bbox_inches='tight')
plt.show()


plt.figure(figsize=(12, 5))

for b, a, label, cor in [
    (b_butter, a_butter, 'Butterworth', 'blue'),
    (b_cheby,  a_cheby,  'Chebyshev',  'green'),
    (b_ellip,  a_ellip,  'Elíptico',   'red'),
]:
    w, h = signal.freqz(b, a)
    freqs = (w / np.pi) * (fs / 2)
    mag   = 20 * np.log10(np.abs(h) + 1e-10)
    plt.plot(freqs, mag, color=cor, label=label)

plt.axvline(fc, color='black', linestyle='--', label=f'fc = {fc} Hz')
plt.title('Comparação das Respostas em Frequência dos Filtros IIR')
plt.xlabel('Frequência (Hz)')
plt.ylabel('Amplitude (dB)')
plt.xlim(0, fs / 2)
plt.ylim(-100, 10)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('g8_comparacao_filtros.png', dpi=150, bbox_inches='tight')
plt.show()

print("Todos os gráficos guardados!")