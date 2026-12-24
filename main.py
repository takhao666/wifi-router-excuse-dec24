"""Write the entry text to /output/entry.txt."""
import os

TEXT = 'Sorry, I dropped your call: your voice hit my 2.4GHz band, panicked, and filed for a transfer to the microwave.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(TEXT)
