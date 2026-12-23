from pathlib import Path

current_dir = Path.cwd()
current_file = Path(__file__).name

print(f"Files in {current_dir}:")

# .iterdir() iterates over all files and directories
for filepath in current_dir.iterdir():
    if filepath.name == current_file:  # skip the script file
        continue

    print(f"  - {filepath.name}")

    # if the path is a file, read and print its content
    if filepath.is_file():
        content = filepath.read_text(encoding='utf-8')
        print(f"    Content: {content}")