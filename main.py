"""Wi-Fi router excuse entry.

Writes one line (111 characters) to /output/entry.txt: the router's
deadpan excuse for dropping the call.
"""
import os

TEXT = "Sorry, I dropped your call: your voice hit my 2.4GHz band, panicked, and filed for a transfer to the microwave."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(TEXT)

# Verified: 111 characters, within the 160-character gate limit.
