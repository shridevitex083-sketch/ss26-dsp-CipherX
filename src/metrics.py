
import numpy as np


def calculate_snr(clean_audio, test_audio):

    # Match audio lengths
    length = min(len(clean_audio), len(test_audio))

    clean_audio = clean_audio[:length]
    test_audio = test_audio[:length]

    # Calculate noise
    noise = test_audio - clean_audio

    signal_power = np.mean(clean_audio ** 2)
    noise_power = np.mean(noise ** 2)

    if noise_power == 0:
        return float("inf")

    if signal_power == 0:
        return float("-inf")

    snr = 10 * np.log10(signal_power / noise_power)

    return snr


def calculate_snr_improvement(
    clean_audio,
    noisy_audio,
    enhanced_audio
):

    input_snr = calculate_snr(
        clean_audio, noisy_audio
    )

    output_snr = calculate_snr(
        clean_audio, enhanced_audio
    )

    improvement = output_snr - input_snr

    return input_snr, output_snr, improvement
