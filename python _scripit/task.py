import os
import shutil

source_folder= "source_images"
destination_folder = "jpj_images"

# Check if source folder exists
if not os.path.exists(source_folder):
    print(f"Source folder '{source_folder}' does not exist.")
else:
    # Create destination folder if it doesn't exist
    os.makedirs(destination_folder, exist_ok=True)

    # Loop through files in source folder
    for filename in os.listdir(source_folder):
        if filename.lower().endswith(".jpg"):
            source_path = os.path.join(source_folder, filename)
            dest_path = os.path.join(destination_folder, filename)
            shutil.move(source_path, dest_path)
            print(f"Moved: {filename}")