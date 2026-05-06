class Square:
    """A class representing a square figure."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
    def area(self) -> int:
        """Calculate the area of the square."""
        return self.width * self.height
