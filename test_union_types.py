from sphinx.ext.napoleon.docstring import NumpyDocstring

def test_function(param: 'str | int') -> 'str | None':
    """
    Test function for union types.

    Parameters
    ----------
    param : str | int
        A parameter that can be either a string or an integer.

    Returns
    -------
    str | None
        Returns a string or None.
    """
    pass

# Create a NumpyDocstring instance
docstring = NumpyDocstring(test_function.__doc__)

# Parse the docstring
parsed = str(docstring)

# Print the parsed docstring
print(parsed)

if "str | int" in parsed and "str | None" in parsed:
    print("Union types are correctly parsed!")
else:
    print("Union types are not correctly parsed.")
