from sphinx.util.inspect import getdoc

class BaseClass:
    @property
    def base_attr(self):
        """Docstring for base_attr"""
        return "This is a base attribute"

    def base_method(self):
        """Docstring for base_method"""
        pass

class DerivedClass(BaseClass):
    @property
    def derived_attr(self):
        """Docstring for derived_attr"""
        return "This is a derived attribute"

    def derived_method(self):
        """Docstring for derived_method"""
        pass

# Test inherited attribute
print("Inherited attribute docstring:", getdoc(DerivedClass.base_attr, allow_inherited=True, cls=DerivedClass, name='base_attr'))

# Test inherited method
print("Inherited method docstring:", getdoc(DerivedClass.base_method, allow_inherited=True, cls=DerivedClass, name='base_method'))

# Test derived attribute
print("Derived attribute docstring:", getdoc(DerivedClass.derived_attr, allow_inherited=True, cls=DerivedClass, name='derived_attr'))

# Test derived method
print("Derived method docstring:", getdoc(DerivedClass.derived_method, allow_inherited=True, cls=DerivedClass, name='derived_method'))

print("Test completed.")
