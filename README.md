# Block Breaker

Vue 3 (Frontend) と FastAPI (Backend) で構築されたブロック崩しゲームです。

## ディレクトリ構成

- `backend/`: FastAPI を使用したバックエンド API サーバー
- `frontend/`: Vue 3 + Vite を使用したフロントエンドアプリケーション

## セットアップ & 実行方法

このプロジェクトを実行するには、バックエンドとフロントエンドの両方を起動する必要があります。

### 前提条件

- Node.js (v16以上推奨)
- Python (v3.8以上推奨)

### 1. バックエンド (FastAPI) のセットアップ

ターミナルを開き、`backend` ディレクトリに移動してセットアップを行います。

```bash
cd backend

# 仮想環境の作成 (推奨)
python -m venv venv

# 仮想環境の有効化
# Linux/macOS:
source venv/bin/activate
# Windows:
# .\venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt

# サーバーの起動
uvicorn main:app --reload
```

バックエンドサーバーは `http://localhost:8000` で起動します。
API ドキュメントは `http://localhost:8000/docs` で確認できます。

### 2. フロントエンド (Vue 3) のセットアップ

別のターミナルを開き、`frontend` ディレクトリに移動してセットアップを行います。

```bash
cd frontend

# 依存関係のインストール
npm install

# 開発サーバーの起動
npm run dev
```

フロントエンド開発サーバーは通常 `http://localhost:5173` で起動します。
ブラウザでこの URL にアクセスしてゲームをプレイできます。

## 機能

- ブロック崩しゲームのプレイ
- スコアの記録と表示 (バックエンド連携)
