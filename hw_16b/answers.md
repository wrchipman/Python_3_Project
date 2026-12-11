With `target_metadata = None`, autogenerate has no models to compare the database
against, so it stops with an error saying env.py provides no MetaData object
(see a3.out.txt) and writes no revision.
