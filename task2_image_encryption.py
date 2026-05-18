import os
import sys
import time
import random

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    os.system(f"{sys.executable} -m pip install Pillow -q --break-system-packages")
    from PIL import Image, ImageDraw, ImageFilter

# ╔══════════════════════════════════════════════════════════╗
#   IMAGE ENCRYPTION PRO — Pixel Manipulation Engine
#   Intern Infobyte | Cybersecurity Internship Project
#   Features: XOR | Channel Swap | Pixel Shift | Mosaic
#             Random Key Gen | Before/After Compare Save
#             Multi-layer Encryption | Image Stats
# ╚══════════════════════════════════════════════════════════╝

BANNER = """
\033[35m  ██╗███╗   ███╗ ██████╗      ███████╗███╗   ██╗ ██████╗██████╗ ██╗   ██╗██████╗ ████████╗
  ██║████╗ ████║██╔════╝      ██╔════╝████╗  ██║██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝
  ██║██╔████╔██║██║  ███╗     █████╗  ██╔██╗ ██║██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   
  ██║██║╚██╔╝██║██║   ██║     ██╔══╝  ██║╚██╗██║██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   
  ██║██║ ╚═╝ ██║╚██████╔╝     ███████╗██║ ╚████║╚██████╗██║  ██║   ██║   ██║        ██║   
  ╚═╝╚═╝     ╚═╝ ╚═════╝      ╚══════╝╚═╝  ╚═══╝ ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝  \033[0m
\033[33m                    [ Pixel Manipulation Engine | Intern Infobyte ]\033[0m
"""

class C:
    RED    = '\033[91m'
    GREEN  = '\033[92m'
    YELLOW = '\033[93m'
    CYAN   = '\033[96m'
    PURPLE = '\033[95m'
    BOLD   = '\033[1m'
    DIM    = '\033[2m'
    RESET  = '\033[0m'

def clr(text, color): return f"{color}{text}{C.RESET}"
def clear(): os.system('cls' if os.name == 'nt' else 'clear')

# ── Progress Bar ────────────────────────────────────────────
def progress(task, total_rows):
    bar_len = 35
    for i in range(total_rows + 1):
        filled = int(bar_len * i / total_rows)
        bar = clr("█" * filled, C.PURPLE) + clr("░" * (bar_len - filled), C.DIM)
        pct = int(100 * i / total_rows)
        print(f"\r  {clr(task, C.CYAN)} [{bar}] {pct}%", end='', flush=True)
    print(f"  {clr('✔', C.GREEN)}")

# ── Random Key Generator ────────────────────────────────────
def generate_random_key():
    key = random.randint(50, 200)
    print(f"\n  {clr('🔑 Random Key Generated:', C.YELLOW)} {clr(str(key), C.GREEN)}")
    print(f"  {clr('  ⚠ Save this key! You need it to decrypt.', C.RED)}")
    return key

# ── Image Stats ─────────────────────────────────────────────
def show_image_stats(path, label="Image"):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    size_kb = os.path.getsize(path) // 1024
    pixels = w * h
    print(f"\n  {clr(f'[ {label} Stats ]', C.YELLOW)}")
    print(f"  Resolution : {w} x {h} px")
    print(f"  Total Pixels: {pixels:,}")
    print(f"  File Size  : {size_kb} KB")

