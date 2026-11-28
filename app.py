
import streamlit as st
import librosa
import soundfile as sf
import numpy as np
import io
import matplotlib.pyplot as plt
import base64
import json
import streamlit.components.v1 as components
from src.metrics import calculate_snr_improvement
from src.noise_reducer import reduce_noise
from src.adaptive_filter import adaptive_noise_cancellation


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AudioGuard | AI Audio Studio",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# --------------------------------------------------
# MODERN DARK DASHBOARD DESIGN
# --------------------------------------------------


st.markdown("""
<style>
.stApp {
    background: #080D19 !important;
    color: #EDF3FF !important;
    font-size: 18px !important;
}

.block-container {
    max-width: 100% !important;
    width: 100% !important;
    padding: 1rem 2% 2rem 2% !important;
}

h1 {
    font-size: 3.5rem !important;
}

h2 {
    font-size: 2.3rem !important;
}

p, li, label {
    font-size: 17px !important;
    line-height: 1.6 !important;
}

.stButton > button,
.stDownloadButton > button {
    min-height: 52px !important;
    font-size: 17px !important;
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)


def create_live_waveform_player(original_bytes, enhanced_bytes,
                                original_audio, enhanced_audio,
                                original_mime):

    def get_waveform_peaks(wave, bins=1200):
        chunks = np.array_split(wave, min(bins, len(wave)))
        return [
            float(np.max(np.abs(chunk))) if len(chunk) else 0.0
            for chunk in chunks
        ]

    original_b64 = base64.b64encode(original_bytes).decode("utf-8")
    enhanced_b64 = base64.b64encode(enhanced_bytes).decode("utf-8")

    original_peaks = json.dumps(get_waveform_peaks(original_audio))
    enhanced_peaks = json.dumps(get_waveform_peaks(enhanced_audio))

    player_html = """
    <html>
    <head>
    <style>
        body {
            margin: 0;
            background: #080D19;
            color: #EDF3FF;
            font-family: Arial, sans-serif;
        }

        .player {
            background: #111B2D;
            border: 1px solid #263653;
            border-radius: 14px;
            padding: 18px;
            margin-bottom: 15px;
        }

        h3 {
            margin: 0 0 14px;
            font-size: 18px;
        }

        canvas {
            width: 100%;
            height: 155px;
            display: block;
        }

        audio {
            width: 100%;
            margin-top: 12px;
        }

        .axis-label {
            color: #AAB9D2;
            font-size: 12px;
            text-align: right;
        }
    </style>
    </head>

    <body>

    <div class="player">
        <h3>Original Audio — Live Waveform</h3>
        <canvas id="originalCanvas"></canvas>
        <div class="axis-label">Time (seconds)</div>
        <audio id="originalPlayer" controls
            src="data:__ORIGINAL_MIME__;base64,__ORIGINAL_AUDIO__">
        </audio>
    </div>

    <div class="player">
        <h3>Enhanced Audio — Live Waveform</h3>
        <canvas id="enhancedCanvas"></canvas>
        <div class="axis-label">Time (seconds)</div>
        <audio id="enhancedPlayer" controls
            src="data:audio/wav;base64,__ENHANCED_AUDIO__">
        </audio>
    </div>

    <script>
    const originalPeaks = __ORIGINAL_PEAKS__;
    const enhancedPeaks = __ENHANCED_PEAKS__;

    function setupWaveform(canvasId, playerId, peaks, color) {

        const canvas = document.getElementById(canvasId);
        const audio = document.getElementById(playerId);
        const ctx = canvas.getContext("2d");

        let animationId;

        function draw() {

            const width = canvas.clientWidth;
            const height = canvas.clientHeight;
            const dpr = window.devicePixelRatio || 1;

            canvas.width = width * dpr;
            canvas.height = height * dpr;

            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

            ctx.clearRect(0, 0, width, height);

            const center = height / 2;
            const duration = audio.duration || 0;

            const progress = duration > 0
                ? audio.currentTime / duration
                : 0;

            const barWidth = width / peaks.length;

            // Draw waveform
            ctx.fillStyle = color;

            peaks.forEach((value, index) => {

                const barHeight = Math.max(2, value * height * 0.85);

                ctx.fillRect(
                    index * barWidth,
                    center - barHeight / 2,
                    Math.max(1, barWidth - 1),
                    barHeight
                );
            });

            // Draw time axis
            ctx.strokeStyle = "#71819D";
            ctx.lineWidth = 1;

            ctx.beginPath();
            ctx.moveTo(0, height - 12);
            ctx.lineTo(width, height - 12);
            ctx.stroke();

            // Draw moving playhead
            const playheadX = progress * width;

            ctx.strokeStyle = "#FFFFFF";
            ctx.lineWidth = 2;

            ctx.beginPath();
            ctx.moveTo(playheadX, 0);
            ctx.lineTo(playheadX, height - 10);
            ctx.stroke();

            // Draw elapsed time
            ctx.fillStyle = "#FFFFFF";
            ctx.font = "12px Arial";
            ctx.fillText(
                audio.currentTime.toFixed(1) + " s",
                Math.min(playheadX + 5, width - 48),
                13
            );
        }

        function animate() {
            draw();

            if (!audio.paused && !audio.ended) {
                animationId = requestAnimationFrame(animate);
            }
        }

        audio.addEventListener("play", () => {
            cancelAnimationFrame(animationId);
            animate();
        });

        audio.addEventListener("pause", () => {
            cancelAnimationFrame(animationId);
            draw();
        });

        audio.addEventListener("ended", () => {
            cancelAnimationFrame(animationId);
            draw();
        });

        audio.addEventListener("seeked", draw);
        audio.addEventListener("timeupdate", draw);
        audio.addEventListener("loadedmetadata", draw);

        window.addEventListener("resize", draw);

        draw();
    }

    setupWaveform(
        "originalCanvas",
        "originalPlayer",
        originalPeaks,
        "#4A9EFF"
    );

    setupWaveform(
        "enhancedCanvas",
        "enhancedPlayer",
        enhancedPeaks,
        "#45D6C2"
    );
    </script>

    </body>
    </html>
    """


    player_html = (
        player_html
        .replace("__ORIGINAL_MIME__", original_mime)
        .replace("__ORIGINAL_AUDIO__", original_b64)
        .replace("__ENHANCED_AUDIO__", enhanced_b64)
        .replace("__ORIGINAL_PEAKS__", original_peaks)
        .replace("__ENHANCED_PEAKS__", enhanced_peaks)
    )

    components.html(
        player_html,
        height=600,
        scrolling=False
    )

# --------------------------------------------------
# HERO HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <span class="hero-tag">✦ AI POWERED AUDIO PROCESSING</span>
    <h1>Audio<span class="hero-accent">Guard.</span></h1>
    <p>
        Transform noisy recordings into clearer audio.
        Upload, process, compare and download your enhanced
        recordings in one intelligent workspace.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FEATURE OVERVIEW
# --------------------------------------------------

st.markdown('<div class="section-heading">Your Audio Workspace</div>',
            unsafe_allow_html=True)

f1, f2, f3, f4 = st.columns(4)

features = [
    (f1, "🎛️", "Blind Noise Reduction",
     "Spectral noise estimation and reduction."),
    (f2, "🔊", "Adaptive Cancellation",
     "Reference-based adaptive noise filtering."),
    (f3, "📊", "Audio Analytics",
     "Compare waveforms and SNR performance."),
    (f4, "⬇️", "Export Audio",
     "Listen to and download enhanced WAV files.")
]

for column, icon, title, description in features:
    with column:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-desc">{description}</div>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# AUDIO UPLOAD
# --------------------------------------------------

st.markdown('<div class="section-heading">01 / Upload Audio</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Choose the recording you want to enhance.</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Upload your audio recording",
    type=["wav", "mp3", "flac", "ogg", "m4a"],
    key="main_audio"
)


if uploaded_file is not None:

    try:
        audio_bytes = uploaded_file.getvalue()

        audio, sample_rate = librosa.load(
            io.BytesIO(audio_bytes),
            sr=None,
            mono=True
        )

        duration = len(audio) / sample_rate

        # Detect when the uploaded file changes
        file_signature = (
            uploaded_file.name,
            len(audio_bytes),
            hash(audio_bytes)
        )

        if st.session_state.get("audio_signature") != file_signature:
            st.session_state.audio_signature = file_signature
            st.session_state.audio_result = None

        st.success("Audio uploaded successfully.")

        m1, m2, m3 = st.columns(3)

        with m1:
            st.metric("Duration", f"{duration:.2f} sec")

        with m2:
            st.metric("Sample Rate", f"{sample_rate:,} Hz")

        with m3:
            st.metric("Audio Samples", f"{len(audio):,}")

        # Reference uploads
        left, right = st.columns(2)

        with left:
            reference_file = st.file_uploader(
                "Clean reference audio for SNR (optional)",
                type=["wav", "mp3", "flac"],
                key="reference_audio"
            )

        with right:
            adaptive_reference = st.file_uploader(
                "Reference noise for adaptive filtering (optional)",
                type=["wav", "mp3", "flac"],
                key="adaptive_reference"
            )

        with st.expander("▶ Listen to original recording"):
            st.audio(audio_bytes)


        # --------------------------------------------------
        # PROCESSING SETTINGS
        # --------------------------------------------------

        st.divider()

        st.markdown(
            '<div class="section-heading">02 / Processing Studio</div>',
            unsafe_allow_html=True
        )

        settings_col, info_col = st.columns([1.5, 1])

        with settings_col:

            with st.container(border=True):

                st.markdown("### Processing Settings")

                noise_seconds = st.slider(
                    "Noise-only starting duration",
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
                    "Select processing algorithm",
                    [
                        "Blind Noise Reduction",
                        "Adaptive Noise Cancellation"
                    ],
                    horizontal=False
                )

                if method == "Blind Noise Reduction":
                    st.info(
                        "Best when the beginning of your recording "
                        "contains a noise-only segment."
                    )
                else:
                    st.info(
                        "Requires a separate reference recording "
                        "correlated with the unwanted noise."
                    )

                process_clicked = st.button(
                    "✦  ENHANCE AUDIO",
                    use_container_width=True
                )

        with info_col:

            with st.container(border=True):
                st.markdown("### Processing Guide")
                st.markdown("""
                **Blind Noise Reduction**

                Estimates background noise from an initial segment
                and reduces it using spectral subtraction.

                ---

                **Adaptive Noise Cancellation**

                Uses a separate reference-noise recording to
                estimate and reduce correlated background noise.

                ---

                **Output**

                Your enhanced recording will be available as a
                playable WAV file.
                """)


        # --------------------------------------------------
        # RUN PROCESSING
        # --------------------------------------------------

        if process_clicked:

            if method == "Adaptive Noise Cancellation" and adaptive_reference is None:
                st.warning(
                    "Upload a reference-noise recording before "
                    "using adaptive cancellation."
                )

            else:

                with st.spinner("Enhancing your audio..."):

                    if method == "Blind Noise Reduction":

                        clean_audio = reduce_noise(
                            audio,
                            sample_rate,
                            noise_seconds,
                            strength
                        )

                    else:

                        reference_noise, _ = librosa.load(
                            io.BytesIO(adaptive_reference.getvalue()),
                            sr=sample_rate,
                            mono=True
                        )

                        clean_audio = adaptive_noise_cancellation(
                            audio,
                            reference_noise
                        )

                    output = io.BytesIO()

                    sf.write(
                        output,
                        clean_audio,
                        sample_rate,
                        format="WAV"
                    )

                    st.session_state.audio_result = {
                        "signature": file_signature,
                        "clean_audio": clean_audio,
                        "cleaned_bytes": output.getvalue(),
                        "sample_rate": sample_rate,
                        "method": method
                    }


        # --------------------------------------------------
        # DISPLAY STORED RESULTS
        # --------------------------------------------------

        result = st.session_state.get("audio_result")

        if result is not None and result["signature"] == file_signature:

            clean_audio = result["clean_audio"]
            cleaned_bytes = result["cleaned_bytes"]

            st.divider()

            st.markdown(
                '<div class="section-heading">03 / Audio Comparison</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="section-subtitle">Compare your original and enhanced recordings.</div>',
                unsafe_allow_html=True
            )

            create_live_waveform_player(
    audio_bytes,
    cleaned_bytes,
    audio,
    clean_audio,
    uploaded_file.type or "audio/wav"
)


            # --------------------------------------------------
            # DOWNLOAD
            # --------------------------------------------------

            st.divider()

            st.markdown(
                '<div class="section-heading">04 / Export Enhanced Audio</div>',
                unsafe_allow_html=True
            )

            download_col, details_col = st.columns([1, 1])

            with download_col:
                with st.container(border=True):
                    st.markdown("### Your audio is ready")
                    st.write("Listen to the enhanced recording above or save it as a WAV file.")

                    st.download_button(
                        "⬇ Download Enhanced WAV",
                        data=cleaned_bytes,
                        file_name="AudioGuard_Cleaned.wav",
                        mime="audio/wav",
                        use_container_width=True
                    )

            with details_col:
                with st.container(border=True):
                    st.markdown("### Processing Details")
                    st.write(f"**Algorithm:** {result['method']}")
                    st.write(f"**Sample rate:** {sample_rate:,} Hz")
                    st.write(f"**Duration:** {duration:.2f} seconds")
                    st.write("**Output format:** WAV")


            # --------------------------------------------------
            # SNR PERFORMANCE
            # --------------------------------------------------

            st.divider()

            st.markdown(
                '<div class="section-heading">05 / Performance Analytics</div>',
                unsafe_allow_html=True
            )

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

                if min_length == 0:

                    st.warning("Cannot calculate SNR from empty audio.")

                else:

                    reference_audio = reference_audio[:min_length]
                    original_audio = audio[:min_length]
                    enhanced_audio = clean_audio[:min_length]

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

                        s1, s2, s3 = st.columns(3)

                        with s1:
                            st.metric("Input SNR", f"{input_snr:.2f} dB")

                        with s2:
                            st.metric("Output SNR", f"{output_snr:.2f} dB")

                        with s3:
                            st.metric(
                                "SNR Improvement",
                                f"{improvement:+.2f} dB"
                            )

                        st.caption(
                            "SNR measurements require a genuine clean "
                            "reference recording that is properly time-aligned."
                        )

                    else:

                        st.warning(
                            "SNR could not be calculated reliably. "
                            "Check your clean reference recording."
                        )

            else:

                st.info(
                    "Upload a genuine clean reference recording "
                    "to calculate SNR performance."
                )

    except Exception as error:

        st.error(f"Audio processing failed: {error}")

else:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🎧</div>
        <div class="feature-title">Ready to enhance your audio?</div>
        <div class="feature-desc">
            Upload a WAV, MP3, FLAC, OGG or M4A recording above
            to open your audio processing workspace.
        </div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="app-footer">
    AUDIOGUARD · AI-POWERED AUDIO PROCESSING · TEAM CIPHERX
</div>
""", unsafe_allow_html=True)
