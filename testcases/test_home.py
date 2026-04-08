# -*- coding:utf-8 -*-
# @Date：2026/4/2 15:35
# @Author：wally

import pytest
import allure
from page_controls.login_controls import LoginControls
from page_controls.home_controls import HomeControls
from common.conf import conf
from common.log import log
from common.data_handler import read_data_file
import os


services = conf.get("services", "service")
# 测试数据文件路径
test_data_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "testdata", "login_data.json")


@pytest.mark.usefixtures("bake_login")
class TestHome:
    
    def setup_method(self, bake_login):
        """
        测试方法前置条件
        :param bake_login: driver 实例
        :return:
        """
        # 登录系统
        logins = LoginControls(bake_login)
        test_data = read_data_file(test_data_file)[0]  # 使用第一条测试数据
        user = test_data["user"]
        password = test_data["password"]
        google_ver_code = test_data["google_ver_code"]
        code = logins.get_img()
        logins.login(user, password, code, google_ver_code)
        # 初始化首页控制类
        self.home = HomeControls(bake_login)
    
    @allure.feature("首页功能")
    @allure.story("首页访问")
    @allure.title("验证首页显示")
    @allure.description("测试登录后是否能够成功访问首页")
    def test_home_page_displayed(self, bake_login):
        """
        验证首页是否显示
        :param bake_login: driver 实例
        :return:
        """
        log.info("开始测试首页显示")
        try:
            # 验证首页是否显示
            assert self.home.is_home_page_displayed(), "首页未显示"
            log.info("首页显示测试成功")
            
            # 添加截图到 Allure 报告
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "首页显示.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="首页显示截图", attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            log.exception("首页显示测试失败！错误信息：{}".format(str(e)))
            # 截图保存
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "首页显示失败.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="首页显示失败截图", attachment_type=allure.attachment_type.PNG)
            raise
    
    @allure.feature("首页功能")
    @allure.story("菜单点击")
    @allure.title("测试用户管理菜单")
    @allure.description("测试点击用户管理菜单是否成功")
    def test_user_manage_menu(self, bake_login):
        """
        测试用户管理菜单
        :param bake_login: driver 实例
        :return:
        """
        log.info("开始测试用户管理菜单")
        try:
            # 点击用户管理菜单
            self.home.click_user_manage()
            log.info("用户管理菜单点击测试成功")
            
            # 添加截图到 Allure 报告
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "用户管理菜单.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="用户管理菜单截图", attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            log.exception("用户管理菜单测试失败！错误信息：{}".format(str(e)))
            # 截图保存
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "用户管理菜单失败.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="用户管理菜单失败截图", attachment_type=allure.attachment_type.PNG)
            raise
    
    @allure.feature("首页功能")
    @allure.story("菜单点击")
    @allure.title("测试角色管理菜单")
    @allure.description("测试点击角色管理菜单是否成功")
    def test_role_manage_menu(self, bake_login):
        """
        测试角色管理菜单
        :param bake_login: driver 实例
        :return:
        """
        log.info("开始测试角色管理菜单")
        try:
            # 点击角色管理菜单
            self.home.click_role_manage()
            log.info("角色管理菜单点击测试成功")
            
            # 添加截图到 Allure 报告
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "角色管理菜单.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="角色管理菜单截图", attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            log.exception("角色管理菜单测试失败！错误信息：{}".format(str(e)))
            # 截图保存
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "角色管理菜单失败.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="角色管理菜单失败截图", attachment_type=allure.attachment_type.PNG)
            raise
    
    @allure.feature("首页功能")
    @allure.story("菜单点击")
    @allure.title("测试系统设置菜单")
    @allure.description("测试点击系统设置菜单是否成功")
    def test_system_setting_menu(self, bake_login):
        """
        测试系统设置菜单
        :param bake_login: driver 实例
        :return:
        """
        log.info("开始测试系统设置菜单")
        try:
            # 点击系统设置菜单
            self.home.click_system_setting()
            log.info("系统设置菜单点击测试成功")
            
            # 添加截图到 Allure 报告
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "系统设置菜单.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="系统设置菜单截图", attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            log.exception("系统设置菜单测试失败！错误信息：{}".format(str(e)))
            # 截图保存
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "系统设置菜单失败.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="系统设置菜单失败截图", attachment_type=allure.attachment_type.PNG)
            raise
    
    @allure.feature("首页功能")
    @allure.story("退出功能")
    @allure.title("测试退出功能")
    @allure.description("测试点击退出按钮是否成功")
    def test_logout(self, bake_login):
        """
        测试退出功能
        :param bake_login: driver 实例
        :return:
        """
        log.info("开始测试退出功能")
        try:
            # 点击退出按钮
            self.home.click_logout()
            log.info("退出功能测试成功")
            
            # 添加截图到 Allure 报告
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "退出功能.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="退出功能截图", attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            log.exception("退出功能测试失败！错误信息：{}".format(str(e)))
            # 截图保存
            screenshot_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots", "退出功能失败.png")
            bake_login.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="退出功能失败截图", attachment_type=allure.attachment_type.PNG)
            raise
