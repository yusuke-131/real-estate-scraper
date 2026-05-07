from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Property(Base):
    """物件情報テーブル"""
    __tablename__ = "properties"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    source      = Column(String(50))   # 情報元（suumo / homes）
    title       = Column(String(255))  # 物件名
    price       = Column(Float)        # 価格（万円）
    address     = Column(String(255))  # 住所
    access      = Column(String(255))  # 最寄り駅・徒歩
    area        = Column(Float)        # 面積（㎡）
    floor_plan  = Column(String(50))   # 間取り（1K, 2LDKなど）
    age         = Column(Integer)      # 築年数
    url         = Column(Text)         # 物件URL
    scraped_at  = Column(DateTime, default=datetime.now)  # 取得日時