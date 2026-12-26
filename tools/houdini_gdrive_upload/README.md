# houdini_gdrive_upload

Houdini ノードの `Loaded_File` パラメータに指定されたファイルを Google Drive へアップロードするスクリプトです。

## ファイル

- `hou_test.py`: アップロード処理スクリプト

## 前提条件

- Houdini（`hou` モジュールが利用可能な環境）
- 必要な Python パッケージ:
  - `google-auth`
  - `google-api-python-client`
- Google Cloud サービスアカウントの JSON 鍵ファイル（対象 Google Drive フォルダへの書き込み権限付き）

## 環境変数

秘密情報や環境依存の値をコードに含めないため、実行前に以下の環境変数を設定してください。

| 環境変数名 | 説明 |
| --- | --- |
| `GOOGLE_APPLICATION_CREDENTIALS` | サービスアカウント鍵ファイル（`keyfile.json` 等）のパス |
| `GDRIVE_FOLDER_ID` | アップロード先 Google Drive フォルダの ID |

## 使い方

1. 上記の環境変数を設定する。
2. Houdini 上で `Loaded_File` パラメータを持つノードコンテキストから `hou_test.py` を実行、または `upload_loaded_file()` を呼び出す。
