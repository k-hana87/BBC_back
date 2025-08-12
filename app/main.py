# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from . import database
from .api import router as api_router

# .env 読み込み
load_dotenv()

# FastAPIアプリ作成
app = FastAPI(
    title="Coaching API",
    description="コーチ・ロケーション・予約管理API",
    version="1.0.0"
)

# CORS設定（必要に応じて許可するオリジンを追加）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 本番では特定のドメインに制限
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB初期化（セッション作成）
# database.Base.metadata.create_all(bind=database.engine)

# ルーター登録
app.include_router(api_router)

# 起動時イベント
@app.on_event("startup")
def startup_event():
    print("🚀 APIサーバー起動")

# 終了時イベント
@app.on_event("shutdown")
def shutdown_event():
    print("🛑 APIサーバー終了")


# 動作確認用ルート
@app.get("/")
def read_root():
    return {"message": "Coaching API is running!"}



