from functions.get_files_info import get_files_info

def test_function(working_directory,directory):
    if directory == ".":
        print("Result for current directory:")
    else:
        print(f"Result for '{directory}' directory:")
    print(get_files_info(working_directory,directory))

test_function("calculator",".")
test_function("calculator","pkg")
test_function("calculator","/bin")
test_function("calculator","../")