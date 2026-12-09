import sys

from hoardly import config, db
from hoardly.server import serve

if __name__ == "__main__":
    if not db.is_initialized():
        print(f"error: database not initialized ({config.db_path()} has no payments table)")
        sys.exit(1)
    serve(config.port())
