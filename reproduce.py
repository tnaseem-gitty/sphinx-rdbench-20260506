from sphinx.ext.autodoc import FunctionDocumenter
from sphinx.application import Sphinx
from sphinx.util.docutils import LoggingReporter
from docutils.parsers.rst import directives, Directive
from docutils import nodes

class TestDirective(Directive):
    has_content = True

    def run(self):
        return [nodes.literal_block(text=self.content[0], rawsource=self.content[0])]

directives.register_directive('test', TestDirective)

def foo(a, b=0, /, c=1):
    pass

def setup(app: Sphinx):
    app.add_directive('test', TestDirective)
    return {'version': '0.1'}

# Create a documenter instance
from sphinx.environment import BuildEnvironment
from unittest.mock import MagicMock

# Create a mock directive with the necessary attributes
directive = MagicMock()
directive.env.config = MagicMock()
directive.env.config.autodoc_mock_imports = []

documenter = FunctionDocumenter(directive, 'reproduce.foo')
#documenter = FunctionDocumenter(directive, 'foo')
documenter.generate()
# Create a mock environment
# Create a dummy document
reporter = LoggingReporter('dummy')
document = nodes.document('', reporter)
#document.settings.env = None

# Process the document
documenter.add_directive_header(2)
print(documenter.result)
# Create a dummy document
reporter = LoggingReporter('dummy')
document = nodes.document('', reporter)
document.settings.env = None

# Process the document
documenter.add_directive_header(2)
print(documenter.result)
