import os

def process_file(file_path):
    # Új fájl neve a kimenethez
    output_file = os.path.splitext(file_path)[0] + '_output.txt'

    with open(file_path, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
        for line in infile:
            # Csak azoknál a soroknál, ahol alsóvonal van
            if '_' in line:
                parts = line.split(',', 1)  # Az első vessző alapján szétvágjuk a sorokat, de csak az első vesszőt nézzük
                if len(parts) == 2:
                    # Az első részhez hozzáadjuk a '÷' jelet, majd a másodikhoz is, de az összes többi karaktert érintetlenül hagyjuk
                    modified_line = f"÷{parts[0]},÷{parts[1]}"
                    outfile.write(modified_line)
                else:
                    # Ha valamiért nincs vessző, csak kiírjuk a sort változtatás nélkül
                    outfile.write(line)
            else:
                # Ha nincs alsóvonal, csak írjuk ki a sort változtatás nélkül
                outfile.write(line)

    print(f"A fájl feldolgozva: {output_file}")

# Húzd rá a szükséges szöveges fájlt a programra
if __name__ == "__main__":
    file_path = input("Húzd rá a fájlt ide, vagy add meg az útvonalát: ").strip('"')
    process_file(file_path)
