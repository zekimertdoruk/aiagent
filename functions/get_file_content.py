import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": f"Get the contents of a specific file at a path relative to the working directory, providing file's text up to a character limit of {MAX_CHARS}",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File to get content from,path relative to the working directory",
                },
            },
        },
        "required": ["file_path"],
    },
}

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
        except Exception as e:
            return f'Error: {e}'
    except Exception as e:
        return f'Error: {e}'