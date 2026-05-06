import pytest
from sphinx.extension import verify_needs_extensions
from sphinx.errors import VersionRequirementError
from types import SimpleNamespace

class MockApp:
    def __init__(self, extensions):
        self.extensions = extensions

def test_verify_needs_extensions():
    config = SimpleNamespace(needs_extensions={'test_ext': '0.6.0'})
    
    # Test with a lower version (should raise an error)
    app = MockApp({'test_ext': SimpleNamespace(version='0.5.0')})
    with pytest.raises(VersionRequirementError):
        verify_needs_extensions(app, config)
    
    # Test with the same version (should not raise an error)
    app = MockApp({'test_ext': SimpleNamespace(version='0.6.0')})
    verify_needs_extensions(app, config)
    
    # Test with a higher version (should not raise an error)
    app = MockApp({'test_ext': SimpleNamespace(version='0.10.0')})
    verify_needs_extensions(app, config)

    # Test with an unknown version (should log a warning, not raise an error)
    app = MockApp({'test_ext': SimpleNamespace(version='unknown version')})
    verify_needs_extensions(app, config)

if __name__ == '__main__':
    pytest.main([__file__])
