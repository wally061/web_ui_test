# -*- coding:utf-8 -*-
# @Date：2025/1/3 15:09
# @Author：wally

from selenium.webdriver.common.by import By


class LoginElement:
    """
    登录页面元素定位器
    """
    # 账号输入框
    account = (By.XPATH, "//input[@placeholder='账号']")
    # 密码输入框
    password = (By.XPATH, "//input[@placeholder='密码']")
    # 验证码输入框
    ver_code = (By.XPATH, "//input[@placeholder='验证码']")
    # 验证码图片
    ver_code_img = (By.XPATH, "//div[@class='login-code']/img")
    # 谷歌验证码输入框
    google_ver_code = (By.XPATH, "//input[@placeholder='谷歌验证码']")
    # 登录按钮
    login_button = (By.XPATH, "//span[text()='登 录']")
    # 登录成功断言元素（首页按钮）
    login_assert_ele = (By.XPATH, "//span[text()='首页']")
