# firebase_util.py
import os
import json
import firebase_admin
from firebase_admin import credentials, db

_initialized = False

def init_firebase():
    global _initialized
    if _initialized:
        return
    # 从环境变量读取 JSON 字符串（在 Render 中把服务账号放在一个 env var，例如 FIREBASE_CREDENTIALS）
    creds_json = os.environ.get("FIREBASE_CREDENTIALS")
    database_url = os.environ.get("FIREBASE_DB_URL")
    if not creds_json or not database_url:
        raise RuntimeError("请在环境变量中设置 FIREBASE_CREDENTIALS 和 FIREBASE_DB_URL")
    # creds_json 可能是 JSON 字符串；把它转成 dict 再用证书初始化
    creds_dict = json.loads(creds_json)
    cred = credentials.Certificate(creds_dict)
    firebase_admin.initialize_app(cred, {
        'databaseURL': database_url
    })
    _initialized = True

def get_db_root():
    init_firebase()
    return db.reference('/')
