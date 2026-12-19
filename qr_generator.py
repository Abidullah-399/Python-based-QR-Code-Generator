"""
Custom QR Code Generator & Encoder Tool
Creates a PNG QR code with configurable colors, size, border, and error correction.
"""

from pathlib import Path
import re
import qrcode
from qrcode.constants import (
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
    ERROR_CORRECT_H,
)

ERROR_LEVELS = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}


def valid_color(value: str) -> bool:
    """Accept common color names or hexadecimal colors such as #ffffff."""
    if re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        return True
    # Pillow recognizes many standard color names; validate them before use.
    try:
        from PIL import ImageColor
        ImageColor.getrgb(value)
        return True
    except (ValueError, TypeError):
        return False


def positive_integer(prompt: str, default: int, minimum: int, maximum: int) -> int:
    """Read an integer in a safe range, using a default when input is blank."""
    while True:
        raw = input(f"{prompt} [{default}]: ").strip()
        if not raw:
            return default
        try:
            value = int(raw)
            if minimum <= value <= maximum:
                return value
        except ValueError:
            pass
        print(f"Please enter a whole number from {minimum} to {maximum}.")


def create_qr(data: str, filename: str, fill_color: str = "black",
              back_color: str = "white", box_size: int = 12,
              border: int = 4, error_level: str = "M") -> Path:
    """Generate and save a QR code PNG; return the saved file path."""
    if not data.strip():
        raise ValueError("QR content cannot be empty.")
    if error_level not in ERROR_LEVELS:
        raise ValueError("Error correction must be L, M, Q, or H.")
    if not valid_color(fill_color) or not valid_color(back_color):
        raise ValueError("Please provide valid color names or hex colors.")

    qr = qrcode.QRCode(
        version=None,  # Automatically choose a version that fits the data.
        error_correction=ERROR_LEVELS[error_level],
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(fill_color=fill_color, back_color=back_color)
    output_dir = Path("generated_qr")
    output_dir.mkdir(parents=True, exist_ok=True)

    safe_name = Path(filename).name
    if not safe_name.lower().endswith(".png"):
        safe_name += ".png"

    output_path = output_dir / safe_name
    image.save(output_path, format="PNG")
    return output_path


def main() -> None:
    print("=" * 55)
    print("             CUSTOM QR CODE GENERATOR")
    print("=" * 55)

    data = input("Enter text, URL, or contact information: ").strip()
    if not data:
        print("Content cannot be empty. Exiting.")
        return

    filename = input("Output filename [my_qr.png]: ").strip() or "my_qr.png"
    fill = input("QR foreground color [black]: ").strip() or "black"
    background = input("QR background color [white]: ").strip() or "white"
    box_size = positive_integer("Box size", 12, 1, 50)
    border = positive_integer("Border width", 4, 0, 20)

    level = input("Error correction (L/M/Q/H) [M]: ").strip().upper() or "M"
    while level not in ERROR_LEVELS:
        print("Choose L, M, Q, or H.")
        level = input("Error correction (L/M/Q/H) [M]: ").strip().upper() or "M"

    try:
        saved_path = create_qr(
            data=data,
            filename=filename,
            fill_color=fill,
            back_color=background,
            box_size=box_size,
            border=border,
            error_level=level,
        )
    except (ValueError, OSError) as error:
        print(f"Could not generate QR code: {error}")
        return

    print("\nQR code generated successfully!")
    print(f"Saved file: {saved_path.resolve()}")
    print("Tip: Scan the PNG with a phone camera to verify its contents.")


if __name__ == "__main__":
    main()
