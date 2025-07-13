# logs/clear_logs.py
import os

# Define the path to your main workflow log file
# This path is relative to the Snakemake's working directory (project root)
log_file_path = "logs/workflow.log"

if os.path.exists(log_file_path):
    try:
        os.remove(log_file_path)
        print(f"[LOG CLEAR] Successfully cleared {log_file_path}")
    except Exception as e:
        print(f"[LOG CLEAR] Error clearing log file {log_file_path}: {e}")
else:
    print(f"[LOG CLEAR] Log file {log_file_path} does not exist, no need to clear.")