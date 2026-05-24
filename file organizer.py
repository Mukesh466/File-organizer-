import os
import shutil
source_folder = os.path.expanduser("~/Downloads")
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi"],
    "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css"],
}

for folder in file_types:
    folder_path = os.path.join(source_folder, folder)

    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

for file in os.listdir(source_folder):

    file_path = os.path.join(source_folder, file)

    if os.path.isdir(file_path):
        continue

    _, extension = os.path.splitext(file)

    moved = False

    for folder, extensions in file_types.items():

        if extension.lower() in extensions:

            destination = os.path.join(source_folder, folder, file)

            shutil.move(file_path, destination)

            print(f"Moved: {file} → {folder}")

            moved = True
            break

    if not moved:

        other_folder = os.path.join(source_folder, "Others")

        if not os.path.exists(other_folder):
            os.makedirs(other_folder)

        destination = os.path.join(other_folder, file)

        shutil.move(file_path, destination)

        print(f"Moved: {file} → Others")

print("\nFile organization completed!")