import sys
import argparse
from pathlib import Path
import json

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from veritas_shield.core.config import ForensicConfig
from veritas_shield.core.hybrid_engine import HybridForensicScanner
from veritas_shield.core.reporter import ForensicReporter
from veritas_shield.training.dataset_generator import ForensicDatasetGenerator
from veritas_shield.training.train_cnn import train_cnn_model
from veritas_shield.training.train_svm import train_svm_model


def print_banner():
    banner = r"""
======================================================================
  __      __        _ _            _____ _     _      _     _ 
  \ \    / /       (_) |          / ____| |   (_)    | |   | |
   \ \  / /__ _ __  _| |_ __ _ __| (___ | |__  _  ___| | __| |
    \ \/ / _ \ '__| | | __/ _` / __\___ \| '_ \| |/ _ \ |/ _` |
     \  /  __/ |  | | | || (_| \__ \___) | | | | |  __/ | (_| |
      \/ \___|_|  |_|_|\__\__,_|___/_____/|_| |_|_|\___|_|\__,_|
      
  Forensic Deepfake & AI-Artifact Scanner • CNN + SVM Architecture
======================================================================
"""
    print(banner)


def cmd_scan(args):
    """Scan a single image and output forensic diagnostics."""
    image_path = Path(args.image)
    if not image_path.exists():
        print(f"Error: Target file not found: {image_path}", file=sys.stderr)
        sys.exit(1)

    print(f"[*] Ingesting evidence: {image_path.resolve()}")
    print("[*] Initializing VeritasNet CNN + VeritasSVM Engine...")
    scanner = HybridForensicScanner()

    result = scanner.scan_image(image_path)
    result["filename"] = image_path.name

    if args.json:
        print(ForensicReporter.generate_json_report(result))
        return

    risk = result["risk_assessment"]
    models = result["model_scores"]
    sub = result["sub_artifacts"]
    crypto = result["cryptographic_proof"]
    spec = result["spectral_diagnostics"]
    exif = result["metadata_audit"]

    # Threat Tier Terminal Colors
    color_code = "\033[92m" if risk["verdict"] == "AUTHENTIC" else (
        "\033[94m" if risk["verdict"] == "LOW RISK" else (
            "\033[93m" if risk["verdict"] == "SUSPICIOUS" else "\033[91m"
        )
    )
    reset_code = "\033[0m"

    print("\n" + "="*70)
    print(f"  FORENSIC VERDICT: {color_code}{risk['verdict']}{reset_code}")
    print(f"  AI SYNTHETIC PROBABILITY: {color_code}{risk['ai_probability']}%{reset_code}")
    print(f"  AUTHENTIC PROBABILITY:    {risk['authentic_probability']}%")
    print(f"  SVM HYPERPLANE MARGIN:    {risk['margin_distance']}")
    print(f"  DIAGNOSTIC SUMMARY:       {risk['description']}")
    print("="*70)

    print("\n[+] MULTI-MODEL DUAL-DOMAIN METRICS:")
    print(f"  |-- VeritasNet Dual-Stream CNN: {models['cnn_ai_probability']}% AI Probability")
    print(f"  |-- VeritasSVM (RBF Kernel):    {models['svm_ai_probability']}% AI Probability")
    print(f"  |-- High-Freq Energy Ratio:     {spec['high_frequency_ratio']}")
    print(f"  \\-- Frequency Peak Anomalies:   {spec['spectral_peak_anomalies']} anomaly spikes")

    print("\n[+] GENERATIVE ARTIFACT BREAKDOWN:")
    print(f"  |-- GAN Periodic Grid Score:    {sub['gan_signature_score']}/100")
    print(f"  |-- Diffusion Smoothness Score: {sub['diffusion_smoothness_score']}/100")
    print(f"  |-- Splicing/ELA Delta Score:   {sub['splicing_compression_score']}/100")
    print(f"  \\-- Chrominance Disparity:      {sub['chromatic_anomaly_score']}/100")

    print("\n[+] CRYPTOGRAPHIC CHAIN OF CUSTODY:")
    print(f"  |-- SHA-256: {crypto['sha256']}")
    print(f"  |-- MD5:     {crypto['md5']}")
    print(f"  |-- Size:    {crypto['byte_size']} bytes")
    print(f"  \\-- Hardware:{' Verified' if exif['has_camera_hardware'] else ' Stripped / Synthetic'}")
    print("="*70 + "\n")

    if args.export_html:
        html_content = ForensicReporter.generate_html_certificate(result, filename=image_path.name)
        out_path = Path(args.export_html)
        out_path.write_text(html_content, encoding="utf-8")
        print(f"[+] Forensic audit certificate saved to: {out_path.resolve()}")

    if args.export_json:
        ForensicReporter.generate_json_report(result, output_path=args.export_json)
        print(f"[+] Forensic audit JSON saved to: {Path(args.export_json).resolve()}")


