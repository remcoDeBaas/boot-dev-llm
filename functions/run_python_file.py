import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the selected python file returning a result based on what condition is met",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Points to the filepath which is used to run the specific python file.",
                },
                "args":{
                    "type": "list of strings or None",
                    "description": "Contains the arguments which can be run on the selected python file."
                }
            },
        },
    },
}
def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_working_directory, file_path))
        if not os.path.commonpath([abs_working_directory, target_path]) == abs_working_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args:
            command.extend(args)
        completed = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
        
        if completed.returncode != 0:
            return f"Process exited with code {completed.returncode}"
        elif not completed.stdout and not completed.stderr:
            return "No output produced"
        else:
            stdout = f"STDOUT: {completed.stdout}"
            stderr = f"STDERR: {completed.stderr}"
            
        return stdout + stderr
    
    except Exception as e:
        return f"Error: {str(e)}"