ENTRY = "I clock out at 12% — one percent more and I'd have to watch you text your ex from my deathbed."

assert 1 <= len(ENTRY.encode("utf-8")) <= 140
assert "\n" not in ENTRY

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
