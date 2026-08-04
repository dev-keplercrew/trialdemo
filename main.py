import sys


def validate_input(raw):
    if raw is None:
        raise ValueError("input cannot be None")
    if isinstance(raw, str):
        stripped = raw.strip()
        if not stripped:
            raise ValueError("input cannot be empty")
        return stripped
    raise ValueError(f"malformed input: expected str, got {type(raw).__name__}")


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    raw = argv[0] if argv else ""
    try:
        validated = validate_input(raw)
    except ValueError as e:
        print(f"Invalid input: {e}", file=sys.stderr)
        sys.exit(1)
    else:
        print(f"Validated input: {validated}")


if __name__ == "__main__":
    main()
