from docutils.core import publish_parts
from docutils.parsers.rst import roles
from sphinx.roles import kbd_role

# Register the kbd role
roles.register_local_role('kbd', kbd_role)

# Test cases
test_cases = [
    ":kbd:`A`",
    ":kbd:`Ctrl-C`",
    ":kbd:`Shift-+`",
    ":kbd:`Ctrl+Alt+Delete`",
    ":kbd:`Ctrl-X Ctrl-S`",
    ":kbd:`-`",
    ":kbd:`+`",
    ":kbd:`^`"
]

for case in test_cases:
    result = publish_parts(case, writer_name='html')['fragment']
    print(f"Input: {case}")
    print(f"Output: {result}")
    print()

print("Test completed.")
