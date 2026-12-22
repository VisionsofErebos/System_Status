from typing import Any

import mysql.connector

from system_status.alters import (
    add_alter,
    delete_alter,
    list_alters,
    set_fronting_status,
    update_alter,
)
from system_status.config import Settings


def _show_alter(alter: dict[str, Any]) -> None:
    print(
        f"ID: {alter['ID']}\n"
        f"Name: {alter['Name']}\n"
        f"Pronouns: {alter['Pronouns']}\n"
        f"Info: {alter['Info']}\n"
        f"Fronting: {'Yes' if alter['Fronting'] else 'No'}\n"
    )


def _read_id() -> int:
    return int(input("Alter ID: ").strip())


def _read_fronting() -> bool:
    while True:
        answer = input("Is this Alter fronting? (y/n): ").strip().lower()
        if answer in {"y", "yes", "true", "1"}:
            return True
        if answer in {"n", "no", "false", "0"}:
            return False
        print("Enter yes or no.")


def run_menu(settings: Settings) -> int:
    while True:
        print(
            "\n=== System Status ===\n"
            "1. Add Alter\n"
            "2. List Alters\n"
            "3. Edit Alter\n"
            "4. Set Fronting Status\n"
            "5. Delete Alter\n"
            "0. Exit"
        )
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Name: ").strip()
                pronouns = input("Pronouns: ").strip()
                info = input("Info: ").strip()
                fronting = _read_fronting()
                alter_id = add_alter(settings, name, pronouns, info, fronting)
                print(f"Added Alter with ID {alter_id}.")

            elif choice == "2":
                alters = list_alters(settings)
                if not alters:
                    print("No Alters found.")
                for alter in alters:
                    _show_alter(alter)

            elif choice == "3":
                alter_id = _read_id()
                name = input("New name: ").strip()
                pronouns = input("New pronouns: ").strip()
                info = input("New info: ").strip()
                fronting = _read_fronting()
                if update_alter(
                    settings, alter_id, name, pronouns, info, fronting
                ):
                    print("Alter updated.")
                else:
                    print("No row changed; the ID may not exist or the values may be unchanged.")

            elif choice == "4":
                alter_id = _read_id()
                fronting = _read_fronting()
                if set_fronting_status(settings, alter_id, fronting):
                    print("Fronting status updated.")
                else:
                    print("No change; the ID may not exist or the status is already set.")

            elif choice == "5":
                alter_id = _read_id()
                confirm = input(f"Delete Alter {alter_id}? (y/N): ").strip().lower()
                if confirm == "y":
                    if delete_alter(settings, alter_id):
                        print("Alter deleted.")
                    else:
                        print("Alter ID not found.")

            elif choice == "0":
                return 0

            else:
                print("Choose one of the listed options.")

        except ValueError:
            print("Please enter a valid numeric ID.")
        except mysql.connector.Error as error:
            print(f"Database operation failed: {error}")