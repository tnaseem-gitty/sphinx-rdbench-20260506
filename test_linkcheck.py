import requests
from sphinx.builders.linkcheck import CheckExternalLinksBuilder

# Mock configuration
class MockApp:
    srcdir = ''
    outdir = ''
    config = {
        'linkcheck_anchors': True,
        'linkcheck_request_headers': {},
    }

# Mock URI
uri = "https://google.com/test.txt#test"

# Initialize the builder
builder = CheckExternalLinksBuilder(MockApp())

# Function to test link check
def test_link_check():
    try:
        builder.check_uri(uri)
    except Exception as e:
        print(e)

# Run the test
test_link_check()
