# -*- coding:utf-8 -*-
# @Date：2026/4/2 14:17
# @Author：wally

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from common.log import log


def get_driver(browser="chrome", options=None, headless=False):
    """
    获取浏览器驱动
    :param browser: 浏览器类型，支持 chrome、firefox、edge
    :param options: 浏览器选项
    :param headless: 是否使用无头模式
    :return: 浏览器驱动实例
    """
    log.info(f"开始获取 {browser} 浏览器驱动，无头模式：{headless}")
    try:
        if options is None:
            if browser.lower() == "chrome":
                options = get_chrome_options(headless=headless)
        
        if browser.lower() == "chrome":
            # 自动下载和管理 Chrome 驱动
            driver = webdriver.Chrome(
                executable_path=ChromeDriverManager().install(),
                options=options
            )
        elif browser.lower() == "firefox":
            # 自动下载和管理 Firefox 驱动
            driver = webdriver.Firefox(
                executable_path=GeckoDriverManager().install(),
                options=options
            )
        elif browser.lower() == "edge":
            # 自动下载和管理 Edge 驱动
            driver = webdriver.Edge(
                executable_path=EdgeChromiumDriverManager().install(),
                options=options
            )
        else:
            raise ValueError(f"不支持的浏览器类型：{browser}")
        
        log.info(f"{browser} 浏览器驱动获取成功")
        return driver
    except Exception as e:
        log.exception(f"获取 {browser} 浏览器驱动失败！错误信息：{str(e)}")
        raise


def get_chrome_options(headless=False):
    """
    获取 Chrome 浏览器选项
    :param headless: 是否使用无头模式
    :return: Chrome 选项对象
    """
    options = Options()
    # 添加启动参数
    if headless:
        options.add_argument("--headless")  # 无头模式
    options.add_argument("--start-maximized")  # 启动时最大化窗口
    options.add_argument("--disable-extensions")  # 禁用扩展
    options.add_argument("--disable-gpu")  # 禁用 GPU 加速
    options.add_argument("--no-sandbox")  # 禁用沙盒模式
    options.add_argument("--disable-dev-shm-usage")  # 禁用共享内存
    # 可以根据需要添加更多选项
    return options
