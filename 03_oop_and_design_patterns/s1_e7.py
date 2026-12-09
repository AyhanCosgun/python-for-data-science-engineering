from s1_e9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initializes a Baratheon character
        with a first name and alive status."""
        super().__init__(first_name, is_alive)
        self.family_name = 'Baratheon'
        self.eyes = 'brown'
        self.hairs = 'dark'

    def die(self) -> None:
        """Changes the character's status to dead."""
        super().die()

    def __str__(self):
        """Overrides the default method __str__ to provide
        an informal string representation of the Baratheon character."""
        return f"Vector: {self.family_name, self.eyes, self.hairs}"

    def __repr__(self):
        """Overrides the default method __repr__ to provide
        a formal string representation of the Baratheon character."""
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initializes a Lannister character
        with a first name and alive status."""
        super().__init__(first_name, is_alive)
        self.family_name = 'Lannister'
        self.eyes = 'blue'
        self.hairs = 'light'

    def die(self) -> None:
        """Changes the character's status to dead."""
        super().die()

    def __str__(self):
        """Overrides the default method __str__ to provide
        an informal string representation of the Lannister character."""
        return f"Vector: {self.family_name, self.eyes, self.hairs}"

    def __repr__(self):
        """Overrides the default method __repr__ to provide
        a formal string representation of the Lannister character."""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Class method to create a Lannister character."""
        return cls(first_name, is_alive)


def main():
    """Demonstrates the usage of the Baratheon and Lannister classes."""

    Robert = Baratheon("Robert")
    print(Robert.__dict__)
    print(Robert.__str__)
    print(Robert.__repr__)
    print(Robert.is_alive)
    Robert.die()
    print(Robert.is_alive)
    print(Robert.__doc__)
    print("---")
    Cersei = Lannister("Cersei")
    print(Cersei.__dict__)
    print(Cersei.__str__)
    print(Cersei.is_alive)
    print("---")
    Jaine = Lannister.create_lannister("Jaine", True)
    print(f"Name : {Jaine.first_name, type(Jaine).__name__}, Alive : {Jaine.is_alive}")

    # print(f"\n Robert.__str__ : {Robert.__str__}")
    # print(f"Robert.__str__() : {Robert.__str__()} \n")

    # print(f"Robert.__repr__ : {Robert.__repr__}")
    # print(f"Robert.__repr__() : {Robert.__repr__()} \n")

    # print(f"Cersei.die : {Cersei.die}")
    # print(f"Cersei.die() : {Cersei.die()} \n")

    # print(f"Cersei.create_lannister : {Lannister.create_lannister}")
    # print(f"Cersei.create_lannister('Cersei2', True) : {Cersei.create_lannister('Cersei2', True)}")


if __name__ == "__main__":
    main()
