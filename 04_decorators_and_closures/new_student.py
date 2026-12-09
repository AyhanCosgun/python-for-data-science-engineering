import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generates a student id as a random string of 15 lowercase letters."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A class representing a student with name, surname,
    active status, an auto-generated login, and a random generated id."""
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(default_factory=generate_id, init=False)

    def __post_init__(self):
        """Generates the login for the student after initialization."""
        self.login = self.name[0] + self.surname


def main():
    """Demonstrates the usage of the Student class."""

    student = Student(name="Edward", surname="agle")
    print(student)

    # student = Student(name="Edward", surname="agle", id="toto")
    # print(student)

    # Error: id is not a valid argument for Student
    # and is generated automatically.

    # In a dataclass, fields with default values or default factories
    # cannot be passed as arguments during initialization.


if __name__ == "__main__":
    main()
