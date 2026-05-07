import os
from dotenv import load_dotenv

load_dotenv()

# データベース設定（.envファイルで管理）
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "real_estate")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# スクレイピング設定
SCRAPE_INTERVAL_HOURS = 6   # 6時間ごとに実行
REQUEST_DELAY_SECONDS = 2   # サーバー負荷対策
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}