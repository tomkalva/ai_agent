import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        absolute_working_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_working_path, directory))

        if os.path.isdir(target_dir) is False:
            return f'Error: "{target_dir}" is not a directory'

        # Will be True or False
        valid_target_dir = os.path.commonpath([absolute_working_path, target_dir]) == absolute_working_path
        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        final_string = ""
        for item in os.listdir(target_dir):
            full_item_path = os.path.join(target_dir, item)
            final_string += f"- {item}: file_size={os.path.getsize(full_item_path)} bytes, is_dir={os.path.isdir(full_item_path)}\n"
        
        return final_string
    
    except Exception as e:
        return f"Error: {e}"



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