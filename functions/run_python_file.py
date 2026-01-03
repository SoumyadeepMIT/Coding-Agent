import os
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not str(abs_file_path).endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", abs_file_path]
        if args:
            command.extend(args)
        result = subprocess.run(command, text=True, capture_output=True, timeout=30)
        if result.returncode != 0:
            return f"Process exited with code {result.returncode}"
        if result.stdout is None or result.stderr is None:
            return f"No Output produced"
        else:
            res = ""
            if result.stdout:
                res += f"STDOUT:- {result.stdout}"
            if result.stderr:
                res += f"STDERR:- {result.stderr}"
        return res
    except Exception as e:
        return f'Error executing {e}'
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with the python3 interpreter. Accepts additional CLI args as an optional array.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the working directory.",
            ),
            "args" : types.Schema(
                type=types.Type.ARRAY,
                description="An optional array of strings to be used as the CLI args for the python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
    ),
)