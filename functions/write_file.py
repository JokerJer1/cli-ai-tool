import os
from google.genai import types

def write_file(working_directory, file_path, content):
    work_dir_path = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(work_dir_path, file_path))
    valid_target_dir = os.path.commonpath([full_path, work_dir_path]) == work_dir_path
    if valid_target_dir == False:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    is_dir = os.path.isdir(full_path)
    if is_dir == True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(os.path.dirname(work_dir_path), exist_ok=True)
    with open(full_path, "w") as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory",
                ),
            "path": types.Schema(
                type=types.Type.STRING, description = "The path to the file that the contents are being written to.",
            ),
        },
    ),
)
