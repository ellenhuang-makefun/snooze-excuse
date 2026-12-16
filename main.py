import os

parts = []
parts.append("I hit snooze: ")
parts.append("nine minutes ")
parts.append("is my transition ")
parts.append("from corpse ")
parts.append("to colleague.")

entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
