"""Turn any image into ASCII art.

Run with no arguments for a small Tkinter window:
    python ascii_art_generator.py

Or from the terminal:
    python ascii_art_generator.py photo.jpg --width 100 --out art.txt
"""

import argparse
import sys

from PIL import Image

CHARS = "@%#*+=-:. "


def image_to_ascii(path, width=100):
    image = Image.open(path).convert("L")
    # Characters are taller than they are wide, so squash the height.
    height = max(1, int(image.height / image.width * width * 0.5))
    image = image.resize((width, height))
    pixels = list(image.getdata())
    rows = []
    for start in range(0, len(pixels), width):
        row = pixels[start:start + width]
        rows.append("".join(CHARS[p * (len(CHARS) - 1) // 255] for p in row))
    return "\n".join(rows)


def run_gui():
    import tkinter as tk
    from tkinter import filedialog, messagebox

    root = tk.Tk()
    root.title("ASCII Art Generator")
    root.configure(bg="#111111")

    output = tk.Text(root, width=110, height=45, bg="#111111", fg="#33ff66",
                     font=("Consolas", 7))
    output.pack(padx=10, pady=10)
    status = tk.Label(root, text="No image selected yet.",
                      bg="#111111", fg="white")
    status.pack(pady=(0, 10))

    def choose_image():
        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.jpg *.jpeg *.png *.webp *.bmp")])
        if not path:
            return
        try:
            art = image_to_ascii(path)
        except Exception as error:  # keep the window alive on a bad file
            messagebox.showerror("Could not read image", str(error))
            return
        output.delete("1.0", tk.END)
        output.insert(tk.END, art)
        status.config(text="Done. Pick another image anytime.")

    def copy_result():
        root.clipboard_clear()
        root.clipboard_append(output.get("1.0", tk.END))

    tk.Button(root, text="Choose Image", command=choose_image,
              bg="#1f9d4d", fg="white").pack(side=tk.LEFT, padx=10, pady=10)
    tk.Button(root, text="Copy Result", command=copy_result).pack(
        side=tk.RIGHT, padx=10, pady=10)
    root.mainloop()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", help="image to convert")
    parser.add_argument("--width", type=int, default=100)
    parser.add_argument("--out", help="write the art to this text file")
    args = parser.parse_args()

    if not args.image:
        run_gui()
        return
    art = image_to_ascii(args.image, width=args.width)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(art)
        print(f"Wrote {args.out}")
    else:
        print(art)


if __name__ == "__main__":
    sys.exit(main())
