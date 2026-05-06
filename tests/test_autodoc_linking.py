import pytest
from sphinx.testing.util import SphinxTestApp

@pytest.mark.sphinx('html', testroot='autodoc-linking')
def test_autodoc_linking(app: SphinxTestApp, status, warning):
    app.builder.build_all()
    
    html = (app.outdir / 'index.html').read_text()
    
    # Check that the classes and their limits are present
    assert '<code class="sig-prename descclassname">module_a.</code><code class="sig-name descname">ClassA</code>' in html
    assert '<code class="sig-prename descclassname">module_b.</code><code class="sig-name descname">ClassB</code>' in html
    assert '<code class="sig-name descname">limit</code><em class="property"> = 10</em>' in html
    assert '<code class="sig-name descname">limit</code><em class="property"> = 20</em>' in html
    
    # Check that the variables are correctly linked within their own classes
    assert 'id="module_a.ClassA.limit"' in html
    assert 'id="module_b.ClassB.limit"' in html
    
    # Check that the variables are not linked to each other
    assert 'href="#module_a.ClassA.limit">ClassB.limit' not in html
    assert 'href="#module_b.ClassB.limit">ClassA.limit' not in html

# Add the following content to the test root's conf.py
pytest_configure = '''
extensions = ['sphinx.ext.autodoc']
'''

# Add the following content to the test root's index.rst
index_rst = '''
Module A
========

.. automodule:: module_a
   :members:

Module B
========

.. automodule:: module_b
   :members:
'''

# Add the following content to the test root's module_a.py
module_a_py = '''
class ClassA:
    """Class A docstring."""
    
    limit = 10
    """Limit docstring for ClassA."""
'''

# Add the following content to the test root's module_b.py
module_b_py = '''
class ClassB:
    """Class B docstring."""
    
    limit = 20
    """Limit docstring for ClassB."""
'''
