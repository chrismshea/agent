from functions.get_file_content import get_file_content

file_contents = get_file_content("calculator", "lorem.txt")

print("Here are the details of the file:")
print(f"Length: {len(file_contents)}")
print(file_contents[-100:])

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))
