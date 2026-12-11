import typer

app = typer.Typer()
GLAZES = {"celadon": 1240, "tenmoku": 1280}

@app.command()
def fire(glaze: str, cone: int = 6) -> None:
    if glaze not in GLAZES:
        print(f"no glaze named {glaze}")
        typer.Exit(code=1)
    print(f"firing {glaze} to {GLAZES[glaze]} C at cone {cone}")

@app.command()
def list() -> None:
    for glaze in GLAZES:
        print(glaze)

if __name__ == "__main__":
    app()
