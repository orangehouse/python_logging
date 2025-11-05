# -*- coding: utf-8 -*-
"""
MyFunc.py - Sample3.pyから呼び出される関数モジュール

Sample3.pyと同じlogger名（"LOG"）を使用することで、
複数モジュール間でログ設定を共有する例を示します。
"""

import logging

# Sample3.pyと同じlogger名を使用してログ設定を共有
logger_name = "LOG"
logger = logging.getLogger(logger_name)


def sub():
    """サブ関数の例"""
    print("TEST2")


def MyFunc():
    """
    メイン関数

    Sample3.pyから呼び出され、共有されたloggerを使用してログを記録します。
    """
    logger.info("Started")
    sub()
    logger.info("Finished")