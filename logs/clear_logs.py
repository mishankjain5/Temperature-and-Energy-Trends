import os
import shutil
import logging

def clear_logs():
    log_dir = os.path.join(os.path.dirname(__file__), '..', 'logs')

    # Close all logging handlers to release file locks
    for handler in logging.root.handlers[:]:
        handler.close()
        logging.root.removeHandler(handler)

    if os.path.exists(log_dir):
        shutil.rmtree(log_dir)

    os.makedirs(log_dir)
    print("✔ Cleared and recreated log directory:", log_dir)

if __name__ == "__main__":
    clear_logs()

