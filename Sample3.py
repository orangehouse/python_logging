# -*- coding: utf-8 -*-
"""
Sample3.py - 複数モジュール間でログを共有するサンプル

名前付きloggerを使用して、複数のモジュール間で同じログ設定を共有する例です。
StreamHandlerとFileHandlerで異なるログレベルを設定し、
より詳細な情報（行番号、プロセスID、スレッドID）を記録します。
"""

import logging
import MyFunc

# ロガー名とフォーマット設定
logger_name = "LOG"
log_format = '%(asctime)s,%(filename)s,%(funcName)s,%(lineno)d,%(process)d,%(thread)d,%(levelname)s,%(message)s'
date_format = '%Y-%m-%d %H:%M:%S'
log_title = 'Time,FileName,FunctionName,LineNumber,ProcessID,ThreadID,LogLevel,Message\n'

# ログファイル名の設定
# タイムスタンプを使用する場合は以下のコードを有効化
# import datetime
# logFileName = "{0:%Y%m%d%H%M%S}.log".format(datetime.datetime.now())
logFileName = "Sample.log"

# 名前付きロガーの作成と設定
logger = logging.getLogger(logger_name)
logger.setLevel(logging.DEBUG)

# フォーマッターの作成
handler_format = logging.Formatter(
    fmt=log_format,
    datefmt=date_format
)

# StreamHandler（コンソール出力）の設定 - ERRORレベル以上のみ表示
stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.ERROR)
stream_handler.setFormatter(handler_format)

# FileHandler（ファイル出力）の設定 - DEBUGレベルから全て記録
file_handler = logging.FileHandler(logFileName)
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(handler_format)

# ハンドラーをロガーに追加
logger.addHandler(stream_handler)
logger.addHandler(file_handler)


def main():
    """
    メイン処理

    ログファイルにCSVヘッダーを書き込み、
    MyFunc.MyFunc()を呼び出してログを記録します。
    """
    # ログファイルにCSVヘッダーを書き込む
    with open(logFileName, "w") as f:
        f.write(log_title)

    logger.info("MAIN_Started")
    MyFunc.MyFunc()
    logger.info("MAIN_Finished")


if __name__ == "__main__":
    main()
