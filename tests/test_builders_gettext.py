import pytest
from sphinx.builders.gettext import Message

def test_message_removes_duplicate_locations():
    text = "Test message"
    locations = [
        ("/path/to/file1.rst", 10),
        ("/path/to/file1.rst", 10),
        ("/path/to/file2.rst", 20),
        ("/path/to/file2.rst", 20),
        ("/path/to/file3.rst", 30),
    ]
    uuids = ["uuid1", "uuid2", "uuid3", "uuid4", "uuid5"]

    message = Message(text, locations, uuids)

    assert len(message.locations) == 3
    assert set(message.locations) == {
        ("/path/to/file1.rst", 10),
        ("/path/to/file2.rst", 20),
        ("/path/to/file3.rst", 30),
    }
    assert message.text == text
    assert message.uuids == uuids

if __name__ == "__main__":
    pytest.main([__file__])
