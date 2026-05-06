from typing import Any, Callable
from sphinx.util import inspect
from sphinx.util.inspect import safe_getattr, ispartial

def getdoc(obj: Any, attrgetter: Callable = safe_getattr,
           allow_inherited: bool = False, cls: Any = None, name: str = None) -> str:
    """Get the docstring for the object.

    This tries to obtain the docstring for some kind of objects additionally:

    * partial functions
    * inherited docstring
    * inherited decorated methods
    """
    doc = attrgetter(obj, '__doc__', None)
    if ispartial(obj) and doc == obj.__class__.__doc__:
        return getdoc(obj.func)
    elif doc is None and allow_inherited:
        if cls and name:
            for basecls in getattr(cls, '__mro__', []):
                if name in basecls.__dict__:
                    doc = attrgetter(basecls.__dict__[name], '__doc__', None)
                    if doc:
                        return doc
        doc = inspect.getdoc(obj)
    return doc
    return doc
    return doc
    return doc
    return doc
    return doc
    return doc
    return doc
    return doc
from sphinx.util.inspect import getdoc

class BaseClass:
    """Base class docstring."""
    base_attr = "Base attribute"

class DerivedClass(BaseClass):
    """Derived class docstring."""
    derived_attr = "Derived attribute"

# Test function to check inherited attributes
def test_inherited_attributes():
    doc = getdoc(DerivedClass, allow_inherited=True, cls=DerivedClass, name='base_attr')
    assert doc == "Base class docstring.", f"Expected 'Base class docstring.', but got {doc}"

    doc = getdoc(DerivedClass, allow_inherited=True, cls=DerivedClass, name='derived_attr')
    assert doc == "Derived class docstring.", f"Expected 'Derived class docstring.', but got {doc}"

if __name__ == "__main__":
    test_inherited_attributes()
    print("All tests passed.")
