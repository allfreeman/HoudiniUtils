# my-toolkit (HoudiniUtils)

個人用ツールと技術ノウハウをまとめる道具箱（my-toolkit）リポジトリです。

## ディレクトリ構成

```text
.
├── AGENTS.md                       # AIエージェント向けの作業ルール
├── README.md                       # リポジトリ全体の目次・構成の説明
├── tools/                          # 個人用スクリプト・ツール集
│   ├── houdini_gdrive_upload/      # Houdini から Google Drive へファイルをアップロードするツール
│   ├── stock_screen/               # 銘柄スクリーニングツール（準備中）
│   └── utils/                      # 汎用ユーティリティ置き場
├── notes/                          # 技術ノウハウ・手順メモ
│   ├── houdini_ue5/                # Houdini / UE5 関連
│   ├── linux_win/                  # Linux / Windows 関連
│   └── ai_prompts/                 # AI プロンプト・活用メモ
└── drafts/                         # 下書き・試作置き場
```

## ツール一覧 (`tools/`)

| ツール名 | 概要 | ドキュメント |
| --- | --- | --- |
| `houdini_gdrive_upload` | Houdini ノードのパラメータで指定したファイルを Google Drive へアップロードするスクリプト | [README.md](tools/houdini_gdrive_upload/README.md) |
| `stock_screen` | 銘柄スクリーニング用ツール（今後追加予定） | [README.md](tools/stock_screen/README.md) |
| `utils` | 汎用ユーティリティスクリプト置き場 | — |

## ノウハウ・メモ (`notes/`)

- `notes/houdini_ue5/`: Houdini / Unreal Engine 5 関連のノウハウ・手順メモ
- `notes/linux_win/`: Linux / Windows の設定・運用メモ
- `notes/ai_prompts/`: AI プロンプトや活用ノウハウ

## 運用ルール

ツール・メモの追加ルールや秘密情報の取り扱いについては [AGENTS.md](AGENTS.md) を参照してください。
