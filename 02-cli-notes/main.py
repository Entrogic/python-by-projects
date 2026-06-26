import sys
from storage import load_notes, save_notes
from utils import format_note


def print_help():
    print("Usage: python main.py <command> [args]")
    print()
    print("Commands:")
    print("  add <title> <body>   Create a new note")
    print("  list                 List all notes")
    print("  view <id>            View a note")
    print("  delete <id>          Delete a note")
    print("  help                 Show this message")


def main():
    args = sys.argv[1:]

    if not args or args[0] == "help":
        print_help()
        return

    command = args[0]

    if command == "add":
        if len(args) < 3:
            print("Usage: python main.py add <title> <body>")
            return
        title = args[1]
        body = " ".join(args[2:])
        notes = load_notes()
        note_id = max([n["id"] for n in notes], default=0) + 1
        notes.append({"id": note_id, "title": title, "body": body})
        save_notes(notes)
        print(f"Note {note_id} added.")

    elif command == "list":
        notes = load_notes()
        if not notes:
            print("No notes found.")
            return
        for note in notes:
            print(format_note(note))

    elif command == "view":
        if len(args) < 2:
            print("Usage: python main.py view <id>")
            return
        note_id = int(args[1])
        notes = load_notes()
        note = next((n for n in notes if n["id"] == note_id), None)
        if note:
            print(format_note(note, detailed=True))
        else:
            print(f"Note {note_id} not found.")

    elif command == "delete":
        if len(args) < 2:
            print("Usage: python main.py delete <id>")
            return
        note_id = int(args[1])
        notes = load_notes()
        new_notes = [n for n in notes if n["id"] != note_id]
        if len(new_notes) == len(notes):
            print(f"Note {note_id} not found.")
            return
        save_notes(new_notes)
        print(f"Note {note_id} deleted.")

    else:
        print(f"Unknown command: {command}")
        print_help()


if __name__ == "__main__":
    main()
