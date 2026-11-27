
import numpy as np

from src.adaptive_filter import adaptive_noise_cancellation
from src.metrics import calculate_snr_improvement

# Audio settings
sample_rate = 16000
duration = 2

time = np.arange(sample_rate * duration) / sample_rate

# Generate clean signal
clean_signal = np.sin(2 * np.pi * 440 * time)

# Generate background noise
noise = 0.3 * np.sin(2 * np.pi * 100 * time)

# Mix clean signal and noise
noisy_audio = clean_signal + noise

# Reference noise recording
reference_noise = noise.copy()

# Apply adaptive noise cancellation
enhanced_audio = adaptive_noise_cancellation(
    noisy_audio,
    reference_noise,
    filter_length=1,
    learning_rate=0.01
)

# Calculate SNR performance
input_snr, output_snr, improvement = calculate_snr_improvement(
    clean_signal,
    noisy_audio,
    enhanced_audio
)

print("\n===== ADAPTIVE FILTER PERFORMANCE =====")
print(f"Input SNR: {input_snr:.2f} dB")
print(f"Output SNR: {output_snr:.2f} dB")
print(f"SNR Improvement: {improvement:.2f} dB")

print("\n===== VALIDATION =====")
print("Input samples:", len(noisy_audio))
print("Output samples:", len(enhanced_audio))
print("Output contains valid values:", np.all(np.isfinite(enhanced_audio)))
