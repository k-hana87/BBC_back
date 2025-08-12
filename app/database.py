from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from dotenv import load_dotenv
import os
import urllib.parse

# .envファイルから環境変数を読み込む
load_dotenv()

# .envファイルからデータベース接続情報を取得
DATABASE_HOST= os.getenv("DATABASE_HOST")
DATABASE_PORT= os.getenv("DATABASE_PORT", "3306")
DATABASE_NAME= os.getenv("DATABASE_NAME")
DATABASE_USERNAME= os.getenv("DATABASE_USERNAME")
DATABASE_PASSWORD= os.getenv("DATABASE_PASSWORD")

# .pemファイル名を指定
ssl_cert = "DigiCertGlobalRootCA.crt (1).pem"

# SSL接続用のパラメータをURLに追加
query = urllib.parse.urlencode({ "ssl_ca": ssl_cert })

# MySQL接続URLを構築
DATABASE_URL = f"mysql+pymysql://{DATABASE_USERNAME}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}?{query}"

# SQLAlchemyのエンジンとセッションを作成
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# モデル定義で継承するベースクラス
Base = declarative_base()

#DBのテスト用
def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
