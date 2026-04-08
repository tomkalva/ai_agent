import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_working_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_working_path, file_path))

        valid_target_file = os.path.commonpath([absolute_working_path, target_file]) == absolute_working_path
        if valid_target_file is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_file) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if file_path.endswith('.py') is False:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command, stdout=True, stderr=True, timeout=30, text=True)
        output_string = ""
        if completed_process.returncode != 0:
             output_string += f"Process exited with code {completed_process.returncode}"
        if completed_process.stdout == "" and completed_process.stderr == "":
             output_string += "No output produced"

        output_string += f"STDOUT: {completed_process.stdout} STDERR: {completed_process.stderr}" 
        return output_string   


    except Exception as e:
            return f"Error: executing Python file: {e}"
    



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file in a given directory with optional arguments, returning its output",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional additional argument",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
    ),
)