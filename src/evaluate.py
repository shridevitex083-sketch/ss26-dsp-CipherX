
import numpy as np

from src.noise_reducer import reduce_noise
from src.metrics import calculate_snr_improvement

# Audio settings
sample_rate = 16000
duration = 3

time = np.arange(sample_rate * duration) / sample_rate

# Generate a test signal that starts after 0.5 seconds
clean_audio = np.zeros(len(time))

active = time >= 0.5

clean_audio[active] = (
    0.6 * np.sin(2 * np.pi * 440 * time[active])
    + 0.3 * np.sin(2 * np.pi * 880 * time[active])
)

# Generate background noise
np.random.seed(42)
noise = 0.15 * np.random.randn(len(time))

# Mix clean signal and noise
noisy_audio = clean_audio + noise

# Apply blind noise reduction
enhanced_audio = reduce_noise(
    noisy_audio,
    sample_rate,
    noise_seconds=0.5,
    strength=1.5
)

# Calculate SNR performance
input_snr, output_snr, improvement = (
    calculate_snr_improvement(
        clean_audio,
        noisy_audio,
        enhanced_audio
    )
)

print("\n===== AUDIOGUARD PERFORMANCE =====")
print(f"Input SNR: {input_snr:.2f} dB")
print(f"Output SNR: {output_snr:.2f} dB")
print(f"SNR Improvement: {improvement:.2f} dB")
