import difflib
import sys

def compare_files(file1_path, file2_path):
    # ANSI escape codes for coloring terminal text
    GREEN = "\033[92m"
    RED = "\033[91m"
    RESET = "\033[0m"

    try:
        with open(file1_path, 'r', encoding='utf-8') as f1, open(file2_path, 'r', encoding='utf-8') as f2:
            f1_lines = f1.readlines()
            f2_lines = f2.readlines()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return

    # Generate a unified diff
    diff = difflib.unified_diff(
        f1_lines, 
        f2_lines, 
        fromfile=file1_path, 
        tofile=file2_path, 
        lineterm=''
    )

    # Process and highlight the output
    has_changes = False
    for line in diff:
        has_changes = True
        if line.startswith('+') and not line.startswith('+++'):
            print(f"{GREEN}{line}{RESET}")
        elif line.startswith('-') and not line.startswith('---'):
            print(f"{RED}{line}{RESET}")
        else:
            print(line)
            
    if not has_changes:
        print("The files are identical!")

# Example usage:
compare_files("E:\\train.py", "E:\\pansharpening_dwt_project\\src\\train.py")