import os
import shutil

#User credentials
users = {
    "Uzair": "Uzair123",
    "Ali": "Ali123",
    "Talal": "Talal123"
}

def login():
    print("Login System")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("Login successful!\n")
        return True
    else:
        print("Invalid username or password. Try again.\n")
        return False

def display_menu():
    print("\nFile Management System")
    print("1. List directory contents")
    print("2. Move file")
    print("3. Copy file")
    print("4. Delete file")
    print("5. Create directory")
    print("6. Delete directory")
    print("7. Rename file or directory")
    print("8. Read file")
    print("9. Write to file")
    print("10. Append to file")
    print("11. Search files by name")
    print("12. Search within file contents")
    print("13. Exit")

def pause():
    input("\nPress any key to continue...")

def list_directory_contents():
    path = input("Enter the directory path: ")
    try:
        with os.scandir(path) as entries:
            for entry in entries:
                print(entry.name)
    except FileNotFoundError:
        print(f"The directory {path} does not exist.")
    pause()

def move_file():
    src = input("Enter the source file path: ")
    dest = input("Enter the destination path: ")
    try:
        shutil.move(src, dest)
        print(f"Moved {src} to {dest}")
    except FileNotFoundError:
        print(f"The file {src} does not exist.")
    pause()

def copy_file():
    src = input("Enter the source file path: ")
    dest = input("Enter the destination path: ")
    try:
        shutil.copy(src, dest)
        print(f"Copied {src} to {dest}")
    except FileNotFoundError:
        print(f"The file {src} does not exist.")
    pause()

def delete_file():
    path = input("Enter the file path to delete: ")
    try:
        os.remove(path)
        print(f"Deleted file {path}")
    except FileNotFoundError:
        print(f"The file {path} does not exist.")
    pause()

def create_directory():
    path = input("Enter the directory path to create: ")
    try:
        os.makedirs(path)
        print(f"Created directory {path}")
    except FileExistsError:
        print(f"The directory {path} already exists.")
    pause()

def delete_directory():
    path = input("Enter the directory path to delete: ")
    try:
        os.rmdir(path)
        print(f"Deleted directory {path}")
    except FileNotFoundError:
        print(f"The directory {path} does not exist.")
    except OSError:
        print(f"The directory {path} is not empty.")
    pause()

def rename_file_or_directory():
    src = input("Enter the current file or directory path: ")
    dest = input("Enter the new file or directory path: ")
    try:
        os.rename(src, dest)
        print(f"Renamed {src} to {dest}")
    except FileNotFoundError:
        print(f"The file or directory {src} does not exist.")
    pause()

def read_file():
    path = input("Enter the file path to read: ")
    try:
        with open(path, 'r') as file:
            print(file.read())
    except FileNotFoundError:
        print(f"The file {path} does not exist.")
    pause()

def write_to_file():
    path = input("Enter the file path to write to: ")
    content = input("Enter content to write to the file: ")
    
    if os.path.isdir(path):
        print(f"{path} is a directory. Please provide a valid file path.")
        pause()
        return
    
    try:
        with open(path, 'w') as file:
            file.write(content)
        print(f"Content written to {path}")
    except Exception as e:
        print(f"An error occurred: {e}")
    pause()

def append_to_file():
    path = input("Enter the file path to append to: ")
    content = input("Enter content to append to the file: ")
    
    if os.path.isdir(path):
        print(f"{path} is a directory. Please provide a valid file path.")
        pause()
        return
    
    try:
        with open(path, 'a') as file:
            file.write(content)
        print(f"Content appended to {path}")
    except Exception as e:
        print(f"An error occurred: {e}")
    pause()

def search_files():
    query = input("Enter the search query (file name): ")
    path = input("Enter the directory path to search within: ")
    for root, dirs, files in os.walk(path):
        for file in files:
            if query in file:
                print(os.path.join(root, file))
    pause()

def search_within_file_contents():
    query = input("Enter the search query (file content): ")
    path = input("Enter the directory path to search within: ")
    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                with open(file_path, 'r') as f:
                    if query in f.read():
                        print(file_path)
            except:
                continue
    pause()

def exit_program():
    print("Exiting the program.")
    exit()

def main():
    logged_in = False
    while not logged_in:
        logged_in = login()

    operations = {
        '1': list_directory_contents,
        '2': move_file,
        '3': copy_file,
        '4': delete_file,
        '5': create_directory,
        '6': delete_directory,
        '7': rename_file_or_directory,
        '8': read_file,
        '9': write_to_file,
        '10': append_to_file,
        '11': search_files,
        '12': search_within_file_contents,
        '13': exit_program
    }

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        operation = operations.get(choice)
        if operation:
            operation()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
