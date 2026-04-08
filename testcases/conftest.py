# -*- coding:utf-8 -*-
# @Date：2025/1/3 15:01
# @Author：wally

import pytest
from common.conf import conf
from common.log import log
from common.basepage import Basepage
from common.driver_manager import get_driver, get_chrome_options


services = conf.get("services", "service")


# 定义fixture - 前置后置 - 作用域 - 返回值
@pytest.fixture(scope="class")
def init():
    """
    初始化浏览器驱动
    :return: driver 实例
    """
    log.info("开始初始化浏览器驱动")
    driver = None
    try:
        # 获取浏览器选项
        chrome_options = get_chrome_options()
        # 实例化driver
        driver = get_driver(browser="chrome", options=chrome_options)
        # 设置窗口大小
        driver.set_window_size(1920, 1080)
        # 获取登录 URL
        login_url = conf.get(services, "login_url")
        log.info(f"访问登录页面：{login_url}")
        # 访问登录页面
        driver.get(login_url)
        # 等待页面加载完成
        base = Basepage(driver)
        base.wait_page_loaded("初始化_等待登录页面加载完成")
        log.info("浏览器驱动初始化完成")
        yield driver
    except Exception as e:
        log.exception(f"浏览器驱动初始化失败！错误信息：{str(e)}")
        raise
    finally:
        if driver:
            log.info("关闭浏览器驱动")
            driver.quit()


@pytest.fixture
def bake_login(init):
    """
    准备登录环境
    :param init: 初始化的 driver 实例
    :return: driver 实例
    """
    try:
        # 获取登录 URL
        login_url = conf.get(services, "login_url")
        log.info(f"重新访问登录页面：{login_url}")
        # 重新访问登录页面
        init.get(login_url)
        # 等待页面加载完成
        base = Basepage(init)
        base.wait_page_loaded("准备登录_等待登录页面加载完成")
        log.info("登录环境准备完成")
        yield init
    except Exception as e:
        log.exception(f"准备登录环境失败！错误信息：{str(e)}")
        raise
