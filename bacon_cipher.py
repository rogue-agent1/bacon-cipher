#!/usr/bin/env python3
"""bacon_cipher - Bacon's cipher (5-bit binary steganography)."""
import sys
BACON = {chr(i+65): format(i, '05b').replace('0','A').replace('1','B') for i in range(26)}
BACON['J'] = BACON['I']; BACON['V'] = BACON['U']
REV = {}
for k, v in BACON.items():
    if v not in REV: REV[v] = k
def encrypt(text):
    return " ".join(BACON.get(c, "") for c in text.upper() if c.isalpha())
def decrypt(text):
    clean = text.upper().replace(" ","")
    return "".join(REV.get(clean[i:i+5], "?") for i in range(0, len(clean)-4, 5))
if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: bacon_cipher <encrypt|decrypt> <text>"); sys.exit(1)
    cmd, text = sys.argv[1], " ".join(sys.argv[2:])
    print(encrypt(text) if cmd == "encrypt" else decrypt(text))
