import logging
from pathlib import Path

LOG_PATH = Path(__file__).parent / "data" / "journal.log"

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)


def log_action(message):
    logging.info(message)


def show_journal():
    if not LOG_PATH.exists():
        print("Журнал отсутствует")
        return

    with open(LOG_PATH, "r", encoding="utf-8") as file:
        content = file.read()

        if not content.strip():
            print("Журнал пуст")
            return

        print("\n Журнал действий")
        print(content)