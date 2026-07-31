import os 
import shutil

folder_path = input("Enter the folder path you want to organize: ").strip()
if not os.path.exists(folder_path):
    print("Folder does not exist")
    exit()

file_types = {
    "pdf": "PDFs",
    "jpg": "Images",
    "png": "Images",
    "txt": "Documents"
}

for folder in set(file_types.values()):
    destination_path = os.path.join(folder_path, folder)
    if not os.path.exists(destination_path):
        os.makedirs(destination_path)

print("Folders Created!")

files = os.listdir(folder_path)

for file in files:
    if os.path.isdir(file):
        continue
    file_extension = file.split(".")[-1].lower()

    if file_extension in file_types:
        destination_folder = file_types[file_extension]
        destination_path = os.path.join(folder_path, destination_folder)

        shutil.move(os.path.join(folder_path, file), destination_path)

        print(f"Moved {file} to {destination_folder}")
