import os
import time
import sys
import random
import string

# ╔══════════════════════════════════════════════════════════╗
#   CAESAR CIPHER PRO — Next Gen Encryption Terminal
#   Intern Infobyte | Cybersecurity Internship Project
#   Features: Encrypt/Decrypt | File Support | ROT13
#             Brute Force | Live Animation | Auto Detect
# ╚══════════════════════════════════════════════════════════╝

BANNER = """
\033[36m  ██████╗ █████╗ ███████╗███████╗ █████╗ ██████╗     ██████╗ ██████╗  ██████╗ 
 ██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗██╔══██╗    ██╔══██╗██╔══██╗██╔═══██╗
 ██║     ███████║█████╗  ███████╗███████║██████╔╝    ██████╔╝██████╔╝██║   ██║
 ██║     ██╔══██║██╔══╝  ╚════██║██╔══██║██╔══██╗    ██╔═══╝ ██╔══██╗██║   ██║
 ╚██████╗██║  ██║███████╗███████║██║  ██║██║  ██║    ██║     ██║  ██║╚██████╔╝
  ╚═════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝    ╚═╝     ╚═╝  ╚═╝ ╚═════╝ \033[0m
\033[33m              [ Next-Gen Encryption Terminal | Intern Infobyte ]\033[0m
"""

# ── Colors ──────────────────────────────────────────────────
class C:
    RED    = '\033[91m'
    GREEN  = '\033[92m'
    YELLOW = '\033[93m'
    CYAN   = '\033[96m'
    BOLD   = '\033[1m'
    DIM    = '\033[2m'
    RESET  = '\033[0m'

def clr(text, color): return f"{color}{text}{C.RESET}"

def clear(): os.system('cls' if os.name == 'nt' else 'clear')

# ── Animated text effect ────────────────────────────────────
def animate_text(text, color=C.CYAN, delay=0.03):
    for ch in text:
        print(clr(ch, color), end='', flush=True)
        time.sleep(delay)
    print()

def loading(msg, duration=1.2):
    frames = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        print(f"\r  {clr(frames[i % len(frames)], C.CYAN)}  {msg}", end='', flush=True)
        time.sleep(0.1)
        i += 1
    print(f"\r  {clr('✔', C.GREEN)}  {msg} Done!")

# ── Core Caesar Logic ───────────────────────────────────────
def caesar(text, shift, mode='encrypt'):
    if mode == 'decrypt': shift = -shift
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)

def rot13(text):
    return caesar(text, 13)

# ── Live encryption animation ───────────────────────────────
def live_encrypt_animation(message, shift):
    print(f"\n  {clr('[ LIVE ENCRYPTION ]', C.YELLOW)}\n")
    result = list(message)
    print(f"  Original  : {clr(message, C.DIM)}")
    sys.stdout.write(f"  Encrypting: ")

    for i, ch in enumerate(message):
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            encrypted_ch = chr((ord(ch) - base + shift) % 26 + base)
            result[i] = encrypted_ch
        sys.stdout.write(clr(result[i], C.CYAN))
        sys.stdout.flush()
        time.sleep(0.06)
    print()
    return ''.join(result)

# ── Auto detect possible shift ──────────────────────────────
def auto_detect_shift(ciphertext):
    common_words = ['the', 'is', 'are', 'and', 'in', 'to', 'of', 'it', 'that', 'was']
    best_shift = 0
    best_score = 0

    for shift in range(1, 26):
        decrypted = caesar(ciphertext, shift, 'decrypt').lower()
        score = sum(decrypted.count(word) for word in common_words)
        if score > best_score:
            best_score = score
            best_shift = shift

    return best_shift

# ── Brute force with highlight ──────────────────────────────
def brute_force(ciphertext):
    print(f"\n  {clr('[ BRUTE FORCE — ALL 25 SHIFTS ]', C.YELLOW)}\n")
    best = auto_detect_shift(ciphertext)
    for shift in range(1, 26):
        result = caesar(ciphertext, shift, 'decrypt')
        tag = clr("  ← MOST LIKELY", C.GREEN) if shift == best else ""
        print(f"  Shift {shift:>2} → {clr(result, C.CYAN)}{tag}")
        time.sleep(0.05)
    print(f"\n  {clr(f'Auto-detected best shift: {best}', C.GREEN)}")

