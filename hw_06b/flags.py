import copy


# __getattribute__ would intercept every lookup, including self._flags itself, and recurse.
class Flags:
    def __init__(self, **flags: str) -> None:
        self._flags = flags

    def __getattr__(self, name: str) -> str:
        # copy and deepcopy ask an empty instance for attributes before _flags exists,
        # so read it from __dict__ rather than as self._flags.
        flags: dict[str, str] = self.__dict__.get("_flags", {})
        if name in flags:
            return flags[name]
        raise AttributeError(f"no flag called {name}")


if __name__ == "__main__":
    flags = Flags(debug="on", verbose="off")
    print(flags.debug, hasattr(flags, "trace"), getattr(flags, "trace", "unset"))
    print(copy.copy(flags).verbose, copy.deepcopy(flags).verbose)
    try:
        flags.trace
    except AttributeError as exc:
        print("AttributeError:", exc)
