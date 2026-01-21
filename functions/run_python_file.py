import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    work_dir_path = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(work_dir_path, file_path))
    valid_target_dir = os.path.commonpath([full_path, work_dir_path]) == work_dir_path
    if valid_target_dir == False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    is_file = os.path.isfile(full_path)
    if is_file == False:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if full_path[-3:] != '.py':
        return f'Error: "{file_path}" is not a Python file'
    command = ["python", full_path]
    if args != None:
        command.extend(args)
    complete_process = subprocess.run(command, cwd=working_directory, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
    parts = []
    if complete_process.stdout == "" and complete_process.stderr == "":
        parts.append("No output produced")
    else:
        if complete_process.stdout != "":
            parts.append(f"STDOUT:{complete_process.stdout}")
        if complete_process.stderr != "":
            parts.append(f"STDERR:{complete_process.stderr}")
    return "\n".join(parts)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the python file with the subprocess",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory",
                ),
            "path": types.Schema(
                type=types.Type.STRING, description = "The path to the file that is being run.",
            ),
        },
    ),
)



