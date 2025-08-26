from dge.ecs.component import ComponentArray, ComponentManager
from dge.ecs import Entity, ComponentType


class DummyComponentA:
    def __init__(self) -> None:
        pass


class DummyComponentB:
    def __init__(self) -> None:
        pass


class TestComponentManager:

    cm = ComponentManager()
    comp_a = DummyComponentA()
    comp_b = DummyComponentB()
    comp_type = ComponentType(0)
    ent = Entity(0)

    def test_register(self):
        self.cm.register_component(DummyComponentA)

    def test_add(self):
        self.cm.add_component(self.ent, self.comp_a)
        assert self.cm.get_component_array(DummyComponentA).size == 1

    def test_get_array(self):
        comp_array = self.cm.get_component_array(DummyComponentA)
        assert self.comp_a in comp_array.components

    def test_remove(self):
        self.cm.remove_component(self.ent, DummyComponentA)
        assert self.cm.get_component_array(DummyComponentA).size == 0
        assert len(self.cm.get_component_array(DummyComponentA).components) == 1
        assert self.comp_a in self.cm.get_component_array(DummyComponentA).components

    def test_get_type(self):
        comp_type = self.cm.get_component_type(DummyComponentA)
        assert comp_type == self.comp_type

    def test_entity_destroyed(self):
        self.cm.register_component(DummyComponentB)
        self.cm.add_component(self.ent, self.comp_b)
        assert self.cm.get_component_array(DummyComponentB).size == 1
        assert len(self.cm.get_component_array(DummyComponentB).components) == 1
        assert self.comp_b in self.cm.get_component_array(DummyComponentB).components
        self.cm.entity_destroyed(self.ent)
        assert self.cm.get_component_array(DummyComponentB).size == 0
        assert len(self.cm.get_component_array(DummyComponentB).components) == 1
        assert self.comp_b in self.cm.get_component_array(DummyComponentB).components


class TestComponentArray:
    ca = ComponentArray()
    comp = DummyComponentA()
    ent = Entity(0)

    def test_insert_data(self):
        self.ca.insert_data(self.ent, self.comp)
        assert self.ca.size == 1
        assert len(self.ca.components) == 1
        assert self.comp in self.ca.components

    def test_get_data(self):
        comp = self.ca.get_data(self.ent)
        assert comp is self.comp

    def test_remove_data(self):
        self.ca.remove_data(self.ent)
        assert self.ca.size == 0
        assert len(self.ca.components) == 1
        assert self.comp in self.ca.components

    def test_entity_destroyed(self):
        self.ca.insert_data(self.ent, self.comp)
        assert self.ca.size == 1
        assert len(self.ca.components) == 1
        assert self.comp in self.ca.components
        self.ca.remove_data(self.ent)
        assert self.ca.size == 0
        assert len(self.ca.components) == 1
        assert self.comp in self.ca.components
