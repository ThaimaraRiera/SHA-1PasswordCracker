import hashlib
from typing import Optional

def crack_sha1(hash_str: str, use_salts: bool = False,
               pw_file: str = "top-10000-passwords.txt",
               salts_file: str = "known-salts.txt") -> str:
    target = hash_str.lower().strip()
    try:
        with open(pw_file, "r", encoding="utf-8", errors="ignore") as f:
            passwords = [line.rstrip("\n\r") for line in f if line.strip() != ""]
    except FileNotFoundError:
        return "PASSWORD NOT IN DATABASE"
    if use_salts:
        try:
            with open(salts_file, "r", encoding="utf-8", errors="ignore") as sf:
                salts = [s.rstrip("\n\r") for s in sf if s.strip() != ""]
        except FileNotFoundError:
            salts = []
    else:
        salts = []

    for pwd in passwords:
        h = hashlib.sha1(pwd.encode("utf-8")).hexdigest()
        if h == target:
            return pwd
        if use_salts and salts:
            for s in salts:
                combined = f"{s}{pwd}{s}"
                h2 = hashlib.sha1(combined.encode("utf-8")).hexdigest()
                if h2 == target:
                    return pwd
    return "PASSWORD NOT IN DATABASE"
