import pytest
from unittest.mock import Mock, PropertyMock
from sphinx.ext.autodoc import DocstringSignatureMixin

def test_multiple_signatures():
    class TestDocumenter(DocstringSignatureMixin):
        env = Mock()
        env.config.autodoc_docstring_signature = True
        
        def __init__(self):
            self.args = None
            self.retann = None
            self.directive = Mock()
            self.directive.state = Mock()
            self.directive.state.document = Mock()
            self.directive.state.document.settings = Mock()
            type(self.directive.state.document.settings).tab_width = PropertyMock(return_value=8)
        
        def get_doc(self, encoding=None, ignore=None):
            return [[
                'This is a test function with multiple signatures.',
                '',
                'func(arg1, arg2)',
                'func(arg1, arg2, arg3)',
                'func(arg1, arg2, arg3, arg4) -> int',
                '',
                'Some more documentation...'
            ]]

    documenter = TestDocumenter()
    signatures = documenter._find_signature()

    assert len(signatures) == 3
    assert signatures[0] == ('arg1, arg2', '')
    assert signatures[1] == ('arg1, arg2, arg3', '')
    assert signatures[2] == ('arg1, arg2, arg3, arg4', 'int')

    formatted_sig = documenter.format_signature()
    expected_sig = '(arg1, arg2) or (arg1, arg2, arg3) or (arg1, arg2, arg3, arg4) -> int'
    assert formatted_sig == expected_sig

if __name__ == '__main__':
    pytest.main([__file__])
