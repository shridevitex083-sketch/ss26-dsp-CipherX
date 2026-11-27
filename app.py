
import streamlit as st
import librosa
import soundfile as sf
import numpy as np
import io
import matplotlib.pyplot as plt

from src.metrics import calculate_snr_improvement
from src.noise_reducer import reduce_noise
from src.adaptive_filter import adaptive_noise_cancellation

# Page configuration
st.set_page_config(
    page_title="AudioGuard",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 AudioGuard")
st.subheader("AI-Powered Audio Noise Reduction")

st.markdown("""
### Welcome to AudioGuard

AudioGuard reduces unwanted background noise from audio recordings.

**Key Features:**
- Blind Noise Reduction
- Adaptive Noise Cancellation
- Before and After Audio Comparison
- SNR Performance Evaluation
- Download Enhanced Audio
""")

st.write(
    "Upload noisy audio, reduce background noise, "
    "and download cleaner audio."
)

st.divider()
st.header("📂 Upload Your Audio")

uploaded_file = st.file_uploader(
    "Choose an audio file",
    type=["wav", "mp3", "flac", "ogg", "m4a"]
)

if uploaded_file is not None:
    try:
        audio, sample_rate = librosa.load(
            io.BytesIO(uploaded_file.getvalue()),
            sr=None,
            mono=True
        )

        duration = len(audio) / sample_rate

        st.success("Audio uploaded successfully!")
        st.write("Duration:", round(duration, 2), "seconds")
        st.write("Sample rate:", sample_rate, "Hz")

        st.subheader("🎵 Original Audio")
        st.audio(uploaded_file)

        reference_file = st.file_uploader(
            "Upload clean reference audio for SNR (optional)",
            type=["wav", "mp3", "flac"],
            key="reference_audio"
        )

        adaptive_reference = st.file_uploader(
            "Upload reference noise for adaptive filtering (optional)",
            type=["wav", "mp3", "flac"],
            key="adaptive_reference"
        )

        st.divider()
        st.header("⚙️ Noise Reduction Settings")

        noise_seconds = st.slider(
            "Noise-only starting duration (seconds)",
            min_value=0.1,
            max_value=max(0.1, float(duration)),
            value=min(0.5, float(duration)),
            step=0.1
        )

        strength = st.slider(
            "Noise reduction strength",
            min_value=0.5,
            max_value=3.0,
            value=1.5,
            step=0.1
        )

        method = st.radio(
            "Choose noise reduction method",
            ["Blind Noise Reduction", "Adaptive Noise Cancellation"]
        )

        if method == "Adaptive Noise Cancellation":
            st.info(
                "Adaptive filtering requires a separate noise recording "
                "correlated with the unwanted noise."
            )

        if st.button("✨ Reduce Noise"):

            with st.spinner("Processing audio..."):

                if method == "Blind Noise Reduction":
                    clean_audio = reduce_noise(
                        audio,
                        sample_rate,
                        noise_seconds,
                        strength
                    )

                else:
                    if adaptive_reference is None:
                        st.warning(
                            "Please upload a reference-noise recording."
                        )
                        st.stop()

                    reference_noise, _ = librosa.load(
                        io.BytesIO(adaptive_reference.getvalue()),
                        sr=sample_rate,
                        mono=True
                    )

                    clean_audio = adaptive_noise_cancellation(
                        audio,
                        reference_noise
                    )

            st.success("Noise reduction completed!")

            # Waveform comparison
            st.header("📊 Before vs After Noise Reduction")

            fig, axes = plt.subplots(2, 1, figsize=(12, 6))

            axes[0].plot(
                np.arange(len(audio)) / sample_rate,
                audio
            )
            axes[0].set_title("Original Noisy Audio")
            axes[0].set_xlabel("Time (seconds)")
            axes[0].set_ylabel("Amplitude")

            axes[1].plot(
                np.arange(len(clean_audio)) / sample_rate,
                clean_audio
            )
            axes[1].set_title("Noise Reduced Audio")
            axes[1].set_xlabel("Time (seconds)")
            axes[1].set_ylabel("Amplitude")

            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

            # Create downloadable WAV
            output = io.BytesIO()

            sf.write(
                output,
                clean_audio,
                sample_rate,
                format="WAV"
            )

            cleaned_bytes = output.getvalue()

            st.header("🔊 Cleaned Audio")
            st.audio(cleaned_bytes, format="audio/wav")

            st.download_button(
                "⬇️ Download Cleaned Audio",
                data=cleaned_bytes,
                file_name="AudioGuard_Cleaned.wav",
                mime="audio/wav"
            )

            # SNR evaluation
            if reference_file is not None:

                reference_audio, _ = librosa.load(
                    io.BytesIO(reference_file.getvalue()),
                    sr=sample_rate,
                    mono=True
                )

                min_length = min(
                    len(reference_audio),
                    len(audio),
                    len(clean_audio)
                )

                reference_audio = reference_audio[:min_length]
                original_audio = audio[:min_length]
                enhanced_audio = clean_audio[:min_length]

                if min_length == 0:
                    st.warning(
                        "Audio is empty. Cannot calculate SNR."
                    )

                else:
                    input_snr, output_snr, improvement = (
                        calculate_snr_improvement(
                            reference_audio,
                            original_audio,
                            enhanced_audio
                        )
                    )

                    if np.all(np.isfinite([
                        input_snr,
                        output_snr,
                        improvement
                    ])):

                        st.header("📈 SNR Performance")

                        col1, col2, col3 = st.columns(3)

                        with col1:
                            st.metric(
                                "Input SNR",
                                f"{input_snr:.2f} dB"
                            )

                        with col2:
                            st.metric(
                                "Output SNR",
                                f"{output_snr:.2f} dB"
                            )

                        with col3:
                            st.metric(
                                "SNR Improvement",
                                f"{improvement:.2f} dB"
                            )

                        st.caption(
                            "SNR requires a genuine clean reference "
                            "recording that is properly time-aligned."
                        )

                    else:
                        st.warning(
                            "SNR could not be calculated reliably. "
                            "Check your clean reference recording."
                        )

            else:
                st.info(
                    "Upload a genuine clean reference recording "
                    "to calculate SNR."
                )

    except Exception as error:
        st.error(f"Audio processing failed: {error}")

else:
    st.info("Upload an audio file to get started.")
