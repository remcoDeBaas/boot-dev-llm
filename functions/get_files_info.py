import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_directory, directory))
        if not os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        else:
            if directory == ".":
                path_list = "Result for current directory:\n"
            else:
                path_list = f"Result for '{directory}' directory:\n"
                
            for item in os.listdir(target_dir):
                path_list += f"- {item}: file_size={os.path.getsize(os.path.join(target_dir, item))} bytes, "
                if os.path.isdir(os.path.join(target_dir, item)):
                    path_list += "is_dir=True\n"
                else:
                    path_list += "is_dir=False\n"
            return path_list
            
    except Exception as e:
        return f"Error: {str(e)}"