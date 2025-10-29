import subprocess

class GeminiObject:
    def __init__(self):
        pass

    def gemini_cli_query(self, prompt: str) -> str:
        """
        Executes a Gemini CLI query and returns the output

        Args:
            prompt: string
        Returns:
            string
        """

        try:
            command = ["gemini", "-p", prompt]
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True,
                shell=True
            )
            return result.stdout.strip()[27::]
        except subprocess.CalledProcessError as e:
            return f"Error running Gemini CLI: {e.stderr}"
        except FileNotFoundError:
            return "Error: 'gemini' command not found. Ensure the Gemini CLI is installed and in your system PATH."




if __name__ == "__main__":
    query = "as client_1, do a vector search - what are the advantages of gpt 4 over it's predecessors"
    ob = GeminiObject()
    output = ob.gemini_cli_query(query)
    print(output)