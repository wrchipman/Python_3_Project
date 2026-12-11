# Spoke 2.0.0

This is a major release (from 1.8.3) because an option and an API field were renamed
in ways that break existing scripts and clients.

## Breaking changes

- The `--units` option is now `--distance-unit`, and `--units` no longer works. This
  affects anyone who types it or has it in a script. Replace it with
  `--distance-unit`.
- API responses now call the number of docks `docks` instead of `dock_count`. This
  affects anything that reads the API. Read `docks` before you upgrade the server.

## New

- `spoke stations --near` lists the stations close to a location.
- The ride export has a new bike id column.

## Changed

- Station search results now list the closest station first.

## Fixed

- Spoke no longer crashes on a ride that has no end time.
- The monthly report now shows the right total when a ride crosses midnight.
