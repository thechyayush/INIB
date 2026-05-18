import re
import os
import time
import random
import string
import math
import hashlib

# ╔══════════════════════════════════════════════════════════╗
#   PASSWORD ANALYZER PRO — Security Intelligence Tool
#   Intern Infobyte | Cybersecurity Internship Project
#   Features: Strength Analysis | Entropy | Crack Time
#             Password Generator | Breach Simulation
#             Live Typing Mode | Passphrase Check
# ╚══════════════════════════════════════════════════════════╝

BANNER = """
\033[92m  ██████╗  █████╗ ███████╗███████╗    ██████╗ ██████╗  ██████╗ 
  ██╔══██╗██╔══██╗██╔════╝██╔════╝    ██╔══██╗██╔══██╗██╔═══██╗
  ██████╔╝███████║███████╗███████╗    ██████╔╝██████╔╝██║   ██║
  ██╔═══╝ ██╔══██║╚════██║╚════██║    ██╔═══╝ ██╔══██╗██║   ██║
  ██║     ██║  ██║███████║███████║    ██║     ██║  ██║╚██████╔╝
  ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝    ╚═╝     ╚═╝  ╚═╝ ╚═════╝ \033[0m
\033[33m          [ Security Intelligence Tool | Intern Infobyte ]\033[0m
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

COMMON_PASSWORDS = [
    "password", "123456", "123456789", "qwerty", "abc123", "password1",
    "iloveyou", "admin", "welcome", "monkey", "letmein", "dragon",
    "master", "sunshine", "princess", "shadow", "superman", "football",
    "pass@123", "admin@123", "india123", "password@1", "test1234"
]

# simulated breach database (hashed) — for educational demo
BREACH_HASHES = {hashlib.md5(p.encode()).hexdigest() for p in COMMON_PASSWORDS}

# ── Entropy ─────────────────────────────────────────────────
def get_entropy(password):
    pool = 0
    if re.search(r'[a-z]', password): pool += 26
    if re.search(r'[A-Z]', password): pool += 26
    if re.search(r'[0-9]', password): pool += 10
    if re.search(r'[^a-zA-Z0-9]', password): pool += 32
    return round(len(password) * math.log2(pool), 2) if pool else 0

# ── Crack Time ──────────────────────────────────────────────
def crack_time(entropy):
    # 10 billion guesses/sec (high-end GPU cluster)
    secs = (2 ** entropy) / 10_000_000_000
    if secs < 0.001:   return clr("Instantly ⚡", C.RED)
    if secs < 1:       return clr(f"~{secs*1000:.0f} milliseconds", C.RED)
    if secs < 60:      return clr(f"~{secs:.0f} seconds", C.RED)
    if secs < 3600:    return clr(f"~{secs/60:.0f} minutes", C.YELLOW)
    if secs < 86400:   return clr(f"~{secs/3600:.0f} hours", C.YELLOW)
    if secs < 2592000: return clr(f"~{secs/86400:.0f} days", C.YELLOW)
    if secs < 3.15e7:  return clr(f"~{secs/2592000:.0f} months", C.GREEN)
    if secs < 3.15e9:  return clr(f"~{secs/3.15e7:.0f} years", C.GREEN)
    return clr("Centuries+ 🛡️", C.GREEN)

# ── Animated Strength Bar ───────────────────────────────────
def strength_bar(score, max_score=10):
    filled = int((score / max_score) * 20)
    empty  = 20 - filled

    if score <= 3:   color = C.RED
    elif score <= 6: color = C.YELLOW
    else:            color = C.GREEN

    bar = clr("█" * filled, color) + clr("░" * empty, C.DIM)
    return f"[{bar}] {score}/{max_score}"

# ── Breach Check (simulated) ────────────────────────────────
def breach_check(password):
    h = hashlib.md5(password.encode()).hexdigest()
    if h in BREACH_HASHES:
        return clr("  🚨 FOUND IN BREACH DATABASE — Change immediately!", C.RED)
    return clr("  ✅ Not found in known breach list", C.GREEN)

# ── Core Analyzer ───────────────────────────────────────────
def analyze(password):
    score = 0
    checks = []
    tips   = []

    # Length
    l = len(password)
    if   l >= 16: score += 4; checks.append(clr(f"  ✅ Length excellent ({l} chars)", C.GREEN))
    elif l >= 12: score += 3; checks.append(clr(f"  ✅ Length good ({l} chars)", C.GREEN))
    elif l >= 8:  score += 2; checks.append(clr(f"  ⚠️  Length okay ({l} chars)", C.YELLOW)); tips.append("Use 12+ characters")
    else:         score += 0; checks.append(clr(f"  ❌ Too short ({l} chars)", C.RED)); tips.append("Use at least 8 characters (12+ recommended)")

    # Variety
    checks_map = [
        (r'[A-Z]',       "Uppercase letters",    1, "Add uppercase letters (A-Z)"),
        (r'[a-z]',       "Lowercase letters",    1, "Add lowercase letters (a-z)"),
        (r'[0-9]',       "Numbers",              1, "Include numbers (0-9)"),
        (r'[^a-zA-Z0-9]',"Special characters",   2, "Add special chars like @#$!&"),
    ]
    for pattern, label, pts, tip in checks_map:
        if re.search(pattern, password):
            score += pts
            checks.append(clr(f"  ✅ {label} present", C.GREEN))
        else:
            checks.append(clr(f"  ❌ No {label.lower()}", C.RED))
            tips.append(tip)

    # Penalties
    if password.lower() in COMMON_PASSWORDS:
        score = max(0, score - 4)
        checks.append(clr("  🚨 Extremely common password", C.RED))
        tips.append("Never use commonly known passwords")

    if re.search(r'(.)\1{2,}', password):
        score = max(0, score - 1)
        checks.append(clr("  ⚠️  Repeated characters detected", C.YELLOW))
        tips.append("Avoid 3+ repeating characters in a row")

    if re.search(r'(012|123|234|345|456|567|678|789|abc|bcd|cde)', password.lower()):
        score = max(0, score - 1)
        checks.append(clr("  ⚠️  Sequential pattern found", C.YELLOW))
        tips.append("Avoid patterns like '123' or 'abc'")

    # Strength
    if   score <= 2:  strength = clr("VERY WEAK  ☠️ ", C.RED)
    elif score <= 4:  strength = clr("WEAK       ⚠️ ", C.RED)
    elif score <= 6:  strength = clr("MODERATE   🔶", C.YELLOW)
    elif score <= 8:  strength = clr("STRONG     💪", C.GREEN)
    else:             strength = clr("VERY STRONG 🛡️", C.GREEN)

    return {
        "score": score, "strength": strength,
        "checks": checks, "tips": tips,
        "entropy": get_entropy(password),
        "crack": crack_time(get_entropy(password)),
        "breach": breach_check(password),
        "bar": strength_bar(score)
    }

# ── Display Result ───────────────────────────────────────────
def display(r):
    print(f"\n  ╔{'═'*50}╗")
    print(f"  ║  Strength   : {r['strength']:<40}  ║")
    print(f"  ║  Score      : {r['bar']:<40}  ║")
    print(f"  ║  Entropy    : {str(r['entropy']) + ' bits':<40}  ║")
    print(f"  ║  Crack Time : {r['crack']:<40}  ║")
    print(f"  ╠{'═'*50}╣")
    print(f"  ║  {'ANALYSIS':<50}  ║")
    print(f"  ╠{'═'*50}╣")
    for c in r["checks"]:
        print(f"  ║{c:<55}║")
    print(f"  ╠{'═'*50}╣")
    print(f"  ║  BREACH CHECK{' '*38}║")
    print(f"  ║{r['breach']:<55}║")
    if r["tips"]:
        print(f"  ╠{'═'*50}╣")
        print(f"  ║  {'SUGGESTIONS':<50}  ║")
        print(f"  ╠{'═'*50}╣")
        for t in r["tips"]:
            print(f"  ║  → {clr(t, C.CYAN):<54}║")
    print(f"  ╚{'═'*50}╝")

# ── Password Generator ───────────────────────────────────────
def generate_password():
    print(f"\n  {clr('[ PASSWORD GENERATOR ]', C.YELLOW)}\n")

    try:
        length = int(input(f"  Desired length (min 12) : ").strip())
        length = max(12, length)
    except ValueError:
        length = 16

    use_special = input("  Include special chars? (y/n) : ").strip().lower() == 'y'

    charset = string.ascii_letters + string.digits
    if use_special: charset += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    # Guarantee at least one of each type
    pwd = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
    ]
    if use_special:
        pwd.append(random.choice("!@#$%^&*"))

    pwd += [random.choice(charset) for _ in range(length - len(pwd))]
    random.shuffle(pwd)
    password = ''.join(pwd)

    print(f"\n  {clr('Generated Password:', C.GREEN)}")
    print(f"\n  {clr('  ' + password, C.BOLD)}\n")

    # Show its strength too
    print(f"  Analyzing generated password...")
    time.sleep(0.5)
    display(analyze(password))

# ── Passphrase Checker ───────────────────────────────────────
def check_passphrase():
    print(f"\n  {clr('[ PASSPHRASE STRENGTH ]', C.YELLOW)}")
    print(f"  {clr('(A passphrase is like: correct-horse-battery-staple)', C.DIM)}\n")
    phrase = input("  Enter passphrase : ").strip()
    words = len(phrase.split())
    # Each dictionary word = ~11 bits of entropy (65k word list)
    entropy = words * 11
    secs = (2 ** entropy) / 10_000_000_000

    print(f"\n  Words detected : {words}")
    print(f"  Entropy        : ~{entropy} bits")
    print(f"  Crack time     : {crack_time(entropy)}")
    if words >= 5:
        print(clr("  ✅ Strong passphrase!", C.GREEN))
    elif words >= 3:
        print(clr("  ⚠️  Decent — add more words for better security", C.YELLOW))
    else:
        print(clr("  ❌ Too short — use at least 4-5 random words", C.RED))

# ── Main App ────────────────────────────────────────────────
def main():
    clear()
    print(BANNER)

    while True:
        print(f"\n  {clr('╔═══ MENU ══════════════════════════════════╗', C.GREEN)}")
        print(f"  {clr('║', C.GREEN)}  1  →  Analyze a password               {clr('║', C.GREEN)}")
        print(f"  {clr('║', C.GREEN)}  2  →  Generate a strong password        {clr('║', C.GREEN)}")
        print(f"  {clr('║', C.GREEN)}  3  →  Check passphrase strength         {clr('║', C.GREEN)}")
        print(f"  {clr('║', C.GREEN)}  4  →  Exit                              {clr('║', C.GREEN)}")
        print(f"  {clr('╚═══════════════════════════════════════════╝', C.GREEN)}")

        choice = input(f"\n  {clr('>>', C.YELLOW)} ").strip()

        if choice == "4":
            print(f"\n  {clr('Stay safe. Use strong passwords! 🛡️', C.GREEN)}\n")
            break
        elif choice == "1":
            pwd = input(f"\n  {clr('Enter password :', C.CYAN)} ")
            if not pwd:
                print(clr("  Empty password.", C.RED))
                continue
            print(f"\n  {clr('Analyzing...', C.DIM)}", end='')
            for _ in range(3): time.sleep(0.2); print(clr(".", C.DIM), end='', flush=True)
            print()
            display(analyze(pwd))
        elif choice == "2":
            generate_password()
        elif choice == "3":
            check_passphrase()
        else:
            print(clr("  Invalid option.", C.RED))

if __name__ == "__main__":
    main()
