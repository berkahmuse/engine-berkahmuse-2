import os

# Loop-back formula: the final frame equals frame 0, so the Short
# restarts seamlessly while tomorrow's question stays open.
ENTRY = (
    "0-2s:06:00 alarm,wallet↑frame;“AI farmed,I slept—how?”open-loop. "
    "CAP:1-word Montserrat800 low-ctr,yellow $/time/verb. "
    "2-8s02:00claim;8-14 03:30swap;14-20 05:00stake;20-25 rehook:gas-fail;"
    "25-30 +1240pts+“tomorrow?”;end=frame0."
    "Flow9:16,11Labs1.1x,CapCut autocap,cut<.3s;reuse3locks"
)


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
