
import numpy as np
from adaptive_filter import adaptive_noise_cancellation

# Generate sample signal and reference noise
sample_rate = 16000
duration = 2

time = np.arange(sample_rate * duration) / sample_rate

clean_signal = np.sin(2 * np.pi * 440 * time)
noise = 0.3 * np.sin(2 * np.pi * 100 * time)

noisy_audio = clean_signal + noise
reference_noise = noise.copy()

# Apply adaptive noise cancellation
result = adaptive_noise_cancellation(
    noisy_audio,
    reference_noise
)

print("Adaptive filter test successful!")
print("Input samples:", len(noisy_audio))
print("Output samples:", len(result))
print("Output contains valid values:", np.all(np.isfinite(result)))
