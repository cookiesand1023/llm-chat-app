# Google Colab セットアップガイド

このドキュメントでは、Google Colab上でLLM APIサーバーを構築する手順を説明します。

## 必要なもの

- Googleアカウント

## セットアップ手順

### 1. Google Colabでノートブックを作成

1. https://colab.research.google.com/ にアクセス
2. 「ファイル」→「ノートブックを新規作成」

### 2. GPUランタイムを有効化

1. 「ランタイム」→「ランタイムのタイプを変更」
2. 「ハードウェアアクセラレータ」を **T4 GPU** に設定
3. 「保存」をクリック

### 3. 必要なライブラリをインストール

以下のコードを最初のセルに貼り付けて実行：

```python
# 必要なライブラリのインストール
!pip install -q transformers accelerate torch fastapi uvicorn
```

### 4. Cloudflare Tunnelをインストール

新しいセルに以下のコードを貼り付けて実行：

```python
# Cloudflare Tunnelのインストール
!wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
!chmod +x cloudflared-linux-amd64
!mv cloudflared-linux-amd64 /usr/local/bin/cloudflared
```

### 5. モデルとAPIサーバーのコード

新しいセルに以下のコードを貼り付けて実行：

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import uvicorn
import threading
import subprocess
import time
import re

# FastAPIアプリケーション
app = FastAPI()

# CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# リクエストボディの型定義
class GenerateRequest(BaseModel):
    prompt: str
    max_length: int = 256

# グローバル変数でモデルとトークナイザーを保持
tokenizer = None
model = None

print("モデルをロード中...")

# 軽量モデル Qwen2.5-1.5B-Instruct を使用
model_name = "Qwen/Qwen2.5-1.5B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16,
    device_map="auto",
)

print(f"モデル {model_name} のロードが完了しました！")

@app.get("/")
async def root():
    return {"message": "LLM API Server is running!", "model": model_name}

@app.post("/generate")
async def generate(request: GenerateRequest):
    try:
        # チャット形式のプロンプトを作成
        messages = [
            {"role": "user", "content": request.prompt}
        ]

        # テンプレートを適用
        text = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )

        # トークナイズ
        inputs = tokenizer(text, return_tensors="pt").to(model.device)

        # 生成
        outputs = model.generate(
            **inputs,
            max_new_tokens=request.max_length,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
        )

        # デコード
        generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)

        # アシスタントの返答部分のみを抽出
        # (プロンプト部分を除去)
        response_start = generated_text.find("assistant\n")
        if response_start != -1:
            response = generated_text[response_start + len("assistant\n"):].strip()
        else:
            response = generated_text[len(text):].strip()

        return {"generated_text": response, "model": model_name}

    except Exception as e:
        return {"error": str(e), "generated_text": "エラーが発生しました"}

# ポート番号
PORT = 8000

# Cloudflare Tunnelを別スレッドで起動
def start_cloudflare_tunnel():
    global tunnel_url
    tunnel_url = None

    process = subprocess.Popen(
        ["cloudflared", "tunnel", "--url", f"http://localhost:{PORT}"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True
    )

    # ログからURLを抽出
    for line in process.stdout:
        print(line.strip())
        if "trycloudflare.com" in line or "https://" in line:
            match = re.search(r'https://[^\s]+\.trycloudflare\.com', line)
            if match:
                tunnel_url = match.group(0)
                print(f"\n🚀 Public URL: {tunnel_url}")
                print(f"このURLをNext.jsアプリの「Colab APIサーバーURL」に入力してください\n")

# トンネルをバックグラウンドで起動
tunnel_thread = threading.Thread(target=start_cloudflare_tunnel, daemon=True)
tunnel_thread.start()

# トンネルの起動を待つ
time.sleep(5)

# サーバーをバックグラウンドで起動
import nest_asyncio
nest_asyncio.apply()

config = uvicorn.Config(app, host="0.0.0.0", port=PORT)
server = uvicorn.Server(config)

server_thread = threading.Thread(target=server.run, daemon=True)
server_thread.start()

print(f"✅ APIサーバーが起動しました (Port: {PORT})")
print("Cloudflare TunnelのURLが表示されるまでお待ちください...")
```

### 6. サーバーを起動

1. セルを実行すると、モデルのダウンロードと読み込みが開始されます（初回は数分かかります）
2. Cloudflare Tunnelが起動し、`🚀 Public URL: https://xxxx.trycloudflare.com` のようなURLが表示されます
3. このURLをコピーしてください

### 7. Next.jsアプリから接続

1. Next.jsアプリを起動: `cd llm-chat-app && npm run dev`
2. ブラウザで http://localhost:3000 を開く
3. 「Colab APIサーバーURL」にコピーしたCloudflare Tunnel URLを貼り付け
4. メッセージを入力してチャット開始！

## 注意事項

### Cloudflare Tunnelの特徴
- **認証不要**: アカウント登録やトークン設定が不要
- **無料**: 完全に無料で使用可能
- **一時的なURL**: セッションごとに異なるURLが生成されます
- **自動再接続**: ネットワーク切断時に自動で再接続

### Colabの制限
- **無料版の制限**: 連続使用は最大12時間、90分間操作がないとセッション切断
- **GPU割り当て**: 無料版では使用量に制限あり
- セッションが切れたら、再度セルを実行してサーバーを起動する必要があります

### トラブルシューティング

#### モデルのダウンロードが遅い場合
初回はモデルファイル（約3GB）をダウンロードするため時間がかかります。2回目以降はキャッシュが使われるため高速になります。

#### メモリエラーが発生する場合
より軽量なモデルに変更：
```python
model_name = "microsoft/phi-2"  # より軽量（2.7B）
```

#### Cloudflare TunnelのURLが表示されない
- 数秒待ってから出力を確認してください
- ログに `trycloudflare.com` を含むURLが表示されます
- 表示されない場合は、セルを再実行してください

#### 接続エラーが発生する場合
- Cloudflare TunnelのURLが正しくコピーされているか確認
- URLの最後にスラッシュ（/）が付いていないことを確認
- Colabのセッションがアクティブであることを確認

## 推奨モデル

### Qwen2.5-1.5B-Instruct（デフォルト）
- サイズ: 1.5B パラメータ
- 特徴: 軽量で高速、日本語対応
- メモリ: 約3GB

### 他の選択肢

```python
# より性能重視（メモリ使用量大）
model_name = "microsoft/Phi-3-mini-4k-instruct"  # 3.8B

# 超軽量
model_name = "microsoft/phi-2"  # 2.7B
```

## まとめ

1. Colab上でコードを実行
2. 表示されたCloudflare Tunnel URLをコピー
3. Next.jsアプリに貼り付け
4. チャット開始！

問題が発生した場合は、ランタイムを再起動して最初からやり直してください。
