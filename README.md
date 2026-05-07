# 不動産スクレイピングツール

## 概要
SUUMOから賃貸物件情報を自動収集し、PostgreSQLに保存するツールです。

## 使用技術
- Python 3.x
- BeautifulSoup4
- SQLAlchemy
- PostgreSQL
- schedule

## 機能
- 複数ページ対応（最大300件/回）
- 重複排除
- 6時間ごとの自動実行
- CSV出力対応

## セットアップ

### 1. ライブラリインストール
pip install -r requirements.txt

### 2. .envファイルを作成
DB_HOST=localhost
DB_PORT=5432
DB_NAME=real_estate
DB_USER=postgres
DB_PASSWORD=your_password

### 3. 実行
python main.py

## 取得データ
| 項目 | 内容 |
|------|------|
| 物件名 | マンション・アパート名 |
| 賃料 | 万円単位 |
| 住所 | 都道府県・市区町村 |
| アクセス | 最寄り駅・徒歩分数 |
| 間取り | 1K・2LDKなど |
| 面積 | ㎡単位 |
| 築年数 | 年単位 |