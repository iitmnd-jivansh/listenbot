from ollama import chat


MODEL = "qwen3:4b"


def normalize_command(
    text: str
):

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
Convert the user request
into one of:

open <site>

search <query>

Return only the command.
"""
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return (
        response["message"]
        ["content"]
        .strip()
    )
