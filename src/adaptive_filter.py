
import numpy as np


def adaptive_noise_cancellation(
    noisy_audio,
    reference_noise,
    filter_length=32,
    learning_rate=0.01
):
    noisy_audio = np.asarray(noisy_audio, dtype=np.float64)
    reference_noise = np.asarray(reference_noise, dtype=np.float64)

    length = min(len(noisy_audio), len(reference_noise))

    noisy_audio = noisy_audio[:length]
    reference_noise = reference_noise[:length]

    weights = np.zeros(filter_length)
    buffer = np.zeros(filter_length)

    enhanced_audio = np.zeros(length)

    # Stabilization constant
    epsilon = 0.01

    for i in range(length):
        buffer[1:] = buffer[:-1]
        buffer[0] = reference_noise[i]

        estimated_noise = np.dot(weights, buffer)

        error = noisy_audio[i] - estimated_noise
        enhanced_audio[i] = error

        normalization = max(
            np.dot(buffer, buffer),
            epsilon
        )

        weights += (
            learning_rate * error * buffer / normalization
        )

    return enhanced_audio
