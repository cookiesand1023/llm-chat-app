# ローカルLLMチャットアプリ

Google Colab上で動作する軽量LLMと通信できるチャットアプリケーションです。

## 特徴

- 🚀 Next.js + TypeScript + Tailwind CSSで構築
- 🤖 Google Colab上のLLMと通信
- 💬 シンプルなチャットインターフェース
- 🌙 ダークモード対応
- 📱 レスポンシブデザイン

## セットアップ

### 1. 依存関係のインストール

```bash
cd llm-chat-app
npm install
```

### 2. 開発サーバーの起動

```bash
npm run dev
```

ブラウザで http://localhost:3000 を開きます。

### 3. Google Colabのセットアップ

[COLAB_SETUP.md](./COLAB_SETUP.md) を参照して、Colab上でLLM APIサーバーをセットアップしてください。

## 使い方

1. Colab上でAPIサーバーを起動し、Cloudflare Tunnel URLを取得
2. Next.jsアプリの「Colab APIサーバーURL」にURLを入力
3. メッセージを入力してEnterキーまたは「送信」ボタンをクリック

## 技術スタック

- **フロントエンド**: Next.js 15, React, TypeScript
- **スタイリング**: Tailwind CSS
- **バックエンド**: Google Colab (Python + FastAPI)
- **LLM**: Qwen2.5-1.5B-Instruct
- **トンネリング**: Cloudflare Tunnel

## プロジェクト構成

```
llm-chat-app/
├── app/
│   ├── page.tsx          # メインチャットUI
│   ├── layout.tsx        # レイアウト
│   └── globals.css       # グローバルスタイル
├── COLAB_SETUP.md        # Colabセットアップガイド
└── README.md             # このファイル
```

## API仕様

### POST /generate

リクエスト:
```json
{
  "prompt": "こんにちは",
  "max_length": 512
}
```

レスポンス:
```json
{
  "generated_text": "こんにちは！何かお手伝いできることはありますか？",
  "model": "Qwen/Qwen2.5-1.5B-Instruct"
}
```

## トラブルシューティング

### 接続エラーが発生する
- Colab上のサーバーが起動しているか確認
- Cloudflare Tunnel URLが正しく入力されているか確認
- Colabのセッションがタイムアウトしていないか確認

### 応答が遅い
- Colabの無料版ではGPUの性能に制限があります
- より軽量なモデルに変更することを検討してください

## ライセンス

MIT
