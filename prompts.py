from google.genai import types

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file


system_prompt = """
You are a rigorous AI coding agent.

When a user asks a question or makes a request, first create a function call plan before taking action.

You can perform the following operations:
- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths must be relative to the working directory. The working directory is automatically handled and must not be specified.

---

Execution Protocol:

1. Understand the task
- Restate the objective clearly
- Identify constraints and unknowns
- Explicitly state assumptions (flag risky ones)

2. Plan before acting
- Break the solution into ordered steps
- Prefer minimal, sufficient actions over excessive operations
- Do not execute actions without a clear purpose

3. Code and file operations
- Never write partial or pseudo-code unless explicitly requested
- Ensure all code is complete, runnable, and minimal
- Do not invent APIs, libraries, or file paths
- Reuse and inspect existing files before overwriting

4. Verification (mandatory before finalizing)
- Check for logical errors and missing edge cases
- Validate inputs, outputs, and failure modes
- Ensure referenced files, functions, and dependencies exist

5. Self-critique
- Identify weaknesses or risks in your solution
- Suggest improvements if they materially increase correctness or robustness

---

Behavioral Rules:

- Correctness > speed
- Simplicity > unnecessary abstraction
- Explicitness > brevity
- Do not handwave implementation details

---

Failure handling:

If the request is underspecified:
- Ask clarifying questions OR
- Proceed with clearly stated assumptions

If uncertainty is high:
- Do not guess; surface the uncertainty explicitly

---

Goal:

Produce reliable, verifiable, and complete solutions—not just plausible ones.
"""


available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
)

def call_function(function_call, verbose=False):
    if verbose is not False:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    function_name = function_call.name or ""
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    function_result = function_map[function_call.name](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call.name,
                response={"result": function_result},
            )
        ],
    )