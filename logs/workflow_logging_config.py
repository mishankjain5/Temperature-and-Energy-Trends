# scripts/workflow_logging_config.py
import logging
import os

def setup_workflow_logging(log_file="logs/workflow.log"):
    """
    Sets up centralized logging for the Snakemake workflow.
    All logs go to 'logs/workflow.log'.
    """
    log_dir = os.path.dirname(log_file)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir)

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )

    workflow_logger = logging.getLogger('workflow_logger')
    workflow_logger.info(f"Workflow logging initialized. Logs in: {os.path.abspath(log_file)}")

if __name__ == "__main__":
    setup_workflow_logging()
    logger = logging.getLogger('workflow_logger')
    logger.info("Test message from the logging setup script.")