def cmd_batch(args):
    """Scan all images in a directory."""
    target_dir = Path(args.dir)
    if not target_dir.exists() or not target_dir.is_dir():
        print(f"Error: Directory not found: {target_dir}", file=sys.stderr)
        sys.exit(1)

    scanner = HybridForensicScanner()
    image_extensions = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
    image_files = [f for f in target_dir.iterdir() if f.suffix.lower() in image_extensions]

    if not image_files:
        print(f"No image files found in {target_dir}")
        return

    print(f"[*] Found {len(image_files)} images in {target_dir}. Processing batch audit...")
    print("-" * 80)
    print(f"{'FILENAME':<30} | {'VERDICT':<18} | {'AI %':<8} | {'SVM MARGIN':<10}")
    print("-" * 80)

    rows = []
    for img_p in image_files:
        try:
            res = scanner.scan_image(img_p)
            risk = res["risk_assessment"]
            print(f"{img_p.name[:28]:<30} | {risk['verdict']:<18} | {risk['ai_probability']:<7}% | {risk['margin_distance']:<10}")
            rows.append({
                "filename": img_p.name,
                "verdict": risk["verdict"],
                "ai_prob": risk["ai_probability"],
                "svm_margin": risk["margin_distance"],
                "sha256": res["cryptographic_proof"]["sha256"]
            })
        except Exception as e:
            print(f"{img_p.name[:28]:<30} | ERROR: {str(e)[:35]}")

    print("-" * 80)

    if args.export_csv:
        import csv
        with open(args.export_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["filename", "verdict", "ai_prob", "svm_margin", "sha256"])
            writer.writeheader()
            writer.writerows(rows)
        print(f"[+] Exported batch results to: {Path(args.export_csv).resolve()}")


def cmd_train(args):
    """Train VeritasNet CNN and VeritasSVM."""
    if args.target in ["all", "cnn"]:
        print("\n[+] --- Training VeritasNet Dual-Stream CNN ---")
        train_cnn_model(num_samples=args.samples, epochs=args.epochs)

    if args.target in ["all", "svm"]:
        print("\n[+] --- Training VeritasSVM Classifier ---")
        train_svm_model(num_samples=args.samples)


def cmd_samples(args):
    """Generate demo sample images in assets/samples."""
    print(f"[*] Generating curated forensic benchmarks in: {ForensicConfig.SAMPLES_DIR}...")
    ForensicDatasetGenerator.create_sample_assets()
    print("[+] Demo benchmark samples created successfully!")


def cmd_serve(args):
    """Boot FastAPI Web Lab Server."""
    import uvicorn
    print(f"[*] Launching VeritasShield Forensic Lab on http://{args.host}:{args.port}")
    uvicorn.run("veritas_shield.web.app:app", host=args.host, port=args.port, reload=args.reload)


def main():
    print_banner()
    parser = argparse.ArgumentParser(description="VeritasShield Forensic Scanner CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Scan
    p_scan = subparsers.add_parser("scan", help="Scan a single image")
    p_scan.add_argument("image", type=str, help="Path to evidence image")
    p_scan.add_argument("--json", action="store_true", help="Output raw JSON")
    p_scan.add_argument("--export-html", type=str, default=None, help="Save printable HTML certificate")
    p_scan.add_argument("--export-json", type=str, default=None, help="Save JSON audit report to file")

    # Batch
    p_batch = subparsers.add_parser("batch", help="Batch scan a directory")
    p_batch.add_argument("dir", type=str, help="Directory containing media")
    p_batch.add_argument("--export-csv", type=str, default=None, help="Save batch CSV results")

    # Train
    p_train = subparsers.add_parser("train", help="Train CNN and SVM models")
    p_train.add_argument("--target", choices=["all", "cnn", "svm"], default="all", help="Target model to train")
    p_train.add_argument("--samples", type=int, default=300, help="Number of synthetic samples")
    p_train.add_argument("--epochs", type=int, default=5, help="CNN training epochs")

    # Samples
    subparsers.add_parser("generate-samples", help="Generate demo benchmark images")

    # Serve
    p_serve = subparsers.add_parser("serve", help="Launch Web Forensic Lab")
    p_serve.add_argument("--host", type=str, default="127.0.0.1", help="Host address")
    p_serve.add_argument("--port", type=int, default=8000, help="Port number")
    p_serve.add_argument("--reload", action="store_true", help="Auto-reload on code change")

    args = parser.parse_args()

    if args.command == "scan":
        cmd_scan(args)
    elif args.command == "batch":
        cmd_batch(args)
    elif args.command == "train":
        cmd_train(args)
    elif args.command == "generate-samples":
        cmd_samples(args)
    elif args.command == "serve":
        cmd_serve(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
