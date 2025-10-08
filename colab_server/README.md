# Colab Server

Google Colab上でLLM APIサーバーを起動するためのPythonスクリプト集です。

## ファイル構成

- `install_dependencies.py` - 必要なライブラリのインストール
- `install_cloudflared.py` - Cloudflare Tunnelのインストール
- `server.py` - メインのAPIサーバー

## Google Colabでの使用方法

### 1. セル1: 依存関係のインストール

```python
!pip install -q transformers accelerate torch fastapi uvicorn nest-asyncio
```

### 2. セル2: Cloudflare Tunnelのインストール

```python
!wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
!chmod +x cloudflared-linux-amd64
!mv cloudflared-linux-amd64 /usr/local/bin/cloudflared
```

### 3. セル3: サーバーの起動

GitHubからこのリポジトリをクローンして実行:

```python
!git clone https://github.com/yourusername/llm-chat-app.git
%cd llm-chat-app/colab_server
!python server.py
```

または、直接コードをコピー＆ペーストして実行することもできます。

## カスタマイズ

### モデルの変更

`server.py` の `load_model()` 関数内の `model_name` を変更:

```python
# より性能重視（メモリ使用量大）
model_name = "microsoft/Phi-3-mini-4k-instruct"  # 3.8B

# 超軽量
model_name = "microsoft/phi-2"  # 2.7B
```

### ポート番号の変更

`server.py` の `PORT` 変数を変更:

```python
PORT = 8080  # デフォルトは8000
```

## トラブルシューティング

詳細は親ディレクトリの `COLAB_SETUP.md` を参照してください。
