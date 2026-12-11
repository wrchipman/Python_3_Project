from typing import Any, ClassVar


class Plugin:
    registry: ClassVar[dict[str, type["Plugin"]]] = {}

    def __init_subclass__(cls, name: str = "", **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)  # an unknown keyword ends up here and fails
        Plugin.registry[name] = cls


class CsvPlugin(Plugin, name="csv"):
    pass


class JsonPlugin(Plugin, nmae="json"):
    pass


print(sorted(Plugin.registry))
