# -*- coding:utf-8 -*-
# @Date：2026/4/2 15:20
# @Author：wally

from common.basepage import Basepage
from page_element.home_element import HomeElement as home
from common.log import log


class HomeControls(Basepage):
    """
    首页控制类
    """
    
    def is_home_page_displayed(self):
        """
        验证首页是否显示
        :return: bool
        """
        log.info("验证首页是否显示")
        try:
            self.wait_ele_visible(home.home_button, "首页_等待首页按钮可见")
            return True
        except Exception as e:
            log.exception("首页未显示！错误信息：{}".format(str(e)))
            self.get_page_img("首页未显示")
            return False
    
    def click_logout(self):
        """
        点击退出按钮
        :return:
        """
        log.info("点击退出按钮")
        try:
            self.click_element(home.logout_button, "首页_点击退出按钮")
        except Exception as e:
            log.exception("点击退出按钮失败！错误信息：{}".format(str(e)))
            self.get_page_img("点击退出按钮失败")
            raise
    
    def click_user_manage(self):
        """
        点击用户管理菜单
        :return:
        """
        log.info("点击用户管理菜单")
        try:
            self.click_element(home.user_manage_menu, "首页_点击用户管理菜单")
        except Exception as e:
            log.exception("点击用户管理菜单失败！错误信息：{}".format(str(e)))
            self.get_page_img("点击用户管理菜单失败")
            raise
    
    def click_role_manage(self):
        """
        点击角色管理菜单
        :return:
        """
        log.info("点击角色管理菜单")
        try:
            self.click_element(home.role_manage_menu, "首页_点击角色管理菜单")
        except Exception as e:
            log.exception("点击角色管理菜单失败！错误信息：{}".format(str(e)))
            self.get_page_img("点击角色管理菜单失败")
            raise
    
    def click_system_setting(self):
        """
        点击系统设置菜单
        :return:
        """
        log.info("点击系统设置菜单")
        try:
            self.click_element(home.system_setting_menu, "首页_点击系统设置菜单")
        except Exception as e:
            log.exception("点击系统设置菜单失败！错误信息：{}".format(str(e)))
            self.get_page_img("点击系统设置菜单失败")
            raise
    
    def get_welcome_message(self):
        """
        获取欢迎信息
        :return: str
        """
        log.info("获取欢迎信息")
        try:
            message = self.get_text(home.welcome_message, "首页_获取欢迎信息")
            log.info(f"欢迎信息：{message}")
            return message
        except Exception as e:
            log.exception("获取欢迎信息失败！错误信息：{}".format(str(e)))
            self.get_page_img("获取欢迎信息失败")
            raise
