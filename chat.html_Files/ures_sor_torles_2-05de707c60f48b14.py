import os
import re

# a python fájl mellet megkeresi az itt találhata fájl név minta alapján az összes fájlt 
# és a fájl végéről kitörli az összes üres sort

# Konstans a fájlnevek mintájához
FILE_PATTERN = r'.*\.txt'

def process_xml_files():
    # Aktuális mappa
    current_directory = os.getcwd()

    # Regex a fájlok kereséséhez
    pattern = re.compile(FILE_PATTERN)

    # Az összes fájl feldolgozása az aktuális mappában
    for filename in os.listdir(current_directory):
        if pattern.match(filename):
            filepath = os.path.join(current_directory, filename)
            with open(filepath, 'r', encoding='utf-8') as file:
                lines = file.readlines()

            # Az összes sort egy listába tároljuk
            all_lines = []
            for line in reversed(lines):
                if line.strip() != '' or len(all_lines) > 0:
                    all_lines.insert(0, line)

            # Megvizsgáljuk, hogy az utolsó sor üres sor-e
            if all_lines and all_lines[-1][-1] == '\n':
                # Ha igen, eltávolítjuk a sortörést
                all_lines[-1] = all_lines[-1].rstrip('\n')

            # A lista tartalmát írjuk ki a fájlba
            with open(filepath, 'w', encoding='utf-8') as file:
                file.writelines(all_lines)

if __name__ == "__main__":
    process_xml_files()