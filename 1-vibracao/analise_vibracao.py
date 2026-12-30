"""Análise de dados de vibração de uma máquina industrial (TP1 de PDS).

Código do anexo A do relatório, reunido num só ficheiro.
O ficheiro de dados tem 257 MB e não está no repositório.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import kurtosis, skew
from scipy.signal import find_peaks, spectrogram

df = pd.read_csv("Bruto 3_12_2026 11_23_54 AM.csv")
signal = df["Value"].values
fs = 100000
N = len(signal)
t = np.arange(N) / fs

# --- Estatísticas básicas ---
media = np.mean(signal)
std = np.std(signal)
val_max = np.max(signal)
val_min = np.min(signal)
pico_pico = val_max - val_min
xrms = np.sqrt(np.mean(signal**2))
print(f"Média:               {media:.4f} m/s²")
print(f"Desvio Padrão:       {std:.4f} m/s²")
print(f"Máximo:              {val_max:.4f} m/s²")
print(f"Mínimo:              {val_min:.4f} m/s²")
print(f"Pico a Pico:         {pico_pico:.4f} m/s²")
print(f"RMS:                 {xrms:.4f} m/s²")

# --- Parâmetros de condição ---
CF = np.abs(val_max) / xrms
kurt = kurtosis(signal)
skewness = skew(signal)
print(f"Crest Factor:        {CF:.4f}")
print(f"Kurtosis:            {kurt:.4f}")
print(f"Skewness:            {skewness:.4f}")

# --- FFT e espectro completo ---
fft_mag = np.abs(np.fft.rfft(signal)) * 2 / N
freqs = np.fft.rfftfreq(N, d=1/fs)
plt.figure(figsize=(12, 4))
plt.stem(freqs, fft_mag)
plt.title("Espectro de Frequência - Completo")
plt.xlabel("Frequência (Hz)")
plt.ylabel("Amplitude (m/s²)")
plt.grid(True)
plt.tight_layout()
plt.savefig("espectro_completo.png", dpi=150)
plt.show()

# --- Espectro na faixa 10–1000 Hz com picos ---
mask = (freqs >= 10) & (freqs <= 1000)
freq_band = freqs[mask]
mag_band = fft_mag[mask]

peaks_idx, _ = find_peaks(mag_band,
                          height=np.max(mag_band) * 0.05,
                          distance=20)
peak_freqs = freq_band[peaks_idx]
peak_mags = mag_band[peaks_idx]

plt.figure(figsize=(12, 5))
plt.plot(freq_band, mag_band, color='steelblue',
         linewidth=0.8, label='Espectro')
plt.stem(peak_freqs, peak_mags,
         linefmt='r-', markerfmt='rv', basefmt=' ')
plt.title("Espectro 10–1000 Hz com Picos")
plt.xlabel("Frequência (Hz)")
plt.ylabel("Amplitude (m/s²)")
plt.grid(True)
plt.tight_layout()
plt.savefig("espectro_10_1000Hz.png", dpi=150)
plt.show()

# --- Espectrograma ---
f_s, t_s, Sxx = spectrogram(signal, fs=fs, nperseg=2048)

plt.figure(figsize=(12, 5))
plt.pcolormesh(t_s, f_s, 10*np.log10(Sxx + 1e-12),
               shading='gouraud', cmap='inferno')
plt.colorbar(label='Potência (dB/Hz)')
plt.ylim(0, 1000)
plt.title("Espectrograma do Sinal")
plt.xlabel("Tempo (s)")
plt.ylabel("Frequência (Hz)")
plt.tight_layout()
plt.savefig("espectrograma.png", dpi=150)
plt.show()

# --- Deteção de picos ---
altura_min = 0.05 * np.max(mag_band)
prom_min = 0.02 * np.max(mag_band)
dist_min = 20

peaks, properties = find_peaks(
    mag_band,
    height=altura_min,
    prominence=prom_min,
    distance=dist_min
)

peak_freqs = freq_band[peaks]
peak_amps = mag_band[peaks]
peak_prom = properties["prominences"]
ordem = np.argsort(peak_amps)[::-1]

peak_freqs = peak_freqs[ordem]
peak_amps = peak_amps[ordem]
peak_prom = peak_prom[ordem]
print("Picos principais detetados:")

for i in range(min(10, len(peak_freqs))):
    print(f"{i+1:2d}. f = {peak_freqs[i]:8.3f} Hz | "
          f"A = {peak_amps[i]:.6f} m/s² | "
          f"Prom = {peak_prom[i]:.6f}")
