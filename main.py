"""
This program can log and compare file hashes against the previously defined baseline
"""

# TODO: Implement cryptography in entries.json

import hashlib
import pathlib


from json import dump, load


def write_data(data, file_path: str):
    """
    Writes data as JSON to the specificed file path
    """
    with open(file_path, "w", encoding="utf-8") as f:
        dump(data, f, indent=2)


def read_data(file_path: str):
    """
    Reads the filepath and returns a dictionary
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return load(f)
    except FileNotFoundError:
        return {}


def store_hash(hash_dict: dict, hash_txt: str, path: str):
    """
    Saves the new hash into the dictionary stored
    """
    hash_dict[path] = hash_txt
    write_data(hash_dict, "entries.json")


def calculate_hash(file: pathlib.Path) -> str:
    """
    Calculates the hash for a specificed path. Returns it as a string.
    file: pathlib.Path() type
    """
    file_content = file.read_bytes()
    sha256 = hashlib.sha256()
    sha256.update(file_content)
    s_hash = sha256.hexdigest()
    return s_hash


def main():
    """
    Main control flow.
    """
    current_hashes = read_data("entries.json")
    print("-- File Integrity Monitor --")
    print(f"Tracked files: {len(current_hashes)}")
    opt = input("""Options: l-log cwd
            / rl-recursive-log / c-compare hashes with current 
            / q-quit\nEnter option: """)
    match opt:
        case "l":
            cwd = pathlib.Path.cwd()
            for file in cwd.iterdir():
                if file.is_file():
                    file_hash = calculate_hash(file)
                    store_hash(current_hashes, file_hash, str(file))
                    print(f"Logged: {file} with hash: {file_hash}")
        case "rl":
            cwd = pathlib.Path.cwd()
            for file in cwd.rglob("*"):
                if file.is_file():
                    file_hash = calculate_hash(file)
                    store_hash(current_hashes, file_hash, str(file))
                    print(f"Logged: {file} with hash: {file_hash}")
        case "c":
            for path, stored_hash in current_hashes.items():
                file_path = pathlib.Path(path)
                if file_path.exists():
                    current_hash = calculate_hash(file_path)
                    if current_hash != stored_hash:
                        print(f"File modified: {path}")
                    else:
                        print(f"File unchanged: {path}")
                else:
                    print(f"File deleted: {path}")
        case "q":
            print("Exiting...")


if __name__ == "__main__":
    main()
