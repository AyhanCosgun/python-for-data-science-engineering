class calculator:
    """A class that represents a calculator for vector-scalar operations."""
    def __init__(self, vector: list):
        """Initializes a vector with properties of the class calculator."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Adds each entry of the vector with the scalar given
        and prints the resulting vector."""
        self.vector = [entry + object for entry in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiplies each entry of the vector with the scalar given
        and prints the resulting vector."""
        self.vector = [entry * object for entry in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtracts each entry of the vector with the scalar given
        and prints the resulting vector."""
        self.vector = [entry - object for entry in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divides each entry of the vector with the scalar given
        and prints the resulting vector."""
        if object == 0:
            print("Error: division by zero")
            return
        self.vector = [entry / object for entry in self.vector]
        print(self.vector)


def main():
    """Demonstrates the usage of the calculator class
    for vector-scalar operations."""
    v1 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v1 + 5
    print("---")
    v2 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v2 * 5
    print("---")
    v3 = calculator([10.0, 15.0, 20.0])
    v3 - 5
    v3 / 5


if __name__ == "__main__":
    main()
