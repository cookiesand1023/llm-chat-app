#!/usr/bin/env python3
"""
Cloudflare Tunnelのインストール
Google Colabで実行してください
"""

import subprocess
import os

def install_cloudflared():
    """Cloudflare Tunnelをインストール"""
    print("Cloudflare Tunnelをインストール中...")

    # ダウンロード
    subprocess.run([
        "wget", "-q",
        "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64"
    ])

    # 実行権限を付与
    subprocess.run(["chmod", "+x", "cloudflared-linux-amd64"])

    # /usr/local/binに移動
    subprocess.run(["mv", "cloudflared-linux-amd64", "/usr/local/bin/cloudflared"])

    print("✅ Cloudflare Tunnelのインストール完了")

if __name__ == "__main__":
    install_cloudflared()
