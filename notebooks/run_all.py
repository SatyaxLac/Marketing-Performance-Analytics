"""Execute the portfolio notebooks with the current environment's Python kernel."""

from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    directory = Path(__file__).resolve().parent
    for path in sorted(directory.glob("*.ipynb")):
        book = nbformat.read(path, as_version=4)
        client = NotebookClient(book, timeout=120, kernel_name="python3",
                                resources={"metadata": {"path": str(directory)}},
                                record_timing=False)
        client.execute()
        nbformat.validate(book)
        nbformat.write(book, path)
        print(f"Executed {path.name}")


if __name__ == "__main__":
    main()
