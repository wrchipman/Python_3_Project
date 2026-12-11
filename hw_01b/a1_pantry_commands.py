"""Turn one typed line into a tuple with a single match statement."""


def parse_command(line: str) -> tuple[object, ...]:
    match line.split():
        case ["stock", item, count] if count.isdigit():
            return ("stock", item, int(count))
        case ["stock", _, count]:
            raise ValueError(f"bad count: {count}")
        case ["use", item]:
            return ("use", item)
        case ["list"]:
            return ("list",)
        case ["report", *names]:
            return ("report", names)
        case _:
            raise ValueError(f"unknown command: {line}")


if __name__ == "__main__":
    for text in (
        "stock bread 3",
        "use bread",
        "list",
        "report",
        "report bread jam",
        "stock bread many",
        "sell bread",
    ):
        try:
            print(f"{text!r} -> {parse_command(text)}")
        except ValueError as exc:
            print(f"{text!r} -> ValueError: {exc}")
