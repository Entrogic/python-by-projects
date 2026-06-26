def format_note(note: dict, detailed: bool = False) -> str:
    if detailed:
        return (
            f"ID: {note['id']}\n"
            f"Title: {note['title']}\n"
            f"Body: {note['body']}\n"
            + "-" * 30
        )
    return f"{note['id']:>3} | {note['title']}"
