from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Property
from config import DATABASE_URL
import csv
from datetime import datetime

# DB接続エンジン作成
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def init_db():
    """テーブルを作成する（初回のみ）"""
    Base.metadata.create_all(engine)
    print("✅ テーブル作成完了")

def save_properties(properties: list[dict]):
    """物件リストをDBに保存する"""
    session = Session()
    saved_count = 0

    try:
        for prop in properties:
            # 同じURLが既に存在する場合はスキップ（重複防止）
            exists = session.query(Property).filter_by(url=prop["url"]).first()
            if exists:
                continue

            record = Property(**prop)
            session.add(record)
            saved_count += 1

        session.commit()
        print(f"✅ {saved_count}件 保存しました")

    except Exception as e:
        session.rollback()
        print(f"❌ DB保存エラー: {e}")
    finally:
        session.close()

def export_to_csv():
    """DBのデータをCSVファイルに出力する"""
    session = Session()

    try:
        properties = session.query(Property).all()

        # ファイル名に日時を付ける
        filename = f"properties_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

        with open(filename, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)

            # ヘッダー行
            writer.writerow([
                "ID", "情報元", "物件名", "価格(万円)",
                "住所", "アクセス", "面積(㎡)",
                "間取り", "築年数", "URL", "取得日時"
            ])

            # データ行
            for p in properties:
                writer.writerow([
                    p.id, p.source, p.title, p.price,
                    p.address, p.access, p.area,
                    p.floor_plan, p.age, p.url, p.scraped_at
                ])

        print(f"✅ CSV出力完了: {filename}（{len(properties)}件）")

    except Exception as e:
        print(f"❌ CSV出力エラー: {e}")
    finally:
        session.close()