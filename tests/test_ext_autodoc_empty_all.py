import pytest
from sphinx.testing.util import SphinxTestApp
import sys
import os

# Add the path to the test module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'roots', 'test-ext-autodoc')))

@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodoc_empty_all(app: SphinxTestApp, status, warning):
    app.builder.build_all()
    content = (app.outdir / 'test_autodoc_empty_all.html').read_text()
    print("Content of test_autodoc_empty_all.html:")
    print(content)
    print("End of content")

    # Debug prints
    import test_autodoc_empty_all
    print("__all__ attribute of test_autodoc_empty_all:", test_autodoc_empty_all.__all__)
    print("Module members:", dir(test_autodoc_empty_all))

    assert 'function:: foo' not in content
    assert 'function:: bar' not in content
    assert 'function:: baz' not in content
    assert 'No members found for' in content
