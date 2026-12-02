"""Command line entry point: asks for a name and prints a greeting."""
from app.utils import greet_user


def main():
    """Read a name from stdin and print the greeting."""
    user_name = input("Enter your name: ")
    print(greet_user(user_name))


if __name__ == "__main__":
    main()
