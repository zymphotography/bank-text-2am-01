line = "Hi, it's your bank. That 2 a.m. purchase just cleared, and we really need to talk about the inflatable furniture."
print(line)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
