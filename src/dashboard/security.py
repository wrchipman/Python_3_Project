"""Checks for values that arrive from outside."""


def sanitize_filename(filename: str) -> str:
    """Return filename unchanged if it is a plain file name.

    Raises:
        ValueError: If it is empty, "." or "..", or holds a slash,
            a backslash or a null byte.
    """
    if filename in ("", ".", "..") or any(bad in filename for bad in ("/", "\\", "\0")):
        raise ValueError(f"unsafe file name: {filename!r}")
    return filename
