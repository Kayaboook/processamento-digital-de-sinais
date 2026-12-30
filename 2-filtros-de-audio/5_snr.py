import numpy as np
from scipy.io import wavfile

def calcular_snr(audio, fs, t_silencio_fim=1.5):
    N = int(t_silencio_fim * fs)
    P_ruido = np.mean(audio[:N].astype(float) ** 2)
    P_total = np.mean(audio.astype(float) ** 2)
    return 10 * np.log10(P_total / P_ruido)

fs, orig   = wavfile.read("daizi_kaya.wav")
fs, butter = wavfile.read("audio_butterworth.wav")
fs, cheby  = wavfile.read("audio_chebyshev.wav")
fs, ellip  = wavfile.read("audio_eliptico.wav")

print(f"SNR Original:    {calcular_snr(orig,   fs):.2f} dB")
print(f"SNR Butterworth: {calcular_snr(butter, fs):.2f} dB")
print(f"SNR Chebyshev:   {calcular_snr(cheby,  fs):.2f} dB")
print(f"SNR Eliptico:    {calcular_snr(ellip,  fs):.2f} dB")