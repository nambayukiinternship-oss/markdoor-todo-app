# Todo App

## 概要

FastAPIを用いて作成したTODO管理アプリケーションです。

タスクの作成、一覧表示、更新、削除、完了状態の切り替えなどの基本機能を実装しています。
バックエンドの設計・実装を重視し、SQLiteを用いたデータ永続化を行いました。

---

## 使用技術

### バックエンド
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn

### フロントエンド
- HTML
- CSS
- JavaScript

---

## 実装済み機能

- タスク作成
- タスク一覧取得
- タスク更新
- タスク削除
- 完了／未完了切り替え
- 完了済み／未完了フィルタリング
- SQLiteによるデータ保存
- タイトル空欄時のバリデーション
- 削除確認ダイアログ

---

## ディレクトリ構成

```text
markdoor-todo-app/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── crud.py
├── frontend/
│   └── index.html
├── requirements.txt
├── todo.db
└── README.md

## セットアップ手順

### 1. リポジトリを取得

```bash
git clone <リポジトリURL>
cd markdoor-todo-app
```

ZIPファイルで受け取った場合は、展開後にプロジェクトフォルダへ移動してください。

### 2. 仮想環境を作成

```bash
python -m venv .venv
```

### 3. 仮想環境を有効化

#### Windows PowerShell

```bash
.venv\Scripts\activate
```

PowerShellで実行ポリシーのエラーが出る場合は、以下を実行してから再度有効化してください。

```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.venv\Scripts\activate
```

### 4. 必要なライブラリをインストール

```bash
pip install -r requirements.txt
```

---

## 起動方法

以下のコマンドでFastAPIサーバーを起動します。

```bash
uvicorn backend.main:app --reload
```

起動後、以下にアクセスすると起動確認できます。

```text
http://127.0.0.1:8000
```

APIドキュメントは以下から確認できます。

```text
http://127.0.0.1:8000/docs
```

---

## フロントエンドの起動方法

`frontend/index.html` をブラウザで開いてください。

FastAPIサーバーを起動した状態で操作することで、タスクの追加・表示・編集・削除などを行えます。

---

## API一覧

| メソッド | エンドポイント | 内容 |
|---|---|---|
| GET | / | 起動確認 |
| POST | /tasks | タスク作成 |
| GET | /tasks | タスク一覧取得 |
| PUT | /tasks/{task_id} | タスク更新 |
| PATCH | /tasks/{task_id}/toggle | 完了状態切り替え |
| DELETE | /tasks/{task_id} | タスク削除 |

---

## API使用例

### タスク作成

```json
{
  "title": "買い物",
  "description": "牛乳を買う"
}
```

### タスク更新

```json
{
  "title": "買い物を更新",
  "description": "牛乳と卵を買う",
  "completed": true
}
```

---

## 工夫した点

- FastAPIとSQLAlchemyを用いてバックエンドを構成しました。
- `database.py`、`models.py`、`schemas.py`、`crud.py` に処理を分割し、保守しやすい構成にしました。
- SQLiteを利用し、タスクデータを永続化できるようにしました。
- 完了済み／未完了のフィルタリング機能を実装しました。
- タイトルが空欄の場合に登録できないよう、バリデーションを追加しました。
- フロントエンドからAPIを呼び出し、ブラウザ上でタスク操作ができるようにしました。
- 削除時には確認ダイアログを表示し、誤操作を防ぐようにしました。

---

## 今後追加したい機能

- Reactを用いたフロントエンド改善
- Docker対応
- テストコードの追加
- タスク期限の設定
- ユーザー認証機能
- タスクのインポート／エクスポート機能