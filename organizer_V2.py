import os 
import shutil

FILE_TYPES = {
    "pdf": "PDFs",
    "jpg": "Images",
    "png": "Images",
    "txt": "Documents"
}

def create_folders(folder_path, FILE_TYPES):
    """Create destinatioin folders based on the file type mapping"""
    for folder in set(FILE_TYPES.values()):
        destination = os.path.join(folder_path, folder)

        if not os.path.exists(destination):
            os.makedirs(destination)

def organize_files(folder_path, FILE_TYPES):
    """Move files into their destination folders and generate a summary"""
   
    log = []
    moved_files = {folder: 0 for folder in set(FILE_TYPES.values())}
    
    files = os.listdir(folder_path)

    for file in files:
        file_path = os.path.join(folder_path, file)

        if os.path.isdir(file_path):
            continue

        file_extension = file.split(".")[-1].lower()

        if file_extension in FILE_TYPES:
            destination_folder = FILE_TYPES[file_extension]
            destination_path = os.path.join(folder_path, destination_folder)

            shutil.move(os.path.join(folder_path, file), destination_path)
            moved_files[destination_folder] += 1
            log.append(f"Moved {file} to {destination_folder}")

    print("\nOrganization Complete!")

    for folder, count in moved_files.items():
        print(folder, "moved:", count)

    with open("organization_log.txt", "w") as log_file:
        for item in log:
            log_file.write(item + "\n")

def main():
    """Run the file organizer application"""
    folder_path = input("Folder to Organize: ")

    if not os.path.exists(folder_path):
        print("Folder does not exist")
        return

    create_folders(folder_path, FILE_TYPES)
    organize_files(folder_path, FILE_TYPES)

main()

