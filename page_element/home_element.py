# -*- coding:utf-8 -*-
# @Date：2026/4/2 15:15
# @Author：wally

from selenium.webdriver.common.by import By


class HomeElement:
    """
    首页元素定位器
    """
    # 首页按钮
    home_button = (By.XPATH, "//span[text()='首页']")
    # 退出按钮
    logout_button = (By.XPATH, "//span[text()='退出']")
    # 用户管理菜单
    user_manage_menu = (By.XPATH, "//span[text()='用户管理']")
    # 角色管理菜单
    role_manage_menu = (By.XPATH, "//span[text()='角色管理']")
    # 系统设置菜单
    system_setting_menu = (By.XPATH, "//span[text()='系统设置']")
    # 欢迎信息
    welcome_message = (By.XPATH, "//div[contains(text(), '欢迎')]")
