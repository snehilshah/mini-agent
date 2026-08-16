import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        pwd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(pwd, directory))
        try:
            valid_target_dir = os.path.commonpath([pwd, target_dir]) == pwd
        except ValueError:
            valid_target_dir = False

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        lines = []
        with os.scandir(target_dir) as entries:
            for entry in entries:
                lines.append(
                    f"- {entry.name}: file_size={entry.stat().st_size} bytes, is_dir={entry.is_dir()}"
                )
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"
