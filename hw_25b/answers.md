Run line, with the key taken from your shell's environment and never typed:

    docker run -p 5000:5000 -e TIDEBOARD_KEY tideboard

Not run. tideboard is made up, and the image was not built. Also add a
`.dockerignore` so `COPY . .` does not pick up `.env` or a virtual environment.