# ── Before/After Comparison Save ───────────────────────────
def save_comparison(original_path, encrypted_path, out_path="comparison.png"):
    orig = Image.open(original_path).convert("RGB")
    enc  = Image.open(encrypted_path).convert("RGB")

    # Resize both to same height for side by side
    h = 300
    ratio = h / orig.height
    orig_w = int(orig.width * ratio)
    enc_w  = int(enc.width * ratio)

    orig_r = orig.resize((orig_w, h))
    enc_r  = enc.resize((enc_w, h))

    # Create side by side canvas with labels
    gap = 10
    label_h = 30
    total_w = orig_w + enc_w + gap
    canvas = Image.new("RGB", (total_w, h + label_h), (20, 20, 20))
    canvas.paste(orig_r, (0, label_h))
    canvas.paste(enc_r, (orig_w + gap, label_h))

    # Draw labels
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, orig_w, label_h], fill=(50, 50, 50))
    draw.rectangle([orig_w + gap, 0, total_w, label_h], fill=(50, 50, 50))
    draw.text((orig_w // 2 - 30, 8), "ORIGINAL", fill=(255, 255, 255))
    draw.text((orig_w + gap + enc_w // 2 - 35, 8), "ENCRYPTED", fill=(255, 100, 100))

    canvas.save(out_path)
    print(f"  {clr('✔ Comparison image saved:', C.GREEN)} {out_path}")

# ── Encryption Methods ───────────────────────────────────────

def xor_encrypt_decrypt(src, key, dst):
    img = Image.open(src).convert("RGB")
    px = img.load()
    w, h = img.size
    progress("XOR Processing", h)
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            px[x, y] = (r ^ key, g ^ key, b ^ key)
    img.save(dst)

def channel_swap(src, dst):
    img = Image.open(src).convert("RGB")
    px = img.load()
    w, h = img.size
    progress("Channel Swapping", h)
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            px[x, y] = (b, g, r)
    img.save(dst)

def pixel_shift(src, dst, offset):
    img = Image.open(src).convert("RGB")
    px = img.load()
    w, h = img.size
    progress("Shifting Pixels", h)
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            px[x, y] = ((r + offset) % 256,
                        (g + offset) % 256,
                        (b + offset) % 256)
    img.save(dst)

def mosaic_encrypt(src, dst, block_size=10):
    """
    Randomizes pixel positions within blocks — like a scrambled puzzle.
    Encrypt only (for demo — full reversible version needs seed storage).
    """
    img = Image.open(src).convert("RGB")
    px = img.load()
    w, h = img.size
    progress("Mosaic Scrambling", h // block_size + 1)

    for y in range(0, h - block_size, block_size):
        for x in range(0, w - block_size, block_size):
            # collect pixels in this block
            block = [(px[x + dx, y + dy]) for dy in range(block_size) for dx in range(block_size)]
            random.shuffle(block)
            idx = 0
            for dy in range(block_size):
                for dx in range(block_size):
                    px[x + dx, y + dy] = block[idx]
                    idx += 1
    img.save(dst)

def multi_layer_encrypt(src, key, dst):
    """
    Applies XOR + Channel Swap + Pixel Shift in sequence.
    Much stronger than any single method.
    """
    temp1 = dst.replace('.', '_layer1.')
    temp2 = dst.replace('.', '_layer2.')

    print(f"\n  {clr('Layer 1/3 → XOR', C.CYAN)}")
    xor_encrypt_decrypt(src, key, temp1)

    print(f"  {clr('Layer 2/3 → Channel Swap', C.CYAN)}")
    channel_swap(temp1, temp2)

    print(f"  {clr('Layer 3/3 → Pixel Shift (+key)', C.CYAN)}")
    pixel_shift(temp2, dst, key % 100)

    os.remove(temp1)
    os.remove(temp2)
    print(f"\n  {clr('✔ Multi-layer encryption complete!', C.GREEN)}")

def multi_layer_decrypt(src, key, dst):
    temp1 = dst.replace('.', '_dlayer1.')
    temp2 = dst.replace('.', '_dlayer2.')

    print(f"\n  {clr('Layer 1/3 → Reverse Pixel Shift', C.CYAN)}")
    pixel_shift(src, temp1, -(key % 100))

    print(f"  {clr('Layer 2/3 → Channel Swap (reverse)', C.CYAN)}")
    channel_swap(temp1, temp2)

    print(f"  {clr('Layer 3/3 → XOR Decrypt', C.CYAN)}")
    xor_encrypt_decrypt(temp2, key, dst)

    os.remove(temp1)
    os.remove(temp2)
    print(f"\n  {clr('✔ Multi-layer decryption complete!', C.GREEN)}")

# ── Main App ────────────────────────────────────────────────
def main():
    clear()
    print(BANNER)

    while True:
        print(f"\n  {clr('╔═══ MENU ══════════════════════════════════════╗', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  1  →  XOR Encrypt / Decrypt              {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  2  →  Channel Swap Encrypt / Decrypt     {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  3  →  Pixel Shift Encrypt                {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  4  →  Pixel Shift Decrypt                {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  5  →  Mosaic Scramble (visual demo)      {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  6  →  Multi-Layer Encrypt (strongest)    {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  7  →  Multi-Layer Decrypt                {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  8  →  Generate Random Key               {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  9  →  Save Before/After Comparison      {clr('║', C.PURPLE)}")
        print(f"  {clr('║', C.PURPLE)}  0  →  Exit                              {clr('║', C.PURPLE)}")
        print(f"  {clr('╚═══════════════════════════════════════════════╝', C.PURPLE)}")

        choice = input(f"\n  {clr('>>', C.YELLOW)} ").strip()

        if choice == "0":
            print(f"\n  {clr('Shutting down... Stay secure. 🔐', C.CYAN)}\n")
            break

        if choice == "8":
            generate_random_key()
            continue

        if choice == "9":
            orig = input("  Original image path   : ").strip()
            enc  = input("  Encrypted image path  : ").strip()
            out  = input("  Output path (e.g. compare.png) : ").strip() or "comparison.png"
            if os.path.isfile(orig) and os.path.isfile(enc):
                save_comparison(orig, enc, out)
            else:
                print(clr("  One or both files not found.", C.RED))
            continue

        if choice not in [str(i) for i in range(1, 8)]:
            print(clr("  Invalid choice.", C.RED))
            continue

        src = input("\n  Source image path  : ").strip()
        if not os.path.isfile(src):
            print(clr(f"  File not found: {src}", C.RED))
            continue

        dst = input("  Output image path  : ").strip()
        show_image_stats(src, "Source")

        if choice in ["1", "3", "4", "6", "7"]:
            try:
                key = int(input("  Key (0-255)        : ").strip()) % 256
            except ValueError:
                key = generate_random_key()

        if   choice == "1": xor_encrypt_decrypt(src, key, dst)
        elif choice == "2": channel_swap(src, dst)
        elif choice == "3": pixel_shift(src, dst, key)
        elif choice == "4": pixel_shift(src, dst, -key)
        elif choice == "5": mosaic_encrypt(src, dst)
        elif choice == "6": multi_layer_encrypt(src, key, dst)
        elif choice == "7": multi_layer_decrypt(src, key, dst)

        print(f"\n  {clr('✔ Output saved:', C.GREEN)} {dst}")
        show_image_stats(dst, "Output")

if __name__ == "__main__":
    main()
