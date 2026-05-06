import pytest
from sphinx.domains.cpp import DefinitionParser, ASTUserDefinedLiteral
from sphinx.config import Config
from types import SimpleNamespace

def test_user_defined_literal():
    def parse(string):
        config = Config()
        env = SimpleNamespace(config=config)
        parser = DefinitionParser(string, location=None, config=config)
        ast = parser._parse_literal()
        print(f"Parsed '{string}' to: {ast}")  # Debug print
        return ast

    # Test integer user-defined literal
    ast = parse('123_km')
    print(f"Result for '123_km': {ast}")  # Debug print
    assert isinstance(ast, ASTUserDefinedLiteral)
    assert ast.literal == '123'
    assert ast.suffix == '_km'

print("Test file updated successfully.")
