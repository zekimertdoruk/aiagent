import os
import subprocess
#The Fire Rises...

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute a python script at a path relative to the working directory, returning stdout and stderr",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Python file to run,path relative to the working directory",
                },
                "args": {
                    "type": {
                        "type": "array",
                        "items": {
                            "type": "string"
                        }
                    },
                    "description": "Arguments to run the file with, defaults to no arguments",
                },
            },
        },
        "required": ["file_path"],
    },
}
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        valid2_target_file = os.path.isfile(target_file)
        if not valid2_target_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args is not None:
            command.extend(args)
        try:
            completedprocess = subprocess.run(command,capture_output=True,text=True,timeout=30.0)
            outputstring = []
            if completedprocess.returncode != 0:
                outputstring.append(f"Process exited with return code {completedprocess.returncode}")
            if completedprocess.stderr == "" and completedprocess.stdout == "":
                outputstring.append("No output produced")
            else:
                outputstring.append(f"STDOUT: {completedprocess.stdout}")
                outputstring.append(f"STDERR: {completedprocess.stderr}")
            return "\n".join(outputstring)
        except Exception as e:
            return f'Error: {e}'
    except Exception as e:
        return f'Error: {e}'