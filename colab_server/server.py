#!/usr/bin/env python3
"""
LLM APIサーバー
Google Colabで実行してください
"""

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
import nest_asyncio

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
class Message(BaseModel):
    role: str
    content: str

class GenerateRequest(BaseModel):
    messages: list[Message]  # 会話履歴全体を受け取る
    max_length: int = 256

# グローバル変数でモデルとトークナイザーを保持
tokenizer = None
model = None

def load_model():
    """モデルをロード"""
    global tokenizer, model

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
    return model_name

# モデルをロード
MODEL_NAME = load_model()

@app.get("/")
async def root():
    return {"message": "LLM API Server is running!", "model": MODEL_NAME}

@app.post("/generate")
async def generate(request: GenerateRequest):
    try:
        # 会話履歴をチャット形式に変換
        conversation = [
            {"role": msg.role, "content": msg.content}
            for msg in request.messages
        ]

        # テンプレートを適用
        text = tokenizer.apply_chat_template(
            conversation,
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

        # デコード（入力部分をスキップして新しい生成部分のみ取得）
        generated_ids = outputs[0][inputs['input_ids'].shape[1]:]
        response = tokenizer.decode(generated_ids, skip_special_tokens=True).strip()

        return {"generated_text": response, "model": MODEL_NAME}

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

def start_server():
    """サーバーを起動"""
    # トンネルをバックグラウンドで起動
    tunnel_thread = threading.Thread(target=start_cloudflare_tunnel, daemon=True)
    tunnel_thread.start()

    # トンネルの起動を待つ
    time.sleep(5)

    # サーバーをバックグラウンドで起動
    nest_asyncio.apply()

    config = uvicorn.Config(app, host="0.0.0.0", port=PORT)
    server = uvicorn.Server(config)

    server_thread = threading.Thread(target=server.run, daemon=True)
    server_thread.start()

    print(f"✅ APIサーバーが起動しました (Port: {PORT})")
    print("Cloudflare TunnelのURLが表示されるまでお待ちください...")

    # サーバーを維持
    while True:
        time.sleep(1)

if __name__ == "__main__":
    start_server()
