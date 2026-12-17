import os

# Revised after culling 16 candidates: predictable alarm/snooze and dream
# punchlines were dropped; the traffic reversal with the pillow reveal last
# was the strongest third-thought line.
LINE = (
    "Sorry, boss \u2014 traffic was fine. I was the traffic: two hours "
    "horizontal, five alarms ignored, and my pillow was driving."
)

def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) < 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"chars={len(LINE)} words={len(LINE.split())}")

if __name__ == "__main__":
    main()
