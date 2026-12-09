from abc import ABC, abstractmethod


class Character(ABC):
    """Represents a character in the Game of Thrones universe."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initializes a character with a first name and alive status."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self) -> None:
        """Changes the character's status to dead."""
        self.is_alive = False


class Stark(Character):
    """Represents a member of the Stark family."""
    def die(self) -> None:
        """Changes the character's status to dead."""
        super().die()


def main():
    """Demonstrates the usage of the Character and Stark classes."""
    Ned = Stark("Ned")
    print(Ned.__dict__)
    print(Ned.is_alive)
    Ned.die()
    print(Ned.is_alive)
    print(Ned.__doc__)
    print(Ned.__init__.__doc__)
    print(Ned.die.__doc__)
    print("---")
    Lyanna = Stark("Lyanna", False)
    print(Lyanna.__dict__)

    # hodor = Character("hodor")


if __name__ == "__main__":
    main()
