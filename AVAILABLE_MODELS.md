# Google Colab で利用可能なLLMモデル一覧

Google Colab（T4 GPU、無料版：VRAM 15GB）で実行可能なオープンソースLLMモデルの比較表です。

## 📊 モデル比較表

| モデル名 | パラメータ数 | VRAM使用量 | 日本語 | 特徴 | 推奨用途 |
|---------|-------------|-----------|--------|------|---------|
| **Qwen2.5-1.5B-Instruct** | 1.5B | 3GB | ⭐⭐⭐ | 軽量・高速・日本語対応良好 | デフォルト推奨 |
| **Qwen2.5-3B-Instruct** | 3B | 6GB | ⭐⭐⭐ | バランス型・日本語強い | 性能重視 |
| **Qwen2.5-7B-Instruct** | 7B | 14GB | ⭐⭐⭐ | 高性能・Function Calling対応 | 最高性能 |
| **Phi-3-mini-4k-instruct** | 3.8B | 8GB | ⭐⭐ | Microsoft製・英語強い | 英語メイン |
| **microsoft/phi-2** | 2.7B | 5GB | ⭐ | 軽量・コーディング得意 | コード生成 |
| **gemma-2-2b-it** | 2B | 4GB | ⭐⭐ | Google製・高効率 | 軽量で高品質 |
| **TinyLlama-1.1B-Chat** | 1.1B | 2.5GB | ⭐ | 超軽量・高速 | 最軽量 |
| **Llama-3.2-3B-Instruct** | 3B | 6GB | ⭐⭐ | Meta製・最新 | バランス型 |

## 📝 詳細情報

### 1. Qwen2.5-1.5B-Instruct（デフォルト推奨）

```python
model_name = "Qwen/Qwen2.5-1.5B-Instruct"
```

**特徴:**
- Alibaba Cloud製、2024年リリース
- 日本語、英語、中国語を含む29言語対応
- 軽量ながら高品質な応答
- 会話、文章生成、要約が得意

**メモリ使用量:** 約3GB（FP16）

**強み:**
- 日本語の自然な応答
- T4 GPUで快適に動作
- バランスが良い

**弱み:**
- 複雑な推論は限定的
- 知識量は中規模

**ベンチマーク:**
- MMLU: 60.9
- GSM8K: 61.6

---

### 2. Qwen2.5-3B-Instruct（性能重視）

```python
model_name = "Qwen/Qwen2.5-3B-Instruct"
```

**特徴:**
- 1.5Bの2倍のパラメータ
- より深い知識と推論能力
- 日本語対応が非常に良好

**メモリ使用量:** 約6GB（FP16）

**強み:**
- 複雑な質問にも対応
- 文脈理解が向上
- コード生成も改善

**弱み:**
- 1.5Bより遅い（約1.5倍）
- メモリ使用量が増加

**ベンチマーク:**
- MMLU: 70.5
- GSM8K: 75.2

**推奨:** 性能を重視するが、7Bは重すぎる場合

---

### 3. Qwen2.5-7B-Instruct（最高性能）

```python
model_name = "Qwen/Qwen2.5-7B-Instruct"
```

**特徴:**
- Qwenシリーズ最高峰（T4で動作可能な範囲）
- Function Calling対応
- 128K トークンのコンテキスト長

**メモリ使用量:** 約14GB（FP16） ⚠️ T4 GPUギリギリ

**強み:**
- GPT-3.5レベルの性能
- 複雑な推論・分析が可能
- 長文の理解・生成

**弱み:**
- 生成速度が遅い
- メモリがギリギリ（不安定な場合あり）

**ベンチマーク:**
- MMLU: 80.4
- GSM8K: 85.9

**推奨:** 最高品質が必要な場合（メモリに注意）

**4bit量子化版（推奨）:**
```python
from transformers import BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16
)

model = AutoModelForCausalLM.from_pretrained(
    "Qwen/Qwen2.5-7B-Instruct",
    quantization_config=quantization_config,
    device_map="auto"
)
```
メモリ使用量: 約7GB（精度はわずかに低下）

---

### 4. Phi-3-mini-4k-instruct

```python
model_name = "microsoft/Phi-3-mini-4k-instruct"
```

**特徴:**
- Microsoft製、2024年リリース
- 3.8Bパラメータ
- 英語に最適化

**メモリ使用量:** 約8GB（FP16）

**強み:**
- 英語での応答品質が高い
- コーディング支援が得意
- 数学的推論が強い

**弱み:**
- 日本語はQwenに劣る
- コンテキスト長が4K（短め）

**ベンチマーク:**
- MMLU: 69.2
- HumanEval: 59.1（コーディング）

**推奨:** 英語メインまたはコーディング支援

---

### 5. microsoft/phi-2

```python
model_name = "microsoft/phi-2"
```

**特徴:**
- 2.7Bパラメータ
- コーディングとSTEM分野に特化
- 2023年リリース

**メモリ使用量:** 約5GB（FP16）

**強み:**
- コード生成が得意
- 数学・科学の問題解決
- 軽量で高速

**弱み:**
- 会話は不自然な場合あり
- 日本語は弱い
- Instructチューニングなし

**ベンチマーク:**
- HumanEval: 47.0
- GSM8K: 61.3

