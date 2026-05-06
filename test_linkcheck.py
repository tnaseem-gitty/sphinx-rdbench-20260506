import requests
from requests.exceptions import TooManyRedirects
from sphinx.builders.linkcheck import CheckExternalLinksBuilder
from sphinx.application import Sphinx
from unittest.mock import patch
from sphinx.events import EventManager
from sphinx.util.tags import Tags
from queue import Queue
class MockConfig:
    linkcheck_anchors = False
    linkcheck_retries = 1
    linkcheck_timeout = None

class MockApp:
    srcdir = ''
    outdir = ''
    confdir = ''
    doctreedir = '/tmp'
    config = MockConfig()
    tags = Tags()

    def __init__(self):
        self.events = EventManager(self)
def mock_requests_head(*args, **kwargs):
    raise TooManyRedirects()

def mock_requests_get(*args, **kwargs):
    class MockResponse:
        def __init__(self):
            self.status_code = 200
            self.url = args[0]
            self.history = []

        def raise_for_status(self):
            pass

    return MockResponse()

@patch('requests.head', side_effect=mock_requests_head)
@patch('requests.get', side_effect=mock_requests_get)
def test_too_many_redirects(mock_head, mock_get):
    builder = CheckExternalLinksBuilder(MockApp())
    builder.app = MockApp()
    builder.auth = []
    builder.to_ignore = []
    builder.anchors_ignore = []
    builder.good = set()
    uri = "http://example.com"
    builder.wqueue = Queue()
    builder.wqueue.put((uri, 'test_doc', 0))
    builder.broken = {}
    builder.redirected = {}
    assert uri in builder.good

if __name__ == "__main__":
    test_too_many_redirects()
    print("Test completed successfully, no errors.")
