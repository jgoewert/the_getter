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
        selected_files = []
        for path in results:
            print(path)
            if download_flag:
                print(f"Download '{os.path.basename(path)}'? (y/n): ", end='', flush=True)
                while True:
                    key = msvcrt.getch().decode('utf-8').lower()
                    if key in ['y', 'n']:
                        print(key)
                        if key == 'y':
                            selected_files.append(path)
                        break
        if download_flag:
            if selected_files:
                download_files(selected_files, os.getcwd())
                print(f"Downloaded {len(selected_files)} files to {os.getcwd()}")
            else:
                print("No files selected for download.")