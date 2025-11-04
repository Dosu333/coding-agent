import os
from google.genai import types
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f"Error: '{file_path}' is not in working directory.`"

    if not os.path.isfile(abs_file_path):
        return f"Error: '{file_path}' is not a valid file."

    content = ""
    try:
        with open(abs_file_path, 'r') as file:
            content = file.read(MAX_CHARS)
            if len(content) >= MAX_CHARS:
                content += f"\n... (truncated at {MAX_CHARS} characters)"
        return content
    except Exception as e:
        return f"Error reading file '{file_path}': {e}"


# NB: The working directly should defined here too
# but we are doing that manually for security reasons
# so that the llm cannot override it and access every directory.
schema_get_file_content = types.FunctionDeclaration(
    name='get_file_content',
    description="""Get the content of a specified file.""",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'file_path': types.Schema(
                type=types.Type.STRING,
                description="""The path to the file to read,
                             relative to the working directory.""",
            )
        }
    )
)