**推奨:** コード生成・技術的な質問に特化

---

### 6. gemma-2-2b-it

```python
model_name = "google/gemma-2-2b-it"
```

**特徴:**
- Google製、2024年リリース
- Gemini技術ベース
- 効率的なアーキテクチャ

**メモリ使用量:** 約4GB（FP16）

**強み:**
- パラメータあたりの性能が高い
- 安全性フィルタ組み込み
- バランスの良い応答

**弱み:**
- 日本語はQwenより劣る
- 知識量は限定的

**ベンチマーク:**
- MMLU: 56.4
- GSM8K: 65.1

**推奨:** 軽量で品質も求める場合

---

### 7. TinyLlama-1.1B-Chat

```python
model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
```

**特徴:**
- 1.1Bパラメータ
- Llama 2アーキテクチャベース
- 超軽量

**メモリ使用量:** 約2.5GB（FP16）

**強み:**
- 最も軽量・高速
- 簡単な会話には十分
- リソース消費が最小

**弱み:**
- 知識量が少ない
- 複雑な質問は苦手
- 日本語は限定的

**推奨:** 最軽量が必要な場合、シンプルなタスク

---

### 8. Llama-3.2-3B-Instruct

```python
model_name = "meta-llama/Llama-3.2-3B-Instruct"
```

**特徴:**
- Meta製、2024年リリース
- Llama 3シリーズ
- 最新のアーキテクチャ

**メモリ使用量:** 約6GB（FP16）

**強み:**
- 最新技術の恩恵
- バランスの良い性能
- 128K コンテキスト長

**弱み:**
- 日本語はQwenに劣る
- まだ評価が少ない

**推奨:** 最新モデルを試したい場合

---

## 🎯 用途別推奨モデル

### 日本語チャットアプリ（デフォルト）
```python
model_name = "Qwen/Qwen2.5-1.5B-Instruct"
```
- 軽量・高速・日本語対応良好

### 高品質な日本語応答
```python
model_name = "Qwen/Qwen2.5-3B-Instruct"
```
- バランスと品質を両立

### 最高性能（GPT-3.5レベル）
```python
# 4bit量子化推奨
model_name = "Qwen/Qwen2.5-7B-Instruct"
```
- 複雑な推論・長文生成

### 英語メイン・コーディング
```python
model_name = "microsoft/Phi-3-mini-4k-instruct"
```
- 英語とコードに強い

### 超軽量・高速優先
```python
model_name = "google/gemma-2-2b-it"
# または
model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
```

---

## 🔧 モデル変更方法

`COLAB_SETUP.md`のコード内で以下の行を変更：

```python
# この行を変更
model_name = "Qwen/Qwen2.5-1.5B-Instruct"

# 例：3Bモデルに変更
model_name = "Qwen/Qwen2.5-3B-Instruct"
```

---

## ⚠️ メモリ不足時の対処法

### 1. 4bit量子化（7Bモデル用）
```python
from transformers import BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16
)

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=quantization_config,
    device_map="auto"
)
```

### 2. 8bit量子化（3B-7B用）
```python
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    load_in_8bit=True,
    device_map="auto"
)
```

### 3. より軽量なモデルに変更
7B → 3B → 1.5B → 1.1B

---

## 📊 ベンチマーク比較

| モデル | MMLU | GSM8K | HumanEval | 日本語 |
|--------|------|-------|-----------|--------|
| Qwen2.5-7B | 80.4 | 85.9 | 61.8 | ⭐⭐⭐ |
| Qwen2.5-3B | 70.5 | 75.2 | 52.4 | ⭐⭐⭐ |
| Qwen2.5-1.5B | 60.9 | 61.6 | 37.9 | ⭐⭐⭐ |
| Phi-3-mini | 69.2 | 82.5 | 59.1 | ⭐⭐ |
| Gemma-2-2B | 56.4 | 65.1 | 28.9 | ⭐⭐ |
| TinyLlama | 26.5 | 6.5 | 8.1 | ⭐ |

**ベンチマーク説明:**
- **MMLU**: 一般知識（100点満点）
- **GSM8K**: 数学的推論（100点満点）
- **HumanEval**: コード生成（100点満点）

---

## 🚀 実行例

### 基本設定（1.5B - デフォルト）
```python
model_name = "Qwen/Qwen2.5-1.5B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16,
    device_map="auto"
)
```

### 高性能設定（7B - 4bit量子化）
```python
from transformers import BitsAndBytesConfig

model_name = "Qwen/Qwen2.5-7B-Instruct"

quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16
)

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=quantization_config,
    device_map="auto"
)
```

---

## 💡 まとめ

| 目的 | 推奨モデル | 理由 |
|------|-----------|------|
| 初めて使う | Qwen2.5-1.5B | 軽量で安定 |
| 日本語重視 | Qwen2.5-3B | 日本語が自然 |
| 最高品質 | Qwen2.5-7B (4bit) | GPT-3.5レベル |
| 英語・コード | Phi-3-mini | 技術特化 |
| 最軽量 | Gemma-2-2B | 効率的 |

**推奨:** まずはデフォルトの`Qwen2.5-1.5B-Instruct`で試し、必要に応じて3Bや7Bにアップグレード。
