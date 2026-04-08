import os
from config import file_read_char_limit

def get_file_content(working_directory, file_path):
        try:
            absolute_working_path = os.path.abspath(working_directory)
            target_file = os.path.normpath(os.path.join(absolute_working_path, file_path))

            valid_target_file = os.path.commonpath([absolute_working_path, target_file]) == absolute_working_path
            if valid_target_file is False:
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            
            if os.path.isfile(target_file) is False:
                return f'Error: File not found or is not a regular file: "{file_path}"'
            
            with open(target_file, "r") as f:
                file_content_string = f.read(file_read_char_limit)
                
                if f.read(1):
                    file_content_string += f'[...File "{file_path}" truncated at {file_read_char_limit} characters]'
            
            return file_content_string
        
        except Exception as e:
            return f"Error: {e}"