# APIクライアント

変更箇所と回帰確認は[機能一覧と設計](FEATURES.md)から探す。機能の追加・移動時は既存IDを維持し、該当行と参照先を更新する。

- `narou_api/__init__.py` のリクエスト構築と応答処理を区別する。オプション省略・エラー応答は通信を差し替えて検証する。
- `tests/test_narou_api.py` は外部APIに接続する。通信が許可された場合に `python3 -m pytest tests/test_narou_api.py` を実行し、外部障害と実装の失敗を切り分ける。
