# Python ログサンプル集

このリポジトリは、Pythonの標準ライブラリ`logging`を使用したログ取得のサンプルコードを提供しています。

## 概要

3種類のサンプルファイルを通じて、基本的なログ設定から高度な設定まで、段階的に学習できます。

## ファイル構成

```
.
├── Sample.py      # 基本的なログ設定のサンプル
├── Sample2.py     # ハンドラーを使用したログ設定のサンプル
├── Sample3.py     # 複数モジュール間でログを共有するサンプル
├── MyFunc.py      # Sample3.pyから呼び出される関数モジュール
└── README.md      # このファイル
```

## サンプル詳細

### Sample.py - 基本的なログ設定

最もシンプルな例です。`logging.basicConfig()`を使用してログを設定します。

#### 特徴
- `logging.basicConfig()`による簡単な設定
- ファイルへのログ出力のみ
- 全てのログレベル（DEBUG、INFO、WARNING、ERROR、CRITICAL）の使用例

#### 実行方法
```bash
python Sample.py
```

#### 出力先
- ファイル: `Sample.log`

#### ログフォーマット
```
時刻,ログレベル,関数名,メッセージ
```

#### 出力例
```
2025/11/05 10:30:00,INFO,<module>,Started
2025/11/05 10:30:00,DEBUG,main,debug
2025/11/05 10:30:00,INFO,main,info
2025/11/05 10:30:00,WARNING,main,warning
2025/11/05 10:30:00,ERROR,main,error
2025/11/05 10:30:00,CRITICAL,main,critical
2025/11/05 10:30:00,INFO,<module>,Finished
```

---

### Sample2.py - ハンドラーを使用したログ設定

StreamHandler（コンソール出力）とFileHandler（ファイル出力）の両方を使用する例です。

#### 特徴
- StreamHandlerによるコンソール出力
- FileHandlerによるファイル出力
- カスタムフォーマッターの使用
- プロセスIDも記録

#### 実行方法
```bash
python Sample2.py
```

#### 出力先
- コンソール: 標準出力
- ファイル: `Sample.log`

#### ログフォーマット
```
時刻,ファイル名,関数名,プロセスID,ログレベル,メッセージ
```

#### 出力例
```
2025-11-05 10:30:00,Sample2.py,<module>,12345,INFO,Started
2025-11-05 10:30:00,Sample2.py,sub,12345,DEBUG,Hello world!
2025-11-05 10:30:00,Sample2.py,<module>,12345,INFO,Finished
```

---

### Sample3.py + MyFunc.py - 複数モジュール間でログを共有

名前付きloggerを使用して、複数のモジュール間でログ設定を共有する高度な例です。

#### 特徴
- 名前付きlogger（"LOG"）による設定共有
- StreamHandlerとFileHandlerで異なるログレベルを設定
  - StreamHandler: ERRORレベル以上のみコンソール出力
  - FileHandler: DEBUGレベルから全て記録
- 詳細な情報を記録（行番号、プロセスID、スレッドID）
- CSVヘッダー付きログファイル
- モジュール間でのログ共有の実例

#### 実行方法
```bash
python Sample3.py
```

#### 出力先
- コンソール: ERRORレベル以上のみ
- ファイル: `Sample.log`（全てのログレベル）

#### ログフォーマット
```
時刻,ファイル名,関数名,行番号,プロセスID,スレッドID,ログレベル,メッセージ
```

#### 出力例
```
Time,FileName,FunctionName,LineNumber,ProcessID,ThreadID,LogLevel,Message
2025-11-05 10:30:00,Sample3.py,main,61,12345,67890,INFO,MAIN_Started
2025-11-05 10:30:00,MyFunc.py,MyFunc,27,12345,67890,INFO,Started
2025-11-05 10:30:00,MyFunc.py,MyFunc,29,12345,67890,INFO,Finished
2025-11-05 10:30:00,Sample3.py,main,63,12345,67890,INFO,MAIN_Finished
```

#### モジュール間のログ共有の仕組み
1. `Sample3.py`で名前付きlogger（"LOG"）を設定
2. `MyFunc.py`でも同じ名前（"LOG"）のloggerを取得
3. 同じ名前のloggerは同じインスタンスを参照するため、設定が共有される
4. `MyFunc.py`内のログも`Sample3.py`で設定したハンドラーに出力される

---

## ログレベルについて

Pythonのloggingモジュールは、以下の5つのログレベルを提供しています（数値が小さいほど詳細）：

| レベル | 数値 | 用途 |
|--------|------|------|
| DEBUG | 10 | 詳細な情報（デバッグ時のみ） |
| INFO | 20 | 一般的な情報メッセージ |
| WARNING | 30 | 警告メッセージ |
| ERROR | 40 | エラーメッセージ |
| CRITICAL | 50 | 致命的なエラー |

ログレベルを設定すると、そのレベル以上のログのみが出力されます。
例: `setLevel(logging.WARNING)`とすると、WARNING、ERROR、CRITICALのみ出力されます。

---

## カスタマイズ方法

### タイムスタンプ付きログファイル名

各サンプルファイルにコメントアウトされたコードがあります。
以下のコメントを外すことで、実行時のタイムスタンプ付きログファイルを生成できます：

```python
import datetime
logFileName = "{0:%Y%m%d%H%M%S}.log".format(datetime.datetime.now())
# logFileName = "Sample.log"  # この行をコメントアウト
```

出力例: `20251105103000.log`

### ログフォーマットのカスタマイズ

`log_format`変数を変更することで、ログの出力形式をカスタマイズできます。

利用可能な主なフォーマット属性：
- `%(asctime)s`: タイムスタンプ
- `%(filename)s`: ファイル名
- `%(funcName)s`: 関数名
- `%(lineno)d`: 行番号
- `%(process)d`: プロセスID
- `%(thread)d`: スレッドID
- `%(levelname)s`: ログレベル
- `%(message)s`: ログメッセージ

詳細は[Python公式ドキュメント](https://docs.python.org/ja/3/library/logging.html#logrecord-attributes)を参照してください。

---

## 使い分けの目安

| サンプル | 使用シーン |
|---------|-----------|
| Sample.py | シンプルなスクリプト、学習用 |
| Sample2.py | コンソールとファイルの両方に出力したい場合 |
| Sample3.py | 複数のモジュールで統一されたログを取りたい場合 |

---

## 要件

- Python 3.x
- 標準ライブラリのみ使用（追加のインストールは不要）

---

## ライセンス

このサンプルコードは自由に使用・改変できます。

---

## 参考資料

- [Python logging モジュール公式ドキュメント](https://docs.python.org/ja/3/library/logging.html)
- [Python Logging HOWTO](https://docs.python.org/ja/3/howto/logging.html)
