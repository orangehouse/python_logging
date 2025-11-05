# -*- coding: utf-8 -*-
"""
Sample2.py - ハンドラーを使用したログ設定のサンプル

StreamHandler（コンソール出力）とFileHandler（ファイル出力）の両方を使用し、
カスタムフォーマットでログを出力する例です。
プロセスIDなども記録されます。
"""

import logging

# ログのフォーマット設定
log_format = '%(asctime)s,%(filename)s,%(funcName)s,%(process)d,%(levelname)s,%(message)s'
date_format = '%Y-%m-%d %H:%M:%S'

# ログファイル名の設定
# タイムスタンプを使用する場合は以下のコードを有効化
# import datetime
# logFileName = "{0:%Y%m%d%H%M%S}.log".format(datetime.datetime.now())
logFileName = "Sample.log"

# ロガーの作成と設定
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# フォーマッターの作成
handler_format = logging.Formatter(
    fmt=log_format,
    datefmt=date_format
)

# StreamHandler（コンソール出力）の設定
stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.DEBUG)
stream_handler.setFormatter(handler_format)

# FileHandler（ファイル出力）の設定
file_handler = logging.FileHandler(logFileName)
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(handler_format)

# ハンドラーをロガーに追加
logger.addHandler(stream_handler)
logger.addHandler(file_handler)

def sub():
    """サブ関数の例"""
    logger.debug("Hello world!")


if __name__ == "__main__":
    logger.info("Started")
    sub()
    logger.info("Finished")
