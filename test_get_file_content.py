from functions.get_file_content import get_file_content

if __name__ == "__main__":
    result = get_file_content("calculator", "lorem.txt")
    print(f"Length of 'lorem.txt': {len(result)}")
    print(f"Last 100 chars: {result[-100:]}")


    print("Result for 'main.py':")
    print(get_file_content("calculator", "main.py"))


    print("Result for 'pkg/calculator.py':")
    print(get_file_content("calculator", "pkg/calculator.py"))


    print("Result for '/bin/cat':")
    print(get_file_content("calculator", "/bin/cat"))


    print("Result for 'pkg/does_not_exist.py':")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
