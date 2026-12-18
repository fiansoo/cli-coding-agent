from functions.get_files_info import get_files_info

for directory in [".", "/bin", "../", "main.py"]:
    print(f"=== {directory!r} ===")
    print(get_files_info("calculator", directory))
