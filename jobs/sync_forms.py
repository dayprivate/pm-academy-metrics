"""Stub local para futura sincronizacion de Google Forms."""

from datetime import datetime, timezone


def main() -> None:
    print(
        {
            "job": "sync_forms",
            "status": "mock",
            "ran_at": datetime.now(timezone.utc).isoformat(),
        }
    )


if __name__ == "__main__":
    main()

