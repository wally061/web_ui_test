# -*- coding:utf-8 -*-
# @Date：2024/12/28 18:02
# @Author：wally


import logging
import datetime
import os
import colorlog
from common.handle_path import logs_path


class my_logger(logging.Logger):
    def __init__(self, file=None):
        super().__init__(name=__name__, level="INFO")

        formatter = self.logs_color()

        # 控制台渠道
        handle1 = logging.StreamHandler()
        handle1.setFormatter(formatter)
        self.addHandler(handle1)

        if file:
            # 文件渠道
            handle2 = logging.FileHandler(file, encoding="utf-8")
            handle2.setFormatter(formatter)
            self.addHandler(handle2)

    def logs_color(self):
        color = {
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'red',
        }
        formatter = colorlog.ColoredFormatter(
            '%(log_color)s[%(asctime)s] [%(levelname)s] [%(filename)s-%(lineno)d line] ：%(message)s',
            log_colors=color
        )
        return formatter


file_name = datetime.datetime.now().strftime('%Y%m%d')
file = os.path.join(logs_path, f'{file_name}.log')

log = my_logger(file)

if __name__ == '__main__':
    log.info("hello world")
    log.error("hello world")
    log.warning("hello world")
