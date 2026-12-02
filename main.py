import os

ENTRY = "I missed standup because my robot vacuum barricaded the bedroom door and demanded I watch its 47-minute showreel before letting me out."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
