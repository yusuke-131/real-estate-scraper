from database import init_db, export_to_csv
from scheduler import run_scraping
import schedule
import time
from config import SCRAPE_INTERVAL_HOURS

if __name__ == "__main__":
    # 1. DBテーブル初期化
    init_db()

    # 2. 初回スクレイピング実行
    run_scraping()

    # スクレイピング後にCSV出力
    export_to_csv()

    # 3. 定期実行ループ
    schedule.every(SCRAPE_INTERVAL_HOURS).hours.do(run_scraping)
    print(f"⏰ {SCRAPE_INTERVAL_HOURS}時間ごとに自動実行します")

    while True:
        schedule.run_pending()
        time.sleep(60)