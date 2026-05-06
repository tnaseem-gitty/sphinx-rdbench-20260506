from sphinx.ext.autodoc import FunctionDocumenter
from sphinx.ext.autodoc.directive import AutodocDirective
from sphinx.config import Config
from sphinx.util.docstrings import prepare_docstring

class MockDirective:
    def __init__(self):
        self.env = type('env', (object,), {})()
        self.env.config = Config()
        self.env.config.autodoc_docstring_signature = True
        self.env.config.autodoc_typehints = 'none'
        self.env.config.strip_signature_backslash = False
        self.env.events = type('events', (object,), {'emit_firstresult': lambda *args: None})()
        self.env.app = type('app', (object,), {'emit': lambda *args: None})()
        self.state = self
        self.state.document = self
        self.settings = self
        self.tab_width = 4
        self.genopt = type('genopt', (object,), {})()

    def warn(self, msg):
        print(msg)

    def info(self, msg):
        print(msg)

def test_autodoc_docstring_signature():
    docstring = """
    void overloaded_method(int a)
    void overloaded_method(float a)
    """
    docstring = prepare_docstring(docstring)
    directive = MockDirective()
    documenter = FunctionDocumenter(directive, 'overloaded_method')
    documenter.get_doc = lambda: [docstring]
    documenter.objpath = ['overloaded_method']
    documenter.args = None
    documenter.retann = None
    documenter.object = lambda: None  # Mock a callable object

    signature = documenter.format_signature()
    print(signature)

if __name__ == "__main__":
    test_autodoc_docstring_signature()
    print("Test completed successfully, no errors.")
