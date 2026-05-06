import pytest
from sphinx.testing.util import SphinxTestApp

@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_class_property(app: SphinxTestApp):
    app.builder.build_all()

    content = (app.outdir / 'index.html').read_text()
    print("Generated HTML content:")
    print(content)
    assert '<dt class="sig sig-object py" id="test_class_property_module.TestClassProperty">' in content
    assert '<em class="property"><span class="pre">class</span> </em>' in content
    assert '<span class="sig-prename descclassname"><span class="pre">test_class_property_module.</span></span><span class="sig-name descname"><span class="pre">TestClassProperty</span></span>' in content
    assert '<p>A class with a class property.</p>' in content
    assert '<dt class="sig sig-object py" id="test_class_property_module.TestClassProperty.class_property">' in content
    assert '<span class="sig-name descname"><span class="pre">class_property</span></span>' in content
    assert '<dd><p>A class property.</p>' in content

def setup_module(module):
    pytest.importorskip('docutils')
