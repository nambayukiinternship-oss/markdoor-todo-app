from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLiteのデータベースファイル名
SQLALCHEMY_DATABASE_URL = "sqlite:///./todo.db"

# SQLite用の設定
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# DB操作用のセッションを作成
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# モデル定義のベースクラス
Base = declarative_base()