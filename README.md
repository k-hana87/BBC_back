# requirements.txtの最低限は、以下のとおり



# バックエンド（FastAPI）構成

このディレクトリには FastAPI を使った API サーバーが含まれています。

## ディレクトリ構成

back/
├── app/
│    ├── main.py  # FastAPIアプリ本体
│    ├── api.py # APIルート（エンドポイント）
│    ├── crud.py # DB操作（Create/Read/Update/Delete）
│    ├── database.py # DBの接続設定
│    ├── models.py # ORM定義、DBテーブル構造（SQLAlchemy）
│    └── schemas.py # Pydanticスキーマ（入力・出力用）
├── .env # DB接続情報などの環境変数
├── requirements.txt # 使用ライブラリの一覧
└── README.md # この説明ファイル