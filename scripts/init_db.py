from rag_eval_observatory.db import get_db_path, init_db


def main() -> None:
    init_db()
    print(f"Initialized SQLite database at: {get_db_path()}")


if __name__ == "__main__":
    main()
