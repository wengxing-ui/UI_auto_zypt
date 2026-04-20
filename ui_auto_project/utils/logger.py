import logging
import os
from config.settings import Settings

Settings.ensure_directories()

logger = logging.getLogger("ui_auto")
logger.setLevel(getattr(logging, Settings.LOG_LEVEL))

formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

file_handler = logging.FileHandler(os.path.join(Settings.LOG_DIR, "test.log"), encoding="utf-8")
file_handler.setFormatter(formatter)

console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(console_handler)
