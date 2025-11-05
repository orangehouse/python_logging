# -*- coding: utf-8 -*-
"""
Sample.py - 基本的なログ設定のサンプル

logging.basicConfig()を使用した最もシンプルなログ設定の例です。
ファイルへのログ出力のみを行います。
"""

import logging

# ログファイル名の設定
# タイムスタンプを使用する場合は以下のコードを有効化
# import datetime
# logFileName = "{0:%Y%m%d%H%M%S}.log".format(datetime.datetime.now())
logFileName = "Sample.log"

# ログの基本設定
logging.basicConfig(
    filename=logFileName,
    format='%(asctime)s,%(levelname)s,%(funcName)s,%(message)s',
    datefmt='%Y/%m/%d %H:%M:%S',
    level=logging.DEBUG
)


def main():
    """各ログレベルの出力例"""
    logging.debug("debug")          # レベル: 10
    logging.info("info")            # レベル: 20
    logging.warning("warning")      # レベル: 30
    logging.error("error")          # レベル: 40
    logging.critical("critical")    # レベル: 50


if __name__ == "__main__":
    logging.info("Started")
    main()
    logging.info("Finished")
