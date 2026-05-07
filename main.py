import os
import hashlib

class DuplicateMediaFinder:
    def __init__(self, directory):
        self.directory = directory
        self.media_files = []
        self.duplicate_media = {}

    def find_media_files(self):
        for root, dirs, files in os.walk(self.directory):
            for file in files:
                if file.endswith(('.mp3', '.mp4', '.jpg', '.png', '.gif', '.bmp', '.wav', '.avi', '.mov', '.mkv')):
                    self.media_files.append(os.path.join(root, file))

    def calculate_hash(self, file):
        with open(file, 'rb') as f:
            hash = hashlib.md5(f.read()).hexdigest()
        return hash

    def find_duplicates(self):
        for file in self.media_files:
            hash = self.calculate_hash(file)
            if hash not in self.duplicate_media:
                self.duplicate_media[hash] = [file]
            else:
                self.duplicate_media[hash].append(file)

    def print_duplicates(self):
        for hash, files in self.duplicate_media.items():
            if len(files) > 1:
                print(f"Duplicate files found: {files}")

def main():
    directory = input("Enter the directory path: ")
    finder = DuplicateMediaFinder(directory)
    finder.find_media_files()
    finder.find_duplicates()
    finder.print_duplicates()

if __name__ == "__main__":
    main()

def get_file_size(file):
    return os.path.getsize(file)

def get_file_name(file):
    return os.path.basename(file)

def get_file_extension(file):
    return os.path.splitext(file)[1]

def get_file_type(file):
    if file.endswith(('.mp3', '.wav', '.ogg')):
        return "Audio"
    elif file.endswith(('.mp4', '.avi', '.mov', '.mkv')):
        return "Video"
    elif file.endswith(('.jpg', '.png', '.gif', '.bmp')):
        return "Image"
    else:
        return "Unknown"

def print_file_info(file):
    print(f"File Name: {get_file_name(file)}")
    print(f"File Size: {get_file_size(file)} bytes")
    print(f"File Extension: {get_file_extension(file)}")
    print(f"File Type: {get_file_type(file)}")

def main_info():
    directory = input("Enter the directory path: ")
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(('.mp3', '.mp4', '.jpg', '.png', '.gif', '.bmp', '.wav', '.avi', '.mov', '.mkv')):
                print_file_info(os.path.join(root, file))