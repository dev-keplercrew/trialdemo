"""Main entry point for trialdemo."""

from config import load_config


def startup():
    config = load_config()
    print(f"Starting {config['app_name']} in {config['env']} mode "
          f"(log_level={config['log_level']}, port={config['port']})")
    return config


def main():
    startup()


if __name__ == "__main__":
    main()
