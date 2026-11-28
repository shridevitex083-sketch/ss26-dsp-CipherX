# TECHNICAL REPORT

## AudioGuard -- AI-Powered Audio Noise Reduction

**Hackathon:** SiliconSprint 2.0\
**Team Name:** CipherX\
**Domain:** Digital Signal Processing (DSP)\
**Project Type:** Python-Based Audio Processing Application

------------------------------------------------------------------------

## 1. Abstract

AudioGuard is a Python-based audio noise reduction application developed
to improve the clarity of audio recordings by reducing unwanted
background noise. Background noise can affect speech intelligibility and
overall audio quality.

The application implements two Digital Signal Processing techniques:
Blind Noise Reduction using spectral noise estimation and subtraction,
and Adaptive Noise Cancellation using an NLMS-style adaptive filter.

The system provides an interactive web interface developed using
Streamlit, allowing users to upload audio, process recordings, compare
original and enhanced audio, view waveforms, evaluate Signal-to-Noise
Ratio (SNR), and download enhanced audio in WAV format.

## 2. Introduction

Audio recordings frequently contain unwanted sounds such as crowd noise,
environmental disturbances, and other background interference. These
noises can reduce the clarity of recorded audio.

AudioGuard addresses this problem by applying digital signal processing
techniques to reduce background noise while preserving useful audio
information.

The project combines audio processing algorithms with an interactive
interface to make noise reduction accessible and easy to use.

## 3. Problem Statement

Background noise affects the clarity and quality of audio recordings.
Recording environments may contain unwanted sounds that interfere with
the primary audio signal.

There is a need for a simple software solution that can process noisy
recordings, reduce unwanted noise, and allow users to evaluate the
results.

## 4. Objectives

-   Develop an audio noise reduction application using Python.
-   Implement spectral-based blind noise reduction.
-   Implement adaptive noise cancellation using a reference noise
    signal.
-   Provide original and enhanced audio comparison.
-   Display audio waveforms during playback.
-   Evaluate audio quality using SNR measurements.
-   Allow users to download enhanced audio recordings.

## 5. Proposed System

AudioGuard is developed using Python and Streamlit. The application
accepts audio recordings and processes them using one of two available
methods.

**Method 1: Blind Noise Reduction**

This method estimates background noise from an initial noise-only
portion of the recording and applies spectral subtraction to reduce the
estimated noise.

**Method 2: Adaptive Noise Cancellation**

This method uses a separate reference-noise recording to estimate
unwanted noise through an adaptive filter and subtract it from the noisy
input signal.

After processing, users can listen to the original and enhanced audio,
observe waveform comparison, evaluate SNR when a suitable clean
reference is available, and download the output.

## 6. System Architecture

The application follows this processing workflow:

1.  Audio Upload
2.  Audio Loading and Preprocessing
3.  Noise Reduction Method Selection
4.  Signal Processing
5.  Enhanced Audio Generation
6.  Waveform and Audio Comparison
7.  SNR Evaluation
8.  Enhanced Audio Download

**System Flow:**

Audio Input → Preprocessing → Noise Reduction Algorithm → Enhanced Audio
→ Comparison and Evaluation → Download

## 7. Technologies Used

  -----------------------------------------------------------------------
  Technology                          Purpose
  ----------------------------------- -----------------------------------
  Python                              Main programming language

  Streamlit                           Interactive web application

  NumPy                               Numerical and array operations

  SciPy                               Signal processing operations

  Librosa                             Audio loading and analysis

  SoundFile                           Audio file reading and writing

  Matplotlib                          Waveform visualization

  Base64                              Audio data encoding for browser
                                      playback

  HTML, CSS and JavaScript            Custom audio player and live
                                      waveform interface
  -----------------------------------------------------------------------

## 8. Algorithms Implemented

### 8.1 Blind Noise Reduction -- Spectral Subtraction

Blind Noise Reduction estimates background noise from an initial
noise-only segment of the input recording.

The audio signal is converted into the frequency domain, where the
estimated noise spectrum is reduced from the noisy signal spectrum.

The general spectral subtraction equation is:

\[
\|`\hat{S}`{=tex}(f)\|=`\max`{=tex}(\|X(f)\|-\|`\hat{N}`{=tex}(f)\|,0)
\]

Where:

-   (X(f)) = Noisy audio spectrum
-   (`\hat{N}`{=tex}(f)) = Estimated noise spectrum
-   (`\hat{S}`{=tex}(f)) = Enhanced audio spectrum

The processed signal is converted back into the time domain to generate
the enhanced audio.

**Advantages:** - Does not require a separate reference-noise
recording. - Simple and computationally efficient. - Suitable for
recordings with a noise-only initial segment.

