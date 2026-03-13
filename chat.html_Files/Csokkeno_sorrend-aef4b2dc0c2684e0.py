# sort_script.py

file_path = "YakuzaMagyar.txt"

with open(file_path, 'r', encoding='utf-8') as file:
    lines = file.readlines()

# Rendezzük a sorokat hossz alapján csökkenő sorrendben
lines.sort(key=len, reverse=True)

with open(file_path, 'w', encoding='utf-8') as file:
    file.writelines(lines)

print("A sorok csökkenő hosszúságú sorrendbe rendezve.")
