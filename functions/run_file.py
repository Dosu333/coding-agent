import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f"Error: '{file_path}' is not in working directory.`"

    if not os.path.isfile(abs_file_path):
        return f"Error: '{file_path}' is not a valid file."

    if not file_path.endswith('.py'):
        return f"Error: '{file_path}' is not a Python (.py) file."

    try:
        final_args = ['python3', file_path]
        final_args.extend(args)
        output = subprocess.run(
            final_args,
            cwd=abs_working_dir,
            timeout=30,
            capture_output=True,
            text=True
        )
        final_string = f"""
                STDOUT: {output.stdout}
                STDERR: {output.stderr}
                """
        if not output.stdout and not output.stderr:
            final_string += "\nNo output was produced."
        if output.returncode != 0:
            final_string += f"""\nProcess exited with
                                    return code {output.returncode}."""
        return final_string
    except Exception as e:
        return f"Error executing file '{file_path}': {e}"


# NB: The working directly should defined here too
# but we are doing that manually for security reasons
# so that the llm cannot override it and access every directory.
schema_run_python_file = types.FunctionDeclaration(
    name='run_python_file',
    description="""Run a specified Python (.py) file and return its output.""",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'file_path': types.Schema(
                type=types.Type.STRING,
                description="""The path to the Python file to run,
                             relative to the working directory.""",
            ),
            'args': types.Schema(
                type=types.Type.ARRAY,
                description="A list of arguments to pass to the Python file.",
                items=types.Schema(
                    type=types.Type.STRING
                )
            )
        }
    )
)
