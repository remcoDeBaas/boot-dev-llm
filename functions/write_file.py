import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Receives the content which it will write in the selected file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file which will receive the new content",
                },
                "content": {
                    "type": "string",
                    "description": "The content which will be written to the file mentioned in the filepath"
                }
            },
        },
    },
}
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_working_directory, file_path))
        if not os.path.commonpath([abs_working_directory, target_path]) == abs_working_directory:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            os.makedirs(file_path ,exist_ok=True)
            with open(target_path, "w") as f:
                f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    
    except Exception as e:
        return f"Error: {str(e)}"