# 作品情報APIの機能と設計

## 機能から調べる

不具合の報告には、表のID、操作前の状態、期待した結果、実際の結果を添える。関連テストは調査の出発点。記載だけでは動作確認済みを意味しない。

| ID | 操作・症状 | 入口・関連実装 | 判断箇所・確認する条件 | 関連テスト・確認方法 |
| --- | --- | --- | --- | --- |
| API-001 | 作品・ユーザーの取得 | [__init__.py](narou_api/__init__.py) | get と get_user の条件、タイムアウト | [通信なし](tests/test_offline.py) ・ [実API](tests/test_narou_api.py) |
| API-002 | ランキング取得 | [__init__.py](narou_api/__init__.py) | get_rank と get_rankin の使い分け | [通信なし](tests/test_offline.py) ・ [実API](tests/test_narou_api.py) |

## 設計と変更の影響

- 公開関数は narou_api パッケージに集約され、exec_get が通信を担う。外部通信のテストは許可範囲を確認し、異常応答は固定データで再現する。

## 関連資料

[README.md](README.md) ・ [AGENTS.md](AGENTS.md)
