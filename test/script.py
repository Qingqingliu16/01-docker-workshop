from pathlib import Path

current_dir = Path.cwd()  # Get the current working directory
current_file = Path(__file__).name # Get the name of the current script file

print(f"Files in {current_dir}:")

for filepath in current_dir.iterdir(): # Iterate over each item in the directory
    if filepath.name == current_file: # Skip the current script file (eg, skip the script.py itself) This prevents it from printing / reading its own file.
        continue

    print(f"  - {filepath.name}") # Print the name of the file or directory other than the current script file,eg file1.txt

    if filepath.is_file():  # If it's a file, read and print its content: filepath.is_file() returns True only for files (not directories).
        content = filepath.read_text(encoding='utf-8')
        print(f"    Content: {content}")


# This script does the following:
# Looks at the folder you’re currently in (Path.cwd()).
# Lists all files and folders there.
# Skips itself.
# For every item:
# prints the name
# if it’s a file, prints its full text content