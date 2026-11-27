# 🎧 AudioGuard
### AI-Powered Audio Noise Reduction

AudioGuard is a Python-based audio processing application designed to reduce unwanted background noise from audio recordings using digital signal processing techniques.

## 🚀 Features

- Blind Noise Reduction using spectral noise estimation and subtraction
- Adaptive Noise Cancellation using an NLMS-style adaptive filter
- Before-and-after audio comparison
- SNR performance evaluation
- Audio playback and WAV download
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
   git clone https://github.com/shridevitex083-sketch/ss26-dsp-CipherX.git
   ```

2. Open the project folder:

   ```bash
   cd ss26-dsp-CipherX
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

## 🎵 How to Use

1. Open AudioGuard in your browser.
2. Upload a noisy audio recording.
3. Select Blind Noise Reduction or Adaptive Noise Cancellation.
4. For adaptive cancellation, provide a suitable reference-noise recording.
5. Process the audio.
6. Compare the original and enhanced recordings.
7. Listen to and download the enhanced WAV file.

## 📊 Performance Evaluation

The following results were obtained from separate controlled synthetic audio tests:

| Algorithm | Input SNR | Output SNR | Improvement |
|---|---:|---:|---:|
| Blind Noise Reduction | 9.21 dB | 23.13 dB | +13.92 dB |
| Adaptive Noise Cancellation | 10.46 dB | 16.68 dB | +6.22 dB |

*These results are from synthetic test signals and do not guarantee equivalent performance on real-world recordings.*

## 🔬 Algorithms

**1. Blind Noise Reduction**

Estimates background noise from an initial noise-only segment and reduces it using spectral subtraction.

**2. Adaptive Noise Cancellation**

Uses a separate reference-noise recording and an adaptive filter to estimate and reduce correlated background noise.

## ⚠️ Limitations

- Blind noise reduction works best when the beginning of the recording contains a noise-only segment.
- Adaptive filtering requires a reference recording correlated with the unwanted noise.
- Meaningful SNR evaluation requires a matching, time-aligned clean reference recording.
- Performance depends on the recording conditions and algorithm parameters.

## 👨‍💻 Project Information

**Project:** AudioGuard  
**Hackathon:** SiliconSprint 2.0  
**Team Name:** CipherX  
**Domain:** Digital Signal Processing (DSP)
