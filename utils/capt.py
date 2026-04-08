# -*- coding:utf-8 -*-
# @Date：2024/12/31 17:22
# @Author：wally

from zhipuai import ZhipuAI
from pathlib import Path
import json
from common.handle_request import send_request
from common.handle_path import capt_img_path
import base64
import os
import requests

img_path = os.path.join(capt_img_path, "code_img.png")


def sms_captcha(imgs):
    img = imgs.replace("data:image/gif;base64,", "")
    img_data = base64.b64decode(img.encode('utf-8'))
    with open(img_path, 'wb') as f:
        f.write(img_data)


def base64_api(uname, pwd, img, typeid):
    with open(img, 'rb') as f:
        base64_data = base64.b64encode(f.read())
        b64 = base64_data.decode()
    data = {"username": uname, "password": pwd, "typeid": typeid, "image": b64}
    result = json.loads(requests.post("http://api.ttshitu.com/predict", json=data).text)
    if result['success']:
        return result["data"]["result"]
    else:
        # ！！！！！！！注意：返回 人工不足等 错误情况 请加逻辑处理防止脚本卡死 继续重新 识别
        return result["message"]


if __name__ == '__main__':
    # uuid=sms_captcha()
    # code = login_code()
    # print(uuid,code)
    pass
