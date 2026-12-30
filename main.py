import os
sentence = "In my defense, you left me on the shoe cabinet next to a dying AA battery and a takeout menu from March, so I assumed we were both retired."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
