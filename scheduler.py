import schedule
import time
from scraper import scrape_suumo
from database import save_properties
from config import SCRAPE_INTERVAL_HOURS

def run_scraping():
    print("🚀 スクレイピング開始")
    properties = scrape_suumo("shiga")
    save_properties(properties)
    print("✅ 完了\n")