"""Stub local para futura sincronizacion de Google Classroom."""

from datetime import datetime, timezone


def main() -> None:
    print(
        {
            "job": "sync_classroom",
            "status": "mock",
            "ran_at": datetime.now(timezone.utc).isoformat(),
        }
    )


if __name__ == "__main__":
    main()

