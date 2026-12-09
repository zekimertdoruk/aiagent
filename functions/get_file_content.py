import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        valid2_target_file = os.path.isfile(target_file)
        if not valid2_target_file:
            return f'Error: "{file_path}" is not a file'
        try:
            with open(target_file, "r") as f:
                content = f.read(MAX_CHARS)# After reading the first MAX_CHARS...
                if f.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return content
        except Exception:
            return f'Error: Failed to read {file_path}'
    except Exception:
        return f'Error: Failed to parse {file_path}'