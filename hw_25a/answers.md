- `typer.Exit` was created but not raised, so the code carried on into a `KeyError`.
- The message went to standard output. Use `typer.echo(..., err=True)`.
- `def list` hid the built-in. Rename the function and keep the command name with
  `@app.command(name="list")`.
