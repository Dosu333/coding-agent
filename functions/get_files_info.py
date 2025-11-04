import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(
            os.path.join(working_directory, directory))

    if not abs_directory.startswith(abs_working_dir):
        return f"Error: '{directory}' is not in working directory.`"

    final_response = ""
    contents = os.listdir(abs_directory)
    for content in contents:
        content_path = os.path.join(abs_directory, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        final_response += f"""{'Directory' if is_dir else 'File'}:
                            {content} | Size: {size} bytes\n"""
    return final_response


# NB: The working directly should defined here too
# but we are doing that manually for security reasons
# so that the llm cannot override it and access every directory.
schema_get_files_info = types.FunctionDeclaration(
    name='get_files_info',
    description="""Get information about files and
                directories in a specified directory.""",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'directory': types.Schema(
                type=types.Type.STRING,
                description="""The directory to list files from, relative to
                            the working directory. Defaults to the
                            working directory if not specified.""",
            )
        }
    )
)
