import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def print_header():
    print("\n" + "=" * 45)
    print("        ✅  TO-DO-LISTE  — Python")
    print("=" * 45)


def print_tasks(tasks):
    if not tasks:
        print("\n  📭 Keine Aufgaben vorhanden.\n")
        return
    print(f"\n  {'Nr':<4} {'Status':<8} Aufgabe")
    print("  " + "-" * 38)
    for i, task in enumerate(tasks, 1):
        status = "✅" if task["done"] else "⬜"
        print(f"  {i:<4} {status:<8} {task['title']}")
    print()


def add_task(tasks):
    title = input("  📝 Neue Aufgabe eingeben: ").strip()
    if not title:
        print("  ⚠️  Aufgabe darf nicht leer sein!")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"  ✅ Aufgabe '{title}' hinzugefügt!")


def mark_done(tasks):
    print_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("  🔢 Nummer der erledigten Aufgabe: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            save_tasks(tasks)
            print(f"  ✅ Aufgabe {num} als erledigt markiert!")
        else:
            print("  ⚠️  Ungültige Nummer!")
    except ValueError:
        print("  ⚠️  Bitte eine gültige Zahl eingeben!")


def delete_task(tasks):
    print_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("  🗑️  Nummer der zu löschenden Aufgabe: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"  🗑️  Aufgabe '{removed['title']}' gelöscht!")
        else:
            print("  ⚠️  Ungültige Nummer!")
    except ValueError:
        print("  ⚠️  Bitte eine gültige Zahl eingeben!")


def print_menu():
    print("  1. 📋 Alle Aufgaben anzeigen")
    print("  2. ➕ Aufgabe hinzufügen")
    print("  3. ✅ Aufgabe als erledigt markieren")
    print("  4. 🗑️  Aufgabe löschen")
    print("  5. 🚪 Beenden")
    print()


def main():
    tasks = load_tasks()
    print_header()

    while True:
        print_menu()
        choice = input("  👉 Auswahl (1-5): ").strip()

        if choice == "1":
            print_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("\n  👋 Auf Wiedersehen!\n")
            break
        else:
            print("  ⚠️  Ungültige Auswahl! Bitte 1-5 eingeben.")


if __name__ == "__main__":
    main()
