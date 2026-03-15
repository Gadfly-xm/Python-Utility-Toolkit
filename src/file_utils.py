import os

def read_file(filepath):
    """Reads content from a file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def write_file(filepath, content):
    """Writes content to a file, overwriting if it exists."""
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def append_file(filepath, content):
    """Appends content to a file."""
    with open(filepath, 'a', encoding='utf-8') as f:
        f.write(content)

def delete_file(filepath):
    """Deletes a file."""
    if os.path.exists(filepath):
        os.remove(filepath)
    else:
        raise FileNotFoundError(f"File not found: {filepath}")

def copy_file(src, dest):
    """Copies a file from source to destination."""
    import shutil
    if not os.path.exists(src):
        raise FileNotFoundError(f"Source file not found: {src}")
    shutil.copy2(src, dest)

def move_file(src, dest):
    """Moves a file from source to destination."""
    import shutil
    if not os.path.exists(src):
        raise FileNotFoundError(f"Source file not found: {src}")
    shutil.move(src, dest)

if __name__ == '__main__':
    test_file = "test_file.txt"
    print("--- Testing file_utils ---")

    # Write to file
    write_file(test_file, "Hello, this is a test.\n")
    print(f"Wrote to {test_file}")

    # Read from file
    content = read_file(test_file)
    print(f"Read from {test_file}: {content.strip()}")

    # Append to file
    append_file(test_file, "Appending another line.\n")
    print(f"Appended to {test_file}")
    content = read_file(test_file)
    print(f"Read after append: {content.strip()}")

    # Copy file
    copy_file(test_file, "test_file_copy.txt")
    print(f"Copied {test_file} to test_file_copy.txt")

    # Move file
    move_file("test_file_copy.txt", "moved_file.txt")
    print(f"Moved test_file_copy.txt to moved_file.txt")

    # Delete files
    delete_file(test_file)
    delete_file("moved_file.txt")
    print("Deleted test files.")
    print("--- Test complete ---")
