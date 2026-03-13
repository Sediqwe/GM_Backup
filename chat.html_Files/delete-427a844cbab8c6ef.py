import os
import shutil

# 🔁 Gyökérmappa: a szkript saját mappája
ROOT_DIR = os.path.dirname(os.path.realpath(__file__))

def is_inside_text_folder(path):
    """
    Megnézi, hogy az adott útvonal bármely szülője TEXT mappa-e
    """
    path = os.path.normpath(path).lower()
    parts = path.split(os.sep)
    return "text" in parts

def get_all_parent_dirs(path, stop_at):
    """
    Visszaadja az összes szülőkönyvtárat a stop_at mappáig
    """
    path = os.path.normpath(path)
    stop_at = os.path.normpath(stop_at)
    collected = set()
    while True:
        path = os.path.dirname(path)
        if path == stop_at or not path.startswith(stop_at) or path in collected:
            break
        collected.add(path)
    return collected

def scan_and_preserve_text_paths(root_dir):
    """
    Összegyűjti a TEXT mappákat, azok tartalmát, és a szülőkönyvtárakat
    """
    preserved_paths = set()
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Megtartjuk a fájlokat és a szülőmappáikat, ha 'text' mappában vannak
        if "text" in os.path.normpath(dirpath).lower().split(os.sep):
            preserved_paths.add(dirpath)
            for f in filenames:
                full_path = os.path.join(dirpath, f)
                preserved_paths.add(full_path)
            # Hozzáadjuk a szülőket is, hogy a struktúra megmaradjon
            preserved_paths.update(get_all_parent_dirs(dirpath, root_dir))
    return preserved_paths

def delete_everything_else(root_dir, preserved_paths):
    """
    Törli a fájlokat és mappákat, ami nincs a preserved_paths-ben
    """
    # 1️⃣ Fájlok törlése
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            fpath = os.path.join(dirpath, filename)
            if fpath not in preserved_paths:
                print("🗑️ Törlöm a fájlt:", fpath)
                try:
                    os.remove(fpath)
                except Exception as e:
                    print("HIBA:", e)

    # 2️⃣ Könyvtárak törlése (mélyről felfelé)
    for dirpath, dirnames, filenames in os.walk(root_dir, topdown=False):
        if dirpath not in preserved_paths:
            try:
                print("🗑️ Törlöm a mappát:", dirpath)
                shutil.rmtree(dirpath)
            except Exception as e:
                print("HIBA:", e)

if __name__ == "__main__":
    # A szkript saját útvonalának hozzáadása a védett listához
    script_path = os.path.realpath(__file__)
    preserved = scan_and_preserve_text_paths(ROOT_DIR)
    preserved.add(ROOT_DIR) # A gyökérmappát is védeni kell
    preserved.add(script_path)

    print(f"\n🛡️ Megtartandó elemek száma: {len(preserved)}")
    for p in preserved:
        print("🛡️", p)

    confirm = input("\nBiztosan törlöd az összes többi fájlt és mappát? (igen/nem): ")
    if confirm.lower() == "igen":
        delete_everything_else(ROOT_DIR, preserved)
        print("\n✅ KÉSZ: csak a TEXT mappák és azok tartalma maradt meg.")
    else:
        print("⛔ Megszakítva. Semmi nem lett törölve.")
