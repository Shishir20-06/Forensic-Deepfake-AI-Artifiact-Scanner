"""
VeritasShield Forensic Lab - 1-Click Server Runner
"""

import sys
import uvicorn
from veritas_shield.core.config import ForensicConfig
from veritas_shield.training.dataset_generator import ForensicDatasetGenerator


def main():
    print("=" * 65)
    print("🛡️  VERITASSHIELD: Forensic Deepfake & AI-Artifact Lab")
    print("   Dual-Domain CNN + High-Dimensional SVM Engine")
    print("=" * 65)

    # Ensure demo assets exist
    ForensicDatasetGenerator.create_sample_assets()

    print("\n[*] Starting Forensic Web Server on http://127.0.0.1:8000 ...")
    print("[*] Open your browser and navigate to: http://127.0.0.1:8000\n")

    uvicorn.run("veritas_shield.web.app:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
