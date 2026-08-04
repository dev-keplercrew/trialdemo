"""Main entry point for the project.

Provides a generic retry-with-backoff decorator, a primary operation
wrapped by it, and a main() function with basic error handling.
"""
import functools
import sys
import time


def retry_with_backoff(max_attempts=3, base_delay=0.5, exceptions=(Exception,)):
    """Decorator factory that retries a callable with exponential backoff.

    Args:
        max_attempts: Maximum number of attempts before giving up.
        base_delay: Base delay in seconds; delay doubles each retry
            (base_delay * 2**attempt).
        exceptions: Tuple of exception types that should trigger a retry.

    Returns:
        A decorator that wraps a callable with retry/backoff behavior.
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_exception = exc
                    print(
                        f"[retry_with_backoff] attempt {attempt + 1}/{max_attempts} "
                        f"for {func.__name__!r} failed: {exc}",
                        file=sys.stderr,
                    )
                    if attempt < max_attempts - 1:
                        delay = base_delay * (2 ** attempt)
                        time.sleep(delay)
            assert last_exception is not None
            raise last_exception

        return wrapper

    return decorator


def primary_operation(argv=None):
    """Perform the main work of the program.

    Reads input tokens from argv (defaulting to sys.argv[1:]), parses
    them as numbers, and returns their sum. Raises ValueError if no
    input is provided or a token cannot be parsed.

    Args:
        argv: Optional list of argument strings. Defaults to sys.argv[1:].

    Returns:
        The sum of the parsed numeric arguments.
    """
    if argv is None:
        argv = sys.argv[1:]

    if not argv:
        raise ValueError("no input provided")

    total = 0.0
    for token in argv:
        total += float(token)

    return total


@retry_with_backoff(max_attempts=3, base_delay=0.5, exceptions=(Exception,))
def run_primary_operation(argv=None):
    """Retry-wrapped invocation of primary_operation."""
    return primary_operation(argv)


def main(argv=None):
    """Program entry point with basic error handling."""
    try:
        result = run_primary_operation(argv)
        print(f"Result: {result}")
    except Exception as exc:
        print(f"Error: operation failed after retries: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
