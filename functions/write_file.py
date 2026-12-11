import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": f"Write content in a specific file at a path relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File to write to,path relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write in file",
                },
            },
        },
        "required": ["file_path","content"],
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        valid2_target_file = os.path.isdir(target_file)
        if valid2_target_file:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        try:
            os.makedirs(os.path.dirname(target_file),exist_ok=True)
        except Exception as e:
            return f'Error: {e}'
        try:
            with open(target_file, "w") as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except Exception as e:
            return f'Error: {e}'
    except Exception as e:
        return f'Error: {e}'