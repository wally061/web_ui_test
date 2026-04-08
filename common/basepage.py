# -*- coding:utf-8 -*-
# @Date：2025/1/3 14:17
# @Author：wally

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException, ElementNotInteractableException, ElementClickInterceptedException
import os
import time

from common.log import log
from common.handle_path import screenshot_path


class Basepage:

    def __init__(self,driver:WebDriver):
        self.driver = driver

    def wait_ele_visible(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        等待元素可见
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        log.info("在 {} 行为，等待元素：{} 可见。".format(page_action, locator))
        try:
            start = time.time()
            WebDriverWait(self.driver, timeout, poll_frequency).until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            # 输出到日志
            log.exception("等待元素可见超时！")
            # 失败截取当前页面
            self.get_page_img(page_action)
            raise
        except Exception as e:
            # 输出到日志
            log.exception("等待元素可见失败！错误信息：{}".format(str(e)))
            # 失败截取当前页面
            self.get_page_img(page_action)
            raise
        else:
            end = time.time()
            log.info("等待耗时为：{:.2f}秒".format(end - start))

    def wait_page_contains_element(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        等待元素存在
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        log.info("在 {} 行为，等待元素：{} 存在。".format(page_action, locator))
        try:
            start = time.time()
            WebDriverWait(self.driver, timeout, poll_frequency).until(EC.presence_of_element_located(locator))
        except TimeoutException:
            # 输出到日志
            log.exception("等待元素存在超时！")
            # 失败截取当前页面
            self.get_page_img(page_action)
            raise
        except Exception as e:
            # 输出到日志
            log.exception("等待元素存在失败！错误信息：{}".format(str(e)))
            # 失败截取当前页面
            self.get_page_img(page_action)
            raise
        else:
            end = time.time()
            log.info("等待耗时为：{:.2f}秒".format(end - start))



    def get_element(self, locator, page_action, timeout=20, poll_frequency=0.5, wait_exist=False):
        """
        获取元素
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :param wait_exist: 是否等待元素存在，默认等待元素可见
        :return: 找到的元素
        """
        # 先等待元素可见或者存在
        if wait_exist:
            self.wait_page_contains_element(locator, page_action, timeout, poll_frequency)
        else:
            self.wait_ele_visible(locator, page_action, timeout, poll_frequency)

        log.info("在 {} 行为，查找元素：{}".format(page_action, locator))
        try:
            ele = self.driver.find_element(*locator)
        except NoSuchElementException:
            # 输出到日志
            log.exception("查找元素失败：元素不存在！")
            # 失败截取当前页面
            self.get_page_img(page_action)
            raise
        except Exception as e:
            # 输出到日志
            log.exception("查找元素失败！错误信息：{}".format(str(e)))
            # 失败截取当前页面
            self.get_page_img(page_action)
            raise
        else:
            return ele

    def click_element(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        点击元素
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        # 等待元素可点击
        self.wait_ele_clickable(locator, page_action, timeout, poll_frequency)
        # 查找元素
        ele = self.get_element(locator, page_action, timeout, poll_frequency)
        # 点击
        log.info("在 {} 行为，点击元素：{}".format(page_action, locator))
        try:
            ele.click()
        except ElementClickInterceptedException:
            # 元素被拦截，尝试使用 JavaScript 点击
            log.warning("元素被拦截，尝试使用 JavaScript 点击")
            try:
                self.driver.execute_script("arguments[0].click();", ele)
            except Exception as e:
                log.exception("JavaScript 点击元素失败！错误信息：{}".format(str(e)))
                self.get_page_img(page_action)
                raise
        except ElementNotInteractableException:
            # 元素不可交互
            log.exception("元素不可交互！")
            self.get_page_img(page_action)
            raise
        except Exception as e:
            log.exception("点击元素失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise

    def input_text(self, locator, page_action, value, timeout=20, poll_frequency=0.5, wait_exist=False):
        """
        输入文本
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param value: 要输入的文本值
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :param wait_exist: 是否等待元素存在，默认等待元素可见
        :return:
        """
        # 等待 - 查找
        ele = self.get_element(locator, page_action, timeout, poll_frequency, wait_exist=wait_exist)
        log.info("在 {} 行为，给元素：{} 输入文本值：{}".format(page_action, locator, value))
        try:
            ele.clear()
            ele.send_keys(value)
        except ElementNotInteractableException:
            # 元素不可交互，尝试使用 JavaScript 设置值
            log.warning("元素不可交互，尝试使用 JavaScript 设置值")
            try:
                self.driver.execute_script("arguments[0].value = arguments[1];", ele, value)
            except Exception as e:
                log.exception("JavaScript 设置值失败！错误信息：{}".format(str(e)))
                self.get_page_img(page_action)
                raise
        except Exception as e:
            log.exception("元素输入文本失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise

    def get_text(self, locator, page_action, timeout=20, poll_frequency=0.5, wait_exist=False):
        """
        获取元素文本
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :param wait_exist: 是否等待元素存在，默认等待元素可见
        :return: 元素的文本值
        """
        # 等待元素存在 - 查找
        ele = self.get_element(locator, page_action, timeout, poll_frequency, wait_exist=wait_exist)
        log.info("在 {} 行为，获取元素 {} 的文本值。".format(page_action, locator))
        try:
            txt = ele.text
        except Exception as e:
            log.exception("获取元素文本失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise
        else:
            log.info("文本值为：{}".format(txt))
            return txt

    def get_attribute(self, locator, page_action, attr, timeout=20, poll_frequency=0.5, wait_exist=False):
        """
        获取元素属性
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param attr: 要获取的属性名
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :param wait_exist: 是否等待元素存在，默认等待元素可见
        :return: 元素的属性值
        """
        # 等待元素存在 - 查找
        ele = self.get_element(locator, page_action, timeout, poll_frequency, wait_exist=wait_exist)
        log.info("在 {} 行为，获取元素 {} 的 {} 属性值。".format(page_action, locator, attr))
        try:
            value = ele.get_attribute(attr)
        except Exception as e:
            log.exception("获取元素属性失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise
        else:
            log.info("属性值为：{}".format(value))
            return value

    def switch_window(self,name="new"):
        # 等待一下
        time.sleep(1)
        # 获取所有的句柄
        wins = self.driver.window_handles
        if name == "new":
            self.driver.switch_to.window(wins[-1])

    def switch_to_iframe(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        切换到 iframe
        :param locator: iframe 的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        log.info("在 {} 行为，切换到 iframe：{}".format(page_action, locator))
        try:
            # 等待 iframe 存在
            WebDriverWait(self.driver, timeout, poll_frequency).until(EC.frame_to_be_available_and_switch_to_it(locator))
        except:
            log.exception("切换到 iframe 失败！")
            self.get_page_img(page_action)
            raise

    def switch_to_default_content(self, page_action):
        """
        切换回默认内容
        :param page_action: 页面操作描述
        :return:
        """
        log.info("在 {} 行为，切换回默认内容".format(page_action))
        try:
            self.driver.switch_to.default_content()
        except:
            log.exception("切换回默认内容失败！")
            self.get_page_img(page_action)
            raise

    def select_by_value(self, locator, page_action, value, timeout=20, poll_frequency=0.5):
        """
        通过 value 属性选择下拉菜单选项
        :param locator: 下拉菜单的定位器
        :param page_action: 页面操作描述
        :param value: 选项的 value 属性值
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        ele = self.get_element(locator, page_action, timeout, poll_frequency)
        log.info("在 {} 行为，通过 value 属性选择下拉菜单选项：{}".format(page_action, value))
        try:
            Select(ele).select_by_value(value)
        except:
            log.exception("通过 value 属性选择下拉菜单选项失败！")
            self.get_page_img(page_action)
            raise

    def select_by_index(self, locator, page_action, index, timeout=20, poll_frequency=0.5):
        """
        通过索引选择下拉菜单选项
        :param locator: 下拉菜单的定位器
        :param page_action: 页面操作描述
        :param index: 选项的索引（从 0 开始）
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        ele = self.get_element(locator, page_action, timeout, poll_frequency)
        log.info("在 {} 行为，通过索引选择下拉菜单选项：{}".format(page_action, index))
        try:
            Select(ele).select_by_index(index)
        except:
            log.exception("通过索引选择下拉菜单选项失败！")
            self.get_page_img(page_action)
            raise

    def select_by_visible_text(self, locator, page_action, text, timeout=20, poll_frequency=0.5):
        """
        通过可见文本选择下拉菜单选项
        :param locator: 下拉菜单的定位器
        :param page_action: 页面操作描述
        :param text: 选项的可见文本
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        ele = self.get_element(locator, page_action, timeout, poll_frequency)
        log.info("在 {} 行为，通过可见文本选择下拉菜单选项：{}".format(page_action, text))
        try:
            Select(ele).select_by_visible_text(text)
        except:
            log.exception("通过可见文本选择下拉菜单选项失败！")
            self.get_page_img(page_action)
            raise

    def get_all_options(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        获取下拉菜单的所有选项
        :param locator: 下拉菜单的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return: 选项文本列表
        """
        ele = self.get_element(locator, page_action, timeout, poll_frequency)
        log.info("在 {} 行为，获取下拉菜单的所有选项".format(page_action))
        try:
            options = Select(ele).options
            return [option.text for option in options]
        except:
            log.exception("获取下拉菜单的所有选项失败！")
            self.get_page_img(page_action)
            raise

    def get_alert_text(self, page_action, timeout=20):
        """
        获取 alert 的文本
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :return: alert 的文本
        """
        log.info("在 {} 行为，获取 alert 的文本".format(page_action))
        try:
            # 等待 alert 出现
            alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            text = alert.text
            log.info("alert 文本为：{}".format(text))
            return text
        except:
            log.exception("获取 alert 文本失败！")
            self.get_page_img(page_action)
            raise

    def accept_alert(self, page_action, timeout=20):
        """
        接受 alert
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :return:
        """
        log.info("在 {} 行为，接受 alert".format(page_action))
        try:
            # 等待 alert 出现
            alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            alert.accept()
        except:
            log.exception("接受 alert 失败！")
            self.get_page_img(page_action)
            raise

    def dismiss_alert(self, page_action, timeout=20):
        """
        拒绝 alert
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :return:
        """
        log.info("在 {} 行为，拒绝 alert".format(page_action))
        try:
            # 等待 alert 出现
            alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            alert.dismiss()
        except:
            log.exception("拒绝 alert 失败！")
            self.get_page_img(page_action)
            raise

    def scroll_to_bottom(self, page_action):
        """
        滚动到页面底部
        :param page_action: 页面操作描述
        :return:
        """
        log.info("在 {} 行为，滚动到页面底部".format(page_action))
        try:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        except:
            log.exception("滚动到页面底部失败！")
            self.get_page_img(page_action)
            raise

    def scroll_to_top(self, page_action):
        """
        滚动到页面顶部
        :param page_action: 页面操作描述
        :return:
        """
        log.info("在 {} 行为，滚动到页面顶部".format(page_action))
        try:
            self.driver.execute_script("window.scrollTo(0, 0)")
        except:
            log.exception("滚动到页面顶部失败！")
            self.get_page_img(page_action)
            raise

    def scroll_to_element(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        滚动到指定元素
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        ele = self.get_element(locator, page_action, timeout, poll_frequency)
        log.info("在 {} 行为，滚动到元素：{}".format(page_action, locator))
        try:
            self.driver.execute_script("arguments[0].scrollIntoView();", ele)
        except:
            log.exception("滚动到指定元素失败！")
            self.get_page_img(page_action)
            raise

    def is_element_exist(self, locator, page_action):
        """
        判断元素是否存在
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :return: True 表示元素存在，False 表示元素不存在
        """
        log.info("在 {} 行为，判断元素：{} 是否存在".format(page_action, locator))
        try:
            self.driver.find_element(*locator)
            log.info("元素存在")
            return True
        except:
            log.info("元素不存在")
            return False

    def is_element_visible(self, locator, page_action):
        """
        判断元素是否可见
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :return: True 表示元素可见，False 表示元素不可见
        """
        log.info("在 {} 行为，判断元素：{} 是否可见".format(page_action, locator))
        try:
            ele = self.driver.find_element(*locator)
            is_visible = ele.is_displayed()
            log.info("元素可见：{}".format(is_visible))
            return is_visible
        except:
            log.info("元素不可见")
            return False

    def wait_page_loaded(self, page_action, timeout=30):
        """
        等待页面加载完成
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :return:
        """
        log.info("在 {} 行为，等待页面加载完成".format(page_action))
        try:
            # 等待 document.readyState 变为 'complete'
            WebDriverWait(self.driver, timeout).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            log.info("页面加载完成")
        except Exception as e:
            log.exception("等待页面加载完成失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise

    def wait_ele_invisible(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        等待元素不可见
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        log.info("在 {} 行为，等待元素：{} 不可见。".format(page_action, locator))
        try:
            start = time.time()
            WebDriverWait(self.driver, timeout, poll_frequency).until(EC.invisibility_of_element_located(locator))
        except Exception as e:
            log.exception("等待元素不可见失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise
        else:
            end = time.time()
            log.info("等待耗时为：{:.2f}秒".format(end - start))

    def wait_ele_clickable(self, locator, page_action, timeout=20, poll_frequency=0.5):
        """
        等待元素可点击
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        log.info("在 {} 行为，等待元素：{} 可点击。".format(page_action, locator))
        try:
            start = time.time()
            WebDriverWait(self.driver, timeout, poll_frequency).until(EC.element_to_be_clickable(locator))
        except Exception as e:
            log.exception("等待元素可点击失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise
        else:
            end = time.time()
            log.info("等待耗时为：{:.2f}秒".format(end - start))

    def wait_ele_text_contains(self, locator, page_action, text, timeout=20, poll_frequency=0.5):
        """
        等待元素文本包含特定内容
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param text: 要包含的文本
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        log.info("在 {} 行为，等待元素：{} 文本包含：{}".format(page_action, locator, text))
        try:
            start = time.time()
            WebDriverWait(self.driver, timeout, poll_frequency).until(EC.text_to_be_present_in_element(locator, text))
        except Exception as e:
            log.exception("等待元素文本包含特定内容失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise
        else:
            end = time.time()
            log.info("等待耗时为：{:.2f}秒".format(end - start))

    def wait_ele_attribute_contains(self, locator, page_action, attr, value, timeout=20, poll_frequency=0.5):
        """
        等待元素属性包含特定值
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param attr: 属性名
        :param value: 要包含的属性值
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        log.info("在 {} 行为，等待元素：{} 的 {} 属性包含：{}".format(page_action, locator, attr, value))
        try:
            start = time.time()
            WebDriverWait(self.driver, timeout, poll_frequency).until(
                lambda driver: value in driver.find_element(*locator).get_attribute(attr)
            )
        except Exception as e:
            log.exception("等待元素属性包含特定值失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise
        else:
            end = time.time()
            log.info("等待耗时为：{:.2f}秒".format(end - start))

    def set_element_value_by_js(self, locator, page_action, value, timeout=20, poll_frequency=0.5):
        """
        通过JS修改元素的value值
        :param locator: 元素的定位器
        :param page_action: 页面操作描述
        :param value: 要设置的value值
        :param timeout: 超时时间
        :param poll_frequency: 轮询频率
        :return:
        """
        ele = self.get_element(locator, page_action, timeout, poll_frequency)
        log.info("在 {} 行为，通过JS修改元素：{} 的value值为：{}".format(page_action, locator, value))
        try:
            self.driver.execute_script("arguments[0].value = arguments[1]", ele, value)
        except Exception as e:
            log.exception("通过JS修改元素value值失败！错误信息：{}".format(str(e)))
            self.get_page_img(page_action)
            raise

    def get_page_img(self,page_action):
        # 命令规范: {XX页面_XX操作}_截图时间.png
        cur_time =  time.strftime('%Y-%m-%d-%H-%M-%S', time.localtime())
        file_path = os.path.join(screenshot_path,"{}_{}.png".format(page_action,cur_time))
        self.driver.save_screenshot(file_path)
        log.info("截图保存在：{}".format(file_path))


if __name__ == '__main__':
    from selenium import webdriver
    from time import sleep
    driver = webdriver.Chrome()
    base = Basepage(driver)
    driver.get("http://www.baidu.com")
    # 等待输入框可见
    loc = ("id","kw")
    loc_button = ("id", "su")
    base.input_text(loc,"百度首页_输入搜索内容","selenium webdriver")
    base.click_element(loc_button,"百度首页_点击搜索按钮")
    sleep(3)
    base.get_page_img("百度首页_点击搜索按钮")
    sleep(3)
    driver.quit()


