# -*- coding:utf-8 -*-
# @Date：2024/12/31 15:03
# @Author：wally

from configparser import ConfigParser
from common.handle_path import conf_path
import os
import argparse


class MyConf(ConfigParser):
    def __init__(self, config_path):
        super().__init__()
        self.read(config_path, encoding='utf-8')
        # 解析命令行参数
        self._parse_args()
    
    def _parse_args(self):
        """
        解析命令行参数，覆盖配置文件中的配置
        :return:
        """
        parser = argparse.ArgumentParser(description="测试配置")
        parser.add_argument("--service", help="服务环境")
        parser.add_argument("--login-url", help="登录URL")
        parser.add_argument("--login-user", help="登录用户")
        parser.add_argument("--password", help="登录密码")
        parser.add_argument("--google-ver-code", help="谷歌验证码")
        
        args = parser.parse_args()
        
        # 覆盖配置文件中的配置
        if args.service:
            self.set("services", "service", args.service)
        if args.login_url:
            service = self.get("services", "service")
            self.set(service, "login_url", args.login_url)
        if args.login_user:
            service = self.get("services", "service")
            self.set(service, "login_user", args.login_user)
        if args.password:
            service = self.get("services", "service")
            self.set(service, "password", args.password)
        if args.google_ver_code:
            service = self.get("services", "service")
            self.set(service, "google_ver_code", args.google_ver_code)


conf_dir = os.path.join(conf_path, "conf.ini")
conf = MyConf(conf_dir)

if __name__ == '__main__':
    log1 = conf.get("log", "ab")
    print(log1)
