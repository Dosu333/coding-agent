# from functions.get_files_info import get_files_info
# from functions.get_file_content import get_file_content
# from functions.write_file import write_file
from functions.run_file import run_python_file


def main():
    working_dir = "calculator"
    print(run_python_file(working_dir, "main.py", ["5 + 10"]))
    # print(run_python_file(working_dir, "tests.py"))
    # print(run_python_file(working_dir, "../main.py"))
    # print(run_python_file(working_dir, "non_existent.py"))


if __name__ == "__main__":
    main()
