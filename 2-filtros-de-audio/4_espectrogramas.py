import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy import signal


fs, audio_orig  = wavfile.read("daizi_kaya.wav")
fs, audio_butter = wavfile.read("audio_butterworth.wav")
fs, audio_cheby  = wavfile.read("audio_chebyshev.wav")
fs, audio_ellip  = wavfile.read("audio_eliptico.wav")

# Converter para float
audio_orig   = audio_orig.astype(float)
audio_butter = audio_butter.astype(float)
audio_cheby  = audio_cheby.astype(float)
audio_ellip  = audio_ellip.astype(float)

# -------------------------
# Parâmetros do espectrograma
# -------------------------
nperseg  = 1024   # tamanho da janela
noverlap = 512    # sobreposição
nfft     = 2048   # pontos FFT


f, t, Sxx = signal.spectrogram(audio_orig, fs,
                                nperseg=nperseg,
                                noverlap=noverlap,
                                nfft=nfft)

Sxx_db = 10 * np.log10(Sxx + 1e-10)

plt.figure(figsize=(12, 4))
plt.pcolormesh(t, f, Sxx_db, shading='gouraud',
               vmin=-60, vmax=60, cmap='inferno')
plt.colorbar(label='Magnitude (dB)')
plt.title('Espectrograma - Sinal Original')
plt.xlabel('Tempo (s)')
plt.ylabel('Frequência (Hz)')
plt.ylim(0, 8000)
plt.tight_layout()
plt.savefig('espec_original.png', dpi=150, bbox_inches='tight')
plt.show()


f, t, Sxx = signal.spectrogram(audio_butter, fs,
                                nperseg=nperseg,
                                noverlap=noverlap,
                                nfft=nfft)
Sxx_db = 10 * np.log10(Sxx + 1e-10)

plt.figure(figsize=(12, 4))
plt.pcolormesh(t, f, Sxx_db, shading='gouraud',
               vmin=-60, vmax=60, cmap='inferno')
plt.colorbar(label='Magnitude (dB)')
plt.axhline(3400, color='cyan', linestyle='--',
            linewidth=1.5, label='fc = 3400 Hz')
plt.title('Espectrograma - Sinal Filtrado Butterworth')
plt.xlabel('Tempo (s)')
plt.ylabel('Frequência (Hz)')
plt.ylim(0, 8000)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('espec_butterworth.png', dpi=150, bbox_inches='tight')
plt.show()


f, t, Sxx = signal.spectrogram(audio_cheby, fs,
                                nperseg=nperseg,
                                noverlap=noverlap,
                                nfft=nfft)
Sxx_db = 10 * np.log10(Sxx + 1e-10)

plt.figure(figsize=(12, 4))
plt.pcolormesh(t, f, Sxx_db, shading='gouraud',
               vmin=-60, vmax=60, cmap='inferno')
plt.colorbar(label='Magnitude (dB)')
plt.axhline(3400, color='cyan', linestyle='--',
            linewidth=1.5, label='fc = 3400 Hz')
plt.title('Espectrograma - Sinal Filtrado Chebyshev Tipo I')
plt.xlabel('Tempo (s)')
plt.ylabel('Frequência (Hz)')
plt.ylim(0, 8000)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('espec_chebyshev.png', dpi=150, bbox_inches='tight')
plt.show()

f, t, Sxx = signal.spectrogram(audio_ellip, fs,
                                nperseg=nperseg,
                                noverlap=noverlap,
                                nfft=nfft)
Sxx_db = 10 * np.log10(Sxx + 1e-10)

plt.figure(figsize=(12, 4))
plt.pcolormesh(t, f, Sxx_db, shading='gouraud',
               vmin=-60, vmax=60, cmap='inferno')
plt.colorbar(label='Magnitude (dB)')
plt.axhline(3400, color='cyan', linestyle='--',
            linewidth=1.5, label='fc = 3400 Hz')
plt.title('Espectrograma - Sinal Filtrado Elíptico')
plt.xlabel('Tempo (s)')
plt.ylabel('Frequência (Hz)')
plt.ylim(0, 8000)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('espec_eliptico.png', dpi=150, bbox_inches='tight')
plt.show()

