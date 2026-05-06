from sphinx.domains.python import PythonDomain
from sphinx.environment import BuildEnvironment
from collections import namedtuple

ObjectEntry = namedtuple('ObjectEntry', ['docname', 'node_id', 'objtype'])

class MockEnv:
    def __init__(self):
        self.domaindata = {'py': {'objects': {}}}

class MockPythonDomain(PythonDomain):
    def __init__(self):
        self.env = MockEnv()
        self.data = self.env.domaindata['py']

    def _module_priority(self, name, current_module):
        if name.startswith(current_module + '.'):
            return 2
        elif name.startswith(current_module.rsplit('.', 1)[0] + '.'):
            return 1
        else:
            return 0

def test_find_obj():
    domain = MockPythonDomain()
    domain.objects['mod.A'] = ObjectEntry('doc1', 'node1', 'class')
    domain.objects['mod.submod.A'] = ObjectEntry('doc2', 'node2', 'class')

    env = BuildEnvironment()

    # Test with current_module set to 'mod'
    results = domain.find_obj(env, 'mod', None, 'A', 'class', 0, 'mod')
    print("Results with current_module='mod':")
    for name, obj in results:
        print(f"  {name}: {obj}")

    # Test with current_module set to 'mod.submod'
    results = domain.find_obj(env, 'mod', None, 'A', 'class', 0, 'mod.submod')
    print("\nResults with current_module='mod.submod':")
    for name, obj in results:
        print(f"  {name}: {obj}")

if __name__ == "__main__":
    test_find_obj()
