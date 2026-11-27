
import numpy as np
import librosa


def reduce_noise(audio, sample_rate, noise_seconds=0.5, strength=1.5):

    # Convert audio into frequency components
    stft = librosa.stft(audio, n_fft=2048, hop_length=512)

    magnitude = np.abs(stft)
    phase = np.angle(stft)

    # Estimate background noise from the beginning
    noise_frames = max(
        1,
        min(
            magnitude.shape[1],
            int(noise_seconds * sample_rate / 512)
        )
    )

    noise_profile = np.mean(
        magnitude[:, :noise_frames],
        axis=1,
        keepdims=True
    )

    # Reduce estimated noise
    clean_magnitude = np.maximum(
        magnitude - strength * noise_profile,
        0
    )

    # Reconstruct the audio
    clean_stft = clean_magnitude * np.exp(1j * phase)

    clean_audio = librosa.istft(
        clean_stft,
        hop_length=512,
        length=len(audio)
    )

    return clean_audio
