
import os
import shutil

# Function to organize files
def organize_files(source_folder):
    # Create subfolders if they don't exist
    subfolders = ['PDFs', 'Images', 'Text']
    for folder in subfolders:
        path = os.path.join(source_folder, folder)
        if not os.path.exists(path):
            os.makedirs(path)

    # Iterate through each file in the source folder
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)
        if os.path.isfile(file_path):
            extension = os.path.splitext(filename)[1]
            if extension in ['.pdf', '.jpg', '.txt']:
                # Move the file to the appropriate subfolder
                destination_folder = os.path.join(source_folder, 'PDFs', filename) if extension == '.pdf' else (
                    os.path.join(source_folder, 'Images', filename) if extension == '.jpg' else (
                    os.path.join(source_folder, 'Text', filename)
                ))
                shutil.move(file_path, destination_folder)

# Main function to prompt user and organize files
if __name__ == '__main__':
    # Ask user for folder path
    source_folder = input('Enter the folder path: ')
    organize_files(source_folder)

    