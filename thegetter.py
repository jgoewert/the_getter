import os
import sys
import shutil
import msvcrt

def search_files(directory, substring):
    matches = []
    substring_lower = substring.lower()
    for root, _, files in os.walk(directory):
        for file in files:
            if substring_lower in file.lower():
                matches.append(os.path.join(root, file))
    return matches

def download_files(file_paths, destination):
    if not os.path.exists(destination):
        os.makedirs(destination)
    total = len(file_paths)
    for idx, file_path in enumerate(file_paths, 1):
        dest_path = os.path.join(destination, os.path.basename(file_path))
        print(f"Downloading {idx}/{total}: {os.path.basename(file_path)}")
        shutil.copy2(file_path, dest_path)

def select_files_with_checkboxes(file_paths):
    selected = [False] * len(file_paths)
    current_selection = 0
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Select files to download. Use arrow keys to navigate, space to select, and Enter to confirm.")
        for i, path in enumerate(file_paths):
            checkbox = "[x]" if selected[i] else "[ ]"
            if i == current_selection:
                print(f"> {checkbox} {os.path.basename(path)}")
            else:
                print(f"  {checkbox} {os.path.basename(path)}")

        key = msvcrt.getch()
        if key == b'\xe0':  # Arrow key
            key = msvcrt.getch()
            if key == b'H':  # Up arrow
                current_selection = (current_selection - 1) % len(file_paths)
            elif key == b'P':  # Down arrow
                current_selection = (current_selection + 1) % len(file_paths)
        elif key == b' ':  # Space key
            selected[current_selection] = not selected[current_selection]
        elif key == b'\r':  # Enter key
            break

    return [file_paths[i] for i, s in enumerate(selected) if s]

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python thegetter.py <search_directory> <substring> [--download]")
        sys.exit(1)
    search_directory = sys.argv[1]
    substring = sys.argv[2]
    download_flag = "--download" in sys.argv

    results = search_files(search_directory, substring)
    if not results:
        print("No files found matching the substring.")
    else:
        print("Found files:")
        if download_flag:
            selected_files = select_files_with_checkboxes(results)
            if selected_files:
                download_files(selected_files, os.getcwd())
                print(f"Downloaded {len(selected_files)} files to {os.getcwd()}")
            else:
                print("No files selected for download.")
        else:
            for path in results:
                print(path)