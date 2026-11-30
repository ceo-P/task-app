# SPA Task App

React + Flask(gunicorn) + MySQL で構成された、タスク管理用のシンプルな SPA です。
タスクの登録、一覧表示、ステータス変更、削除ができます。

## 構成

```text
.
├── backend/              # Flask API
│   ├── buildspec.yml     # Codepipeline用ファイル
│   ├── app.py            # API エンドポイント
│   ├── db.py             # MySQL 接続プールとテーブル初期化
│   ├── requirements.txt  # Python 依存関係
│   └── Dockerfile
├── frontend/             # React + Vite アプリ
│   ├── buildspec.yml     # Codepipeline用ファイル
│   ├── src/App.jsx       # タスク画面と API 呼び出し
│   ├── package.json      # npm scripts / 依存関係
│   └── Dockerfile
├── docker-compose.yml    # frontend / backend / db の起動設定
├── .env                  # MySQL 接続設定
└── README.md
```

## 主な機能

- タスク一覧の表示
- タスク一覧のフィルター表示
- タスクの追加
- タスクステータスの変更
- タスクの削除
- MySQL へのタスク保存

ステータスは以下の 3 種類です。

- `undone`
- `in_progress`
- `done`

ステータス変更ボタンを押すと、`undone` → `in_progress` → `done` → `undone` の順に切り替わります。

タスクテーブルの上にあるFilter機能では、各状態に応じて一覧をフィルターすることが出来ます。フィルターしたいStatusボタンを押下することで表がフィルターされます。

## 使用技術

- Frontend: React, Vite
- Backend: Flask, flask-cors
- Database: MySQL 8.0
- Container: Docker, Docker Compose

## 環境変数

ルートディレクトリの `.env` に MySQL 用の環境変数を設定します。
`.env` は Git 管理していないため、リポジトリを clone した後に各自で作成してください。

```env
MYSQL_ROOT_PASSWORD=your_root_password
MYSQL_DATABASE=your_database_name
MYSQL_USER=your_user
MYSQL_PASSWORD=your_password
VITE_API_URL=http://localhost:5000
```

`.env` は認証情報を含むため、公開リポジトリにコミットしないでください。

## Docker Compose で起動（開発時ローカル起動）

ルートディレクトリで以下を実行します。

```bash
docker compose --env-file .env up --build
```

起動後、ブラウザで以下にアクセスします。

```text
http://localhost:5173
```

各サービスのポートは以下です。

- Frontend: `5173`
- Backend API: `5000`
- Database: Docker Compose 内の `db` サービス

停止する場合は以下を実行します。

```bash
docker compose down
```

データベースのボリュームも削除する場合は以下を実行します。

```bash
docker compose down -v
```

## API

Backend は `http://localhost:5000` で起動します。

### POST `?api/login`

usernameとpasswordをもとにログインを行います。

レスポンス例：

```json
{
  "access_token": xxxxyyyyzzzz
}
```

### POST `api/register`
ユーザー情報の登録を行います。

レスポンス例：

```json
{
  "message": "added user"
}
```

### DELETE `api/usr_delete`
ユーザー情報の削除を行います。

レスポンス例：

```json
{
  "message": "Deleted user info"
}
```

### GET `/api/tasks(?status={任意のstatus})`

登録済みタスクの一覧を取得します。

レスポンス例:

```json
[
  {
    "id": 1,
    "title": "Sample task",
    "status": "undone"
  }
]
```

### POST `/api/tasks`

タスクを追加します。

リクエスト例:

```json
{
  "task": "Sample task",
  "status": "undone"
}
```

レスポンス例:

```json
{
  "message": "added"
}
```

### PUT `/api/tasks/<int:id>`

タスクのステータスを更新します。

リクエスト例:

```json
{
  "status": "done"
}
```

レスポンス例:

```json
{spa/spa-python/frontend/public
  "message": "updated"
}
```

### DELETE `/api/tasks/<int:id>`

タスクを削除します。

リクエスト例:

```json
bodyなし
```

レスポンス例:

```json
{
  "message": "deleted"
}
```

## ローカルで個別起動する場合

Docker Compose を使わずに起動する場合は、MySQL を別途用意し、`backend/db.py` の接続先に合わせた環境変数を設定してください。

Backend:

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## データベース

Backend 起動時に `tasks` テーブルが存在しない場合は自動作成されます。

```sql
CREATE TABLE IF NOT EXISTS tasks (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  status VARCHAR(100) NOT NULL
);
```

## 開発用コマンド

Frontend:

```bash
cd frontend
npm run dev
npm run build
npm run lint
npm run preview
```

Backend:

```bash
cd backend
python app.py
```

MySQL:

```bash
docker compose exec db mysql -u root -p
```
```sql
SHOW DATABASES;
USE TABLES;
SELECT * FROM tasks;
```

## 備考

この README は 一部Codex を用いて作成しました。
