# -*- coding:utf-8 -*-
# @Date：2024/12/30 09:54
# @Author：wally


import os

# 项目路径
project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 日志路径
logs_path = os.path.join(project_path, 'logs')
# 配置文件路径
conf_path = os.path.join(project_path, 'conf')
#截图路径
screenshot_path = os.path.join(project_path, "screenshots")
# 验证码图片路径
capt_img_path = os.path.join(os.path.join(project_path, "utils"), "img")

if __name__ == '__main__':
    pass
