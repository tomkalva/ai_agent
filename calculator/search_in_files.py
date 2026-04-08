import os
from google.genai import types

def _list_all_files(directory: str) -> list[str]:
    """Recursively lists all files in a directory and its subdirectories using os.walk."""
    all_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            all_files.append(os.path.join(root, file))
    return all_files

def search_in_files(query: str, directory: str = '.') -> list[dict]:
    """
    Searches for a query string within files in a specified directory and its subdirectories.

    Args:
        query: The string to search for.
        directory: The directory to start the search from (defaults to current directory).

    Returns:
        A list of dictionaries, where each dictionary contains:
        - 'file_path': The path to the file.
        - 'matching_lines': A list of lines (including line numbers) where the query was found.
    """
    matches = []
    files_to_search = _list_all_files(directory)

    for file_path in files_to_search:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            file_matches = []
            for i, line in enumerate(content.splitlines()):
                if query in line:
                    file_matches.append(f"Line {i + 1}: {line}")
            if file_matches:
                matches.append({
                    'file_path': file_path,
                    'matching_lines': file_matches
                })
        except Exception as e:
            # Skip files that cannot be read or cause errors (e.g., permission issues, binary files)
            pass
    return matches

schema_search_in_files = types.FunctionDeclaration(
    name="search_in_files",
    description="Searches for a query string within files in a specified directory and its subdirectories.",
    parameters=types.Schema(
        required=["query"],
        type=types.Type.OBJECT,
        properties={
            "query": types.Schema(
                type=types.Type.STRING,
                description="The string to search for.",
            ),
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to start the search from (defaults to current directory).",
            ),
        },
    ),
)
