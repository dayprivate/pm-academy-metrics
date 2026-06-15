"""Orquestador local de sincronizacion mock."""

from jobs.sync_classroom import main as sync_classroom
from jobs.sync_forms import main as sync_forms


def main() -> None:
    sync_classroom()
    sync_forms()


if __name__ == "__main__":
    main()