### 8.2 Adaptive Noise Cancellation -- NLMS-Style Adaptive Filter

Adaptive Noise Cancellation uses a separate reference-noise recording to
estimate unwanted noise present in the primary audio signal.

The adaptive filter continuously updates its coefficients based on the
reference signal and the difference between the noisy input and
estimated noise.

The output error signal is:

\[ e(n)=d(n)-y(n) \]

Where:

-   (d(n)) = Primary noisy input signal
-   (y(n)) = Estimated noise signal
-   (e(n)) = Enhanced output signal

The filter coefficients are updated using a normalized adaptive learning
rule.

**Advantages:** - Continuously adapts filter coefficients. - Uses a
separate reference-noise signal. - Can reduce noise correlated with the
reference recording.

## 9. Audio Visualization and Playback

AudioGuard includes an interactive audio comparison interface.

The waveform player uses HTML Canvas and JavaScript to display audio
waveforms during playback.

The interface provides:

-   Original audio waveform.
-   Enhanced audio waveform.
-   Audio playback controls.
-   Playback-synchronized waveform progression.
-   Visual comparison of original and processed recordings.

The waveform animation uses browser-side JavaScript to update the
visualization in synchronization with the audio playback position.

## 10. Performance Evaluation

AudioGuard uses Signal-to-Noise Ratio (SNR) to evaluate audio quality
when a genuine, matching, time-aligned clean reference signal is
available.

The SNR is calculated using:

\[
SNR=10`\log`{=tex}\_{10}`\left`{=tex}(`\frac{P_{signal}}{P_{noise}}`{=tex}`\right`{=tex})
\]

The following results were obtained from separate controlled synthetic
audio tests.

  Algorithm                       Input SNR   Output SNR   Improvement
  ----------------------------- ----------- ------------ -------------
  Blind Noise Reduction             9.21 dB     23.13 dB     +13.92 dB
  Adaptive Noise Cancellation      10.46 dB     16.68 dB      +6.22 dB

These results demonstrate improvement under the specific synthetic test
conditions. They do not guarantee the same performance for every
real-world recording.

## 11. Hardware and Software Requirements

**Hardware Requirements** - Computer or laptop - Minimum 4 GB RAM
recommended - Audio input files - Speakers or headphones for playback

**Software Requirements** - Windows, Linux, or macOS - Python 3 - Visual
Studio Code or another Python IDE - Required Python libraries - Modern
web browser

## 12. Applications

AudioGuard can be useful in:

-   Speech and voice recordings
-   Educational audio recordings
-   Interview recordings
-   Environmental audio processing
-   General audio cleanup
-   Recorded presentations and demonstrations

## 13. Limitations

-   Blind Noise Reduction works best when the beginning of the recording
    contains a noise-only segment.
-   Adaptive Noise Cancellation requires a reference signal correlated
    with the unwanted noise.
-   SNR evaluation requires a genuine clean reference recording that is
    correctly aligned with the noisy and enhanced audio.
-   Noise reduction performance depends on recording conditions and
    algorithm parameters.
-   Some useful audio components may also be affected during aggressive
    noise reduction.

## 14. Future Enhancements

-   Real-time microphone noise reduction.
-   Improved noise estimation techniques.
-   Support for additional audio formats.
-   More advanced adaptive filtering algorithms.
-   Improved performance for different environmental noise conditions.
-   Additional audio quality evaluation metrics.

## 15. Conclusion

AudioGuard demonstrates the practical application of Digital Signal
Processing techniques in audio enhancement.

By combining spectral subtraction and adaptive noise cancellation, the
application provides two different approaches to reducing unwanted
background noise.

The Streamlit interface makes the system accessible through audio
uploads, processing controls, synchronized waveform visualization, audio
comparison, performance evaluation, and WAV downloads.

The project demonstrates how Python-based DSP algorithms can be
integrated into an interactive application to address a practical
audio-processing problem.

## 16. References

1.  Alan V. Oppenheim and Ronald W. Schafer, *Discrete-Time Signal
    Processing*.
2.  Steven W. Smith, *The Scientist and Engineer's Guide to Digital
    Signal Processing*.
3.  NumPy Documentation -- https://numpy.org/doc/
4.  SciPy Documentation -- https://docs.scipy.org/doc/scipy/
5.  Librosa Documentation -- https://librosa.org/doc/
6.  Streamlit Documentation -- https://docs.streamlit.io/

------------------------------------------------------------------------

**Project:** AudioGuard\
**Team:** CipherX\
**Hackathon:** SiliconSprint 2.0\
**Domain:** Digital Signal Processing
