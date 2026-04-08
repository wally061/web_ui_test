# -*- coding:utf-8 -*-
# @Date：2025/1/3 15:38
# @Author：wally

from common.basepage import Basepage
from page_element.login_element import LoginElement as lgm
from utils.capt import sms_captcha, base64_api, img_path
from common.log import log


class LoginControls(Basepage):
    def login(self, user, password, ver_code, google_ver_code):
        """
        登录方法
        :param user: 账号
        :param password: 密码
        :param ver_code: 验证码
        :param google_ver_code: 谷歌验证码
        :return:
        """
        log.info("开始执行登录操作")
        try:
            # 输入账号
            self.input_text(lgm.account, "登录页_输入账号", user)
            # 输入密码
            self.input_text(lgm.password, "登录页_输入密码", password)
            # 输入验证码
            self.input_text(lgm.ver_code, "登录页_输入验证码", ver_code)
            # 点击登录按钮
            self.click_element(lgm.login_button, "登录页_点击登录按钮")
            # 等待谷歌验证码输入框出现并输入
            self.input_text(lgm.google_ver_code, "登录页_输入谷歌验证码", google_ver_code, wait_exist=True)
            # 等待登录完成，验证元素出现
            self.wait_ele_visible(lgm.login_assert_ele, "登录页_等待登录成功元素可见")
            log.info("登录操作执行成功")
        except Exception as e:
            log.exception("登录操作执行失败！错误信息：{}".format(str(e)))
            self.get_page_img("登录页_登录失败")
            raise

    def get_img(self):
        """
        获取验证码图片并识别
        :return: 识别后的验证码
        """
        log.info("开始获取验证码图片")
        try:
            # 获取验证码图片的 src 属性
            imgs = self.get_attribute(lgm.ver_code_img, "登录页_获取验证码图片", "src", wait_exist=True)
            # 处理验证码图片
            sms_captcha(imgs)
            # 调用 API 识别验证码
            result = base64_api(uname='wumz', pwd='Wmz1995', img=img_path, typeid=11)
            log.info("验证码识别结果：{}".format(result))
            return result
        except Exception as e:
            log.exception("获取验证码图片失败！错误信息：{}".format(str(e)))
            self.get_page_img("登录页_获取验证码失败")
            raise

    def is_login_success(self):
        """
        判断登录是否成功
        :return: True 表示登录成功，False 表示登录失败
        """
        log.info("判断登录是否成功")
        try:
            self.wait_ele_visible(lgm.login_assert_ele, "登录页_等待退出元素可见")
            log.info("登录成功")
            return True
        except Exception as e:
            log.info("登录失败，错误信息：{}".format(str(e)))
            return False

