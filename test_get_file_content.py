from functions.get_file_content import get_file_content

print("Length:", len(get_file_content("calculator", "lorem.txt")), get_file_content("calculator", "lorem.txt").splitlines()[-1])

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat")) 
print(get_file_content("calculator", "pkg/does_not_exist.py"))