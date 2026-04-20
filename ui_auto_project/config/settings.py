import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    BASE_URL = os.getenv("BASE_URL", "http://125.122.38.120:75")
    USERNAME = os.getenv("TEST_USERNAME", "w")
    PASSWORD = os.getenv("TEST_PASSWORD", "admin@#123")
    
    BROWSER = os.getenv("BROWSER", "chromium")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    TIMEOUT = int(os.getenv("TIMEOUT", "30000"))
    SLOW_MO = int(os.getenv("SLOW_MO", "1000"))  # 动作延迟，单位毫秒
    WINDOW_MAXIMIZE = os.getenv("WINDOW_MAXIMIZE", "true").lower() == "true"
    
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), os.getenv("LOG_DIR", "./logs"))
    REPORT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), os.getenv("REPORT_DIR", "./reports"))
    
    @staticmethod
    def ensure_directories():
        os.makedirs(Settings.LOG_DIR, exist_ok=True)
        os.makedirs(Settings.REPORT_DIR, exist_ok=True)
        os.makedirs(os.path.join(os.path.dirname(os.path.dirname(__file__)), "temp"), exist_ok=True)
