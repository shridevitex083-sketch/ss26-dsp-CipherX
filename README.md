
# 🎧 AudioGuard
### AI-Powered Audio Noise Reduction

AudioGuard is a Python-based audio processing application designed to reduce unwanted background noise from audio recordings.

## 🚀 Features

- Blind Noise Reduction using spectral noise estimation
- Adaptive Noise Cancellation using an NLMS-style adaptive filter
- Before-and-after audio comparison
- SNR performance evaluation
- Download enhanced audio in WAV format
- Interactive web interface using Streamlit

## 🛠️ Technologies Used

- Python
- Streamlit
- NumPy
- SciPy
- Librosa
- SoundFile
- Matplotlib

## ⚙️ Installation

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Open the project folder:

   ```bash
   cd SilicconSprint_DSP.py
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

## 📊 Performance Evaluation

Initial synthetic audio testing produced:

| Metric | Result |
|---|---:|
| Input SNR | 9.21 dB |
| Output SNR | 23.13 dB |
| SNR Improvement | 13.92 dB |

*These are results from a synthetic test signal, not a real-world performance guarantee.*

## 🔬 Algorithms

**1. Blind Noise Reduction**

Estimates background noise from an initial noise-only segment and reduces it using spectral subtraction.

**2. Adaptive Noise Cancellation**

Uses a separate reference-noise recording and an adaptive filter to estimate and reduce correlated noise.

## ⚠️ Limitations

- Blind noise reduction works best when the beginning contains a noise-only segment.
- Adaptive filtering requires a reference recording correlated with the unwanted noise.
- Meaningful SNR evaluation requires a matching, time-aligned clean reference recording.

## 👨‍💻 Project

Developed for SiliconSprint 2.0.

**Project Name:** AudioGuard
**TEAM NAME:** CipherX

