WELCOME_MESSAGE = f"""\
{"=" * 40}
{"Welcome to the assistant bot!":^40}
{"=" * 40}

Available commands:
* add <username> <phone> - Adds new user
* change <username> <phone> - Change user's phone
* phone <username> - get phone by username
* all - print all users
* quit, close - exits the bot
"""


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me a correct number of arguments please"
        except KeyError:
            return "Give me a correct name please"

    return inner


def parse_input(user_input: str):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()

    return cmd, *args


@input_error
def add_contact(args: list[str], contacts: dict[str:str]):

    if len(args) != 2:
        raise ValueError(f"Incorrect number of arguments: {len(args)} expected: 2")

    name, phone = args

    if name in contacts:
        return KeyError(f"Contact with name '{name}' already exists")

    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: list[str], contacts: dict[str:str]):

    if len(args) != 2:
        raise ValueError(f"Incorrect number of arguments: {len(args)} expected: 2")

    name, phone = args

    try:
        contacts[name]
    except KeyError as e:
        raise KeyError(f"Contact '{name}' not found") from e

    contacts[name] = phone

    return f"Contact '{name}' changed"


@input_error
def all_contacts(contacts: dict[str:str]):

    out = f"+============================================+\n"
    out += f"| {'Username':20} | {'Phone':20}|\n"
    out += f"+============================================+\n"
    if not len(contacts):
        out += f"| {'None':20}                       |\n"

    for contact in contacts:
        out += f"| {contact:20} | {contacts[contact]:20}|\n"
    out += f"+============================================+"
    return out


@input_error
def phone_contacts(args: list[str], contacts: dict[str:str]):

    if len(args) != 1:
        raise ValueError(f"Incorrect number of arguments: {len(args)} expected: 1")

    name = args[0]

    try:
        return contacts[name]
    except KeyError as e:
        raise KeyError(f"Contact '{name}' not found") from e


def main():
    print(WELCOME_MESSAGE)

    contacts = {}
    while True:
        command, *args = parse_input(input("Enter a command: "))

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(phone_contacts(args, contacts))

        elif command == "all":
            print(all_contacts(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
