"""Small console logging helpers used across the pipeline."""


def log_info(message: str) -> None:
    """Print an informational progress message."""
    print(f"[INFO] {message}")


def log_success(message: str) -> None:
    """Print a success message."""
    print(f"[SUCCESS] {message}")


def log_warning(message: str) -> None:
    """Print a non-fatal warning message."""
    print(f"[WARNING] {message}")


def log_error(message: str) -> None:
    """Print an error message for a handled failure."""
    print(f"[ERROR] {message}")