# ── File encrypt/decrypt ────────────────────────────────────
def handle_file(mode):
    filepath = input(f"\n  Enter .txt file path : ").strip()
    if not os.path.isfile(filepath):
        print(clr(f"  File not found: {filepath}", C.RED))
        return

    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    try:
        shift = int(input("  Enter shift value   : ").strip())
    except ValueError:
        print(clr("  Invalid shift.", C.RED))
        return

    loading(f"Processing file ({len(content)} characters)", 1.0)
    result = caesar(content, shift, mode)

    out_name = filepath.replace('.txt', f'_{mode}d.txt')
    with open(out_name, 'w', encoding='utf-8') as f:
        f.write(result)

    print(f"\n  {clr('✔ File saved:', C.GREEN)} {out_name}")
    print(f"  {clr('Preview:', C.YELLOW)} {result[:80]}{'...' if len(result) > 80 else ''}")

# ── Show result box ─────────────────────────────────────────
def show_box(label, original, result, shift):
    print(f"\n  ╔{'═'*46}╗")
    print(f"  ║  {clr(label, C.BOLD):<44}  ║")
    print(f"  ╠{'═'*46}╣")
    print(f"  ║  Shift   : {clr(str(shift), C.YELLOW):<44}  ║")
    print(f"  ║  Input   : {clr(original[:35], C.DIM):<44}  ║")
    print(f"  ║  Output  : {clr(result[:35], C.GREEN):<44}  ║")
    print(f"  ╚{'═'*46}╝")

# ── Main App ────────────────────────────────────────────────
def main():
    clear()
    print(BANNER)
    time.sleep(0.3)

    while True:
        print(f"\n  {clr('╔═══ MENU ══════════════════════════════╗', C.CYAN)}")
        print(f"  {clr('║', C.CYAN)}  1  →  Encrypt a message               {clr('║', C.CYAN)}")
        print(f"  {clr('║', C.CYAN)}  2  →  Decrypt a message               {clr('║', C.CYAN)}")
        print(f"  {clr('║', C.CYAN)}  3  →  ROT13 (quick cipher)            {clr('║', C.CYAN)}")
        print(f"  {clr('║', C.CYAN)}  4  →  Brute Force + Auto Detect       {clr('║', C.CYAN)}")
        print(f"  {clr('║', C.CYAN)}  5  →  Encrypt a .txt File             {clr('║', C.CYAN)}")
        print(f"  {clr('║', C.CYAN)}  6  →  Decrypt a .txt File             {clr('║', C.CYAN)}")
        print(f"  {clr('║', C.CYAN)}  7  →  Exit                            {clr('║', C.CYAN)}")
        print(f"  {clr('╚═══════════════════════════════════════╝', C.CYAN)}")

        choice = input(f"\n  {clr('>>', C.YELLOW)} ").strip()

        if choice == "7":
            animate_text("\n  Logging out... Stay curious. 🔐", C.CYAN)
            break

        if choice in ["5", "6"]:
            handle_file('encrypt' if choice == "5" else 'decrypt')
            continue

        if choice == "3":
            msg = input("\n  Enter message : ").strip()
            if not msg: continue
            loading("Applying ROT13", 0.8)
            result = rot13(msg)
            show_box("ROT13 RESULT", msg, result, 13)
            continue

        if choice == "4":
            msg = input("\n  Enter ciphertext : ").strip()
            if not msg: continue
            brute_force(msg)
            continue

        if choice not in ["1", "2"]:
            print(clr("  Invalid option.", C.RED))
            continue

        msg = input("\n  Enter message : ").strip()
        if not msg:
            print(clr("  Message can't be empty.", C.RED))
            continue

        try:
            shift = int(input("  Enter shift   : ").strip())
        except ValueError:
            print(clr("  Shift must be a number.", C.RED))
            continue

        if choice == "1":
            result = live_encrypt_animation(msg, shift)
            show_box("ENCRYPTED", msg, result, shift)
        else:
            loading("Decrypting", 0.8)
            result = caesar(msg, shift, 'decrypt')
            show_box("DECRYPTED", msg, result, shift)

if __name__ == "__main__":
    main()
