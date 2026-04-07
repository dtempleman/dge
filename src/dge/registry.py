COMPONENT_REGISTRY = {}


def register_component():

    def decorate(cls):
        COMPONENT_REGISTRY[cls.__name__] = cls
        return cls

    return decorate


SYSTEMS_REGISTRY = {}


def register_system():

    def decorate(cls):
        print(f"Registering... {cls.__name__}")
        SYSTEMS_REGISTRY[cls.__name__] = cls
        return cls

    return decorate
