class classproperty:
    """
    A decorator that converts a method with a single cls parameter into a property
    that can be accessed directly from the class.
    """
    def __init__(self, func):
        self.func = func

    def __get__(self, obj, cls=None):
        return self.func(cls)

class TestClassProperty:
    """A class with a class property."""

    @classproperty
    def class_property(cls):
        """A class property."""
        return "class property value"
