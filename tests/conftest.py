import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# Load .env before app imports Settings
from dotenv import load_dotenv

load_dotenv(ROOT / ".env")
