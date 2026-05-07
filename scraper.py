import requests
import time
from bs4 import BeautifulSoup
from config import HEADERS, REQUEST_DELAY_SECONDS

def scrape_suumo(area: str = "shiga") -> list[dict]:
    properties = []
    base_url = "https://suumo.jp/jj/chintai/ichiran/FR301FC001/?ar=060&bs=040&ta=25&sc=25208&cb=0.0&ct=9999999&et=9999999&cn=9999999&mb=0&mt=9999999&shkr1=03&shkr2=03&shkr3=03&shkr4=03&fw2=&srch_navi=1"

    print(f"🔍 SUUMO スクレイピング開始: {area}")

    page = 1
    max_pages = 10  # 最大10ページ（300件）まで取得

    while page <= max_pages:
        print(f"  📄 {page}ページ目を取得中...")

        # ページ番号をURLに追加
        url = base_url + f"&page={page}"

        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")

            # 物件カードを取得
            items = soup.select("div.cassetteitem")

            # 物件が0件なら最終ページ
            if not items:
                print(f"  ✅ {page}ページ目で物件なし → 終了")
                break

            for item in items:
                try:
                    price_el = item.select_one("span.cassetteitem_other-emphasis")
                    price = _parse_price(price_el.get_text(strip=True)) if price_el else None

                    area_el = item.select_one("span.cassetteitem_menseki")
                    area_text = area_el.get_text(strip=True) if area_el else ""

                    prop = {
                        "source":     "suumo",
                        "title":      _get_text(item, "div.cassetteitem_content-title"),
                        "address":    _get_text(item, "li.cassetteitem_detail-col1"),
                        "access":     _get_text(item, "li.cassetteitem_detail-col2"),
                        "price":      price,
                        "floor_plan": _get_text(item, "span.cassetteitem_madori"),
                        "area":       _parse_area(area_text),
                        "url":        _get_url(item),
                        "age":        _parse_age(item),
                    }
                    properties.append(prop)

                except Exception as e:
                    print(f"⚠️ パースエラー（1件スキップ）: {e}")
                    continue

            page += 1
            time.sleep(REQUEST_DELAY_SECONDS)  # サーバー負荷対策

        except requests.RequestException as e:
            print(f"❌ リクエストエラー: {e}")
            break

    print(f"✅ 合計{len(properties)}件取得")
    return properties


# ── ヘルパー関数 ──────────────────────────────

def _get_text(item, selector: str) -> str:
    el = item.select_one(selector)
    return el.get_text(strip=True) if el else ""

def _get_url(item) -> str:
    el = item.select_one("a.js-cassette_link_href")
    if el:
        return "https://suumo.jp" + el.get("href", "")
    el = item.select_one("a")
    return "https://suumo.jp" + el.get("href", "") if el else ""

def _parse_price(text: str) -> float | None:
    try:
        return float(text.replace("万円", "").replace(",", "").strip())
    except ValueError:
        return None

def _parse_area(text: str) -> float | None:
    try:
        return float(text.replace("m2", "").replace("㎡", "").replace("m", "").strip())
    except ValueError:
        return None

def _parse_age(item) -> int | None:
    col3 = item.select_one("li.cassetteitem_detail-col3")
    if not col3:
        return None
    for div in col3.select("div"):
        text = div.get_text(strip=True)
        if "築" in text:
            try:
                return int(text.replace("築", "").replace("年", "").strip())
            except ValueError:
                return None
    return None