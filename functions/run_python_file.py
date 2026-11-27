import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        file_info = []
        # Will be True or False
        valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if valid_target_path == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args != None:
            command.extend(args)

        process = subprocess.run(cwd=working_directory ,args = command , capture_output=True, text=True, timeout=30)
        process_output = []
        if process.returncode != 0:
            process_output.append(f"Process exited with code {process.returncode}")
        if process.stdout == "" and process.stderr == "":
            process_output.append("No output produced")
        else:
            if process.stdout != "":
                process_output.append(f"STDOUT:{process.stdout}")
            if process.stderr != "":
                process_output.append(f"STDERR:{process.stderr}")
        return "\n".join(process_output)

    except Exception as e:
        return f"Error: executing Python file: {e}"