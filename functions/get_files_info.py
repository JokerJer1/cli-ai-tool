import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    work_dir_path = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(work_dir_path, directory))
    valid_target_dir = os.path.commonpath([work_dir_path, full_path]) == work_dir_path
    if valid_target_dir == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    within_dir = os.path.isdir(working_directory)
    if within_dir == False:
        return f'Error: "{directory}" is not a directory'
    items_in_path = os.listdir(full_path)
    total_string = ''
    for i in items_in_path:
        item_name = i
        full_item_path = os.path.join(full_path, item_name)
        size = os.path.getsize(full_item_path)
        dir_flag = os.path.isdir(full_item_path)
        total_string = total_string + f'- {item_name}: file_size={size} bytes, is_dir={dir_flag}\n'
    return total_string

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
