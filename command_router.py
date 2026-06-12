from commands.browser import (
    open_site,
    search_web
)


def execute_command(text: str):

    text = text.lower().strip()

    if text.startswith("open "):

        site = text.replace(
            "open ",
            "",
            1
        )

        return open_site(site)

    if text.startswith("search "):

        query = text.replace(
            "search ",
            "",
            1
        )

        return search_web(query)

    return (
        "Command not recognized."
    )
