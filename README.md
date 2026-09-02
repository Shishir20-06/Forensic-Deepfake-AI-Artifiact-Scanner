# VeritasShield: Forensic Deepfake & AI-Artifact Scanner
**Dual-Domain Convolutional Neural Network (CNN) + High-Dimensional Support Vector Machine (SVM)**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)]()
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-red.svg)](https://pytorch.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.2%2B-orange.svg)](https://scikit-learn.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-teal.svg)](https://fastapi.tiangolo.com/)

**VeritasShield** is a cyber-forensic media analysis platform engineered to detect Deepfakes, Generative Adversarial Network (GAN) artifacts (StyleGAN, ProGAN, StarGAN), Diffusion-generated content (Stable Diffusion, Midjourney, DALL-E), and facial manipulation/face-swaps.

---

## 🏛️ Key Architectural Features

1. **Dual-Domain Forensic Ingestion**:
   - **Stream A (Spatial-Residual Domain)**: Ingests 6-channel composite tensors comprising normalized RGB, **Error Level Analysis (ELA)** compression delta maps, **Steganographic Spatial Rich Model (SRM)** Laplacian high-pass residuals, and Sobel edge boundary gradients.
   - **Stream B (Spectral Domain)**: Ingests 2D Fast Fourier Transform (FFT) magnitude power spectra to expose periodic checkerboard artifacts left by generative transposed convolutions.
2. **VeritasNet CNN Backbone**:
   - Deep multi-stage residual convolutional network with **Squeeze-and-Excitation (SE)** channel attention and Spatial Pyramid Pooling.
   - Outputs a rich **256-dimensional deep forensic latent embedding**.
   - Integrated **Grad-CAM (Gradient-weighted Class Activation Mapping)** engine to generate visual heatmaps pinpointing exact manipulated facial regions.
3. **VeritasSVM High-Dimensional Decision Engine**:
   - Non-linear Support Vector Machine with **Radial Basis Function (RBF) Kernel**:
     $$K(\mathbf{x}, \mathbf{x}') = \exp(-\gamma \|\mathbf{x} - \mathbf{x}'\|^2)$$
   - Fuses the 256-D CNN latent vector with 14 handcrafted statistical forensic descriptors (ELA entropy, noise variance/kurtosis, azimuthal radial power decay slope, and chrominance disparity).
   - Provides calibrated posterior probabilities (Platt scaling) and signed hyperplane margin distances.
4. **Explainable Cyber-Forensic Dashboard & CLI**:
   - Modern dark-mode web dashboard featuring live threat gauges, interactive forensic maps (Grad-CAM vs ELA vs Noise vs FFT), Azimuthal radial decay charts, batch triage, and cryptographic audit certificates.

---

## 📂 Project Structure

```
d:\Convolutional Neural Network\
├── veritas_shield/
│   ├── core/
│   │   ├── config.py             # Global thresholds, device manager & paths
│   │   ├── preprocessor.py       # ELA, SRM/Laplacian noise, 2D FFT, Azimuthal average
│   │   ├── cnn_model.py          # VeritasNet (Dual-stream CNN + SE-Blocks + Grad-CAM)
│   │   ├── svm_classifier.py     # VeritasSVM (RBF kernel + Calibrated probabilities)
│   │   ├── hybrid_engine.py      # Multi-modal scanner unifying CNN + SVM + Heuristics
│   │   └── reporter.py           # Cryptographic JSON, Markdown & HTML report builder
│   ├── web/
│   │   ├── app.py                # FastAPI backend & REST endpoints
│   │   ├── static/               # CSS styles & client-side JavaScript
│   │   └── templates/            # Cyber-forensic lab UI (index.html)
│   ├── training/
│   │   ├── dataset_generator.py  # Synthetic forensic sample & benchmark generator
│   │   ├── train_cnn.py          # VeritasNet PyTorch training loop
│   │   └── train_svm.py          # VeritasSVM fitting & evaluation pipeline
│   └── models/
│       ├── veritas_cnn.pt        # Pretrained VeritasNet weights
│       └── veritas_svm.joblib    # Pretrained VeritasSVM model & scaler
├── assets/
│   └── samples/                  # Pre-packaged authentic & synthetic demo images
├── tests/                        # Comprehensive unit & integration test suite
├── veritas_cli.py                # Standalone CLI tool
├── run_server.py                 # 1-click web launcher
└── requirements.txt              # Dependencies
```

---

## ⚡ Quick Start

### 1. Installation

```bash
pip install -r requirements.txt
```

### 2. Launch the Cyber-Forensic Web Lab

```bash
python run_server.py
```
Open your browser and navigate to **`http://127.0.0.1:8000`**.

---

## 💻 Command-Line Interface (CLI)

### Scan a Single Image
```bash
python veritas_cli.py scan assets/samples/gan_deepfake_sample.jpg
```

**Generate Printable HTML Certificate:**
```bash
python veritas_cli.py scan assets/samples/diffusion_ai_sample.jpg --export-html report.html
```

**Output Raw JSON:**
```bash
python veritas_cli.py scan assets/samples/authentic_sample_1.jpg --json
```

### Batch Scan a Directory
```bash
python veritas_cli.py batch assets/samples/ --export-csv batch_results.csv
```

### Train / Fine-Tune Models
```bash
# Train both CNN and SVM
python veritas_cli.py train --samples 300 --epochs 5

# Train only SVM
python veritas_cli.py train --target svm --samples 300
```

---

## 🔬 Forensic Threat Tiers

| Threat Tier | AI Probability | Description |
| :--- | :--- | :--- |
| **`AUTHENTIC`** | **0% – 25%** | Organic camera capture. Natural PRNU noise, uniform compression, smooth spectral decay. |
| **`LOW RISK`** | **25% – 45%** | Probable authentic media with minor digital compression or standard post-processing. |
| **`SUSPICIOUS`** | **45% – 70%** | Elevated synthetic indicators. Localized compression disparities or frequency anomalies. |
| **`DEEPFAKE / AI`** | **70% – 100%** | High-confidence synthetic media. High-frequency GAN grid artifacts and neural smoothing. |

---

## 🧪 Running Automated Tests

Run the full automated test suite:

```bash
python -m unittest discover -s tests -p "test_*.py"
```

---

## 📄 License
MIT License. Built for forensic digital evidence investigation and AI safety research.
