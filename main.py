import os

line = "This is Lord Bartholomew, named after a great philosopher — he has since devoted his life to sitting in boxes and screaming at walls at 3 a.m."

print(line)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if out_dir:
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
