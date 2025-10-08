#!/usr/bin/env python3
"""
必要なライブラリのインストール
Google Colabの最初のセルで実行してください
"""

import subprocess

def install_dependencies():
    """必要なライブラリをインストール"""
    print("必要なライブラリをインストール中...")
    subprocess.run([
        "pip", "install", "-q",
        "transformers", "accelerate", "torch", "fastapi", "uvicorn", "nest-asyncio"
    ])
    print("✅ インストール完了")

if __name__ == "__main__":
    install_dependencies()
