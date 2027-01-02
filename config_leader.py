import json
from typing import Any


def load_config(config_path: str) -> dict[str, Any]:
    try:
        with open(config_path, "r", encoding="utf-8") as file:
            content = "\n".join(
                line for line in file
                if not line.lstrip().startswith("#")
            )

        config = json.loads(content)

        if not isinstance(config, dict):
            raise ValueError("Configuration must be a JSON object.")

        return config

    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Configuration error: {error}")
        return {}


if __name__ == "__main__":
    config = load_config("config.json")

    print(config)
    print(config.get("WINDOW_WIDTH"))
