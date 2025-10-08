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
!pip install -q transformers accelerate torch fastapi uvicorn nest-asyncio
```

### 4. Cloudflare Tunnelをインストール

新しいセルに以下のコードを貼り付けて実行：

```python
# Cloudflare Tunnelのインストール
!wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
!chmod +x cloudflared-linux-amd64
!mv cloudflared-linux-amd64 /usr/local/bin/cloudflared
```

### 5. APIサーバーの起動

新しいセルに以下のコードを貼り付けて実行：

```python
# GitHubからリポジトリをクローン（初回のみ）
!git clone https://github.com/yourusername/llm-chat-app.git
%cd llm-chat-app/colab_server

# サーバーを起動
!python server.py
```

または、`colab_server/server.py` の内容を直接コピー＆ペーストして実行することもできます。

詳細なコードは `colab_server/` ディレクトリを参照してください：
- `server.py` - メインのAPIサーバー
- `install_dependencies.py` - 依存関係のインストールスクリプト
- `install_cloudflared.py` - Cloudflare Tunnelのインストールスクリプト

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
