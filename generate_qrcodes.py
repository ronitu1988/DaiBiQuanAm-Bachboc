#!/usr/bin/env python3
"""
Generate 100 QR code images for Bách Bốc QR website.

Usage:
    python3 generate_qrcodes.py https://your-domain.com

If no argument is given, uses https://YOUR-DOMAIN.com as placeholder.
"""

import sys
import os
import qrcode

def main():
    if len(sys.argv) > 1:
        base = sys.argv[1].rstrip("/")
    else:
        base = "https://bachboc-qr.onrender.com/"
        # base = "localhost:8080"

    # Ensure we point to the pdfs folder
    if not base.endswith("/pdfs"):
        base_url = f"{base}/pdfs"
    else:
        base_url = base

    output_dir = os.path.join(os.path.dirname(__file__) or ".", "qrcodes")
    os.makedirs(output_dir, exist_ok=True)

    print(f"Generating 100 QR codes pointing to: {base_url}/XXX.pdf")
    print(f"Output folder: {output_dir}\n")

    for i in range(1, 101):
        num = f"{i:03d}"
        url = f"{base_url}/{num}.pdf"

        qr = qrcode.QRCode(
            version=2,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=8,
            border=2,
        )
        qr.add_data(url)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        img.save(os.path.join(output_dir, f"{num}.png"))

        if i % 20 == 0:
            print(f"  ✓ {i}/100")

    print("\nDone! All 100 QR codes generated.")
    print("Remember to redeploy the updated qrcodes/ folder.")

if __name__ == "__main__":
    main()
