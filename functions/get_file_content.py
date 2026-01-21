import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        work_dir_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(work_dir_path, file_path))
        valid_target_dir = os.path.commonpath([full_path, work_dir_path]) == work_dir_path
        if valid_target_dir == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        is_file = os.path.isfile(full_path)
        if is_file == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        MAX_CHARS = 10000
        with open(full_path, "r") as f:
            file_content = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
            overflow_txt = ""
            if f.read(1):
                overflow_txt += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content
    except Exception as e:
        print(f"Error: please fix")

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="List the contents of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself",
                ),
            "path": types.Schema(
                type=types.Type.STRING, description = "The path to the file that the contents are being read from.",
                ),
        },
    ),
)
