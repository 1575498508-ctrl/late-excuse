import os

text = "My alarm did go off — I just negotiated with it, and it accepted five more minutes as a binding contract."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
