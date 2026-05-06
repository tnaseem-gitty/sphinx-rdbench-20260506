import pytest
from sphinx.ext.napoleon import Config
from sphinx.ext.napoleon.docstring import NumpyDocstring

def test_multiple_parameters_on_same_line():
    config = Config(napoleon_use_param=True)
    docstring = '''
    Parameters
    ----------
    param1, param2 : int
        Description of param1 and param2.
    param3 : str
        Description of param3.
    '''
    
    doc = NumpyDocstring(docstring, config)
    parsed = str(doc)
    
    expected = '''
Parameters
----------
param1 : int
    Description of param1 and param2.
param2 : int
    Description of param1 and param2.
param3 : str
    Description of param3.
'''
    
    assert expected.strip() in parsed.strip()

def test_multiple_parameters_with_type():
    config = Config(napoleon_use_param=True)
    docstring = '''
    Parameters
    ----------
    param1, param2 : int, optional
        Description of param1 and param2.
    param3 : str
        Description of param3.
    '''
    
    doc = NumpyDocstring(docstring, config)
    parsed = str(doc)
    
    expected = '''
Parameters
----------
param1 : int, optional
    Description of param1 and param2.
param2 : int, optional
    Description of param1 and param2.
param3 : str
    Description of param3.
'''
    
    assert expected.strip() in parsed.strip()
