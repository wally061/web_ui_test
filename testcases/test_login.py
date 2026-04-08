# -*- coding:utf-8 -*-
# @Date：2025/1/3 16:04
# @Author：wally

import pytest
import os
import allure
from page_controls.login_controls import LoginControls
from common.conf import conf
from common.log import log
from common.data_handler import read_data_file


services = conf.get("services", "service")
# 测试数据文件路径
test_data_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "testdata", "login_data.json")


@pytest.mark.usefixtures("bake_login")
class TestLogin:
    
    # 使用数据驱动测试
    @pytest.mark.parametrize("test_data", read_data_file(test_data_file))
    @allure.feature("登录功能")
    @allure.story("用户登录")
    @allure.title("登录测试")
    @allure.description("测试用户登录功能，验证用户是否能够成功登录系统")
    def test_login(self, bake_login, test_data):
        """
        测试登录功能
        :param bake_login: 登录前置条件，提供 driver 实例
        :param test_data: 测试数据
        :return:
        """
        # 添加测试数据到 Allure 报告
        allure.dynamic.parameter("user", test_data["user"])
        allure.dynamic.parameter("password", "******")  # 密码脱敏
        allure.dynamic.parameter("google_ver_code", "******")  # 验证码脱敏
        allure.dynamic.parameter("expected", test_data["expected"])
        
        log.info(f"开始执行登录测试，测试数据：{test_data}")
        try:
            # 初始化登录控制类
            logins = LoginControls(bake_login)
            
            # 从测试数据获取登录信息
            user = test_data["user"]
            password = test_data["password"]
            google_ver_code = test_data["google_ver_code"]
            expected = test_data["expected"]
            
            # 获取并识别验证码
            log.info("获取验证码")
            code = logins.get_img()
            
            # 执行登录操作
            log.info("执行登录")
            logins.login(user, password, code, google_ver_code)
            
            # 验证登录是否成功
            log.info("验证登录是否成功")
            assert logins.is_login_success(), "登录失败：未找到登录成功的元素"
            log.info(f"登录测试执行成功，预期结果：{expected}")
            
            # 添加成功截图到 Allure 报告
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", f"登录成功_{user}.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="登录成功截图", attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            log.exception("登录测试执行失败！错误信息：{}".format(str(e)))
            # 截图保存
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", f"登录失败_{test_data['user']}.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="登录失败截图", attachment_type=allure.attachment_type.PNG)
            raise