# -*- coding:utf-8 -*-
# @Date：2026/4/2 16:00
# @Author：wally

import datetime
import random
import string
import re


def get_current_date(format="%Y-%m-%d"):
    """
    获取当前日期
    :param format: 日期格式
    :return: 当前日期字符串
    """
    return datetime.datetime.now().strftime(format)


def get_current_time(format="%Y-%m-%d %H:%M:%S"):
    """
    获取当前时间
    :param format: 时间格式
    :return: 当前时间字符串
    """
    return datetime.datetime.now().strftime(format)


def get_current_timestamp():
    """
    获取当前时间戳
    :return: 当前时间戳
    """
    return int(datetime.datetime.now().timestamp())


def format_date(date_str, input_format="%Y-%m-%d", output_format="%Y-%m-%d"):
    """
    格式化日期
    :param date_str: 日期字符串
    :param input_format: 输入日期格式
    :param output_format: 输出日期格式
    :return: 格式化后的日期字符串
    """
    try:
        date_obj = datetime.datetime.strptime(date_str, input_format)
        return date_obj.strftime(output_format)
    except Exception as e:
        raise ValueError(f"日期格式化失败：{e}")


def generate_random_string(length=8):
    """
    生成随机字符串
    :param length: 字符串长度
    :return: 随机字符串
    """
    letters = string.ascii_letters + string.digits
    return ''.join(random.choice(letters) for _ in range(length))


def generate_random_number(length=6):
    """
    生成随机数字字符串
    :param length: 字符串长度
    :return: 随机数字字符串
    """
    digits = string.digits
    return ''.join(random.choice(digits) for _ in range(length))


def validate_email(email):
    """
    验证邮箱格式
    :param email: 邮箱地址
    :return: bool
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone(phone):
    """
    验证手机号格式
    :param phone: 手机号
    :return: bool
    """
    pattern = r'^1[3-9]\d{9}$'
    return re.match(pattern, phone) is not None


def remove_whitespace(text):
    """
    移除字符串中的空白字符
    :param text: 输入字符串
    :return: 移除空白字符后的字符串
    """
    return ''.join(text.split())


def truncate_string(text, length=50):
    """
    截断字符串
    :param text: 输入字符串
    :param length: 最大长度
    :return: 截断后的字符串
    """
    if len(text) > length:
        return text[:length] + "..."
    return text


def is_empty(value):
    """
    检查值是否为空
    :param value: 输入值
    :return: bool
    """
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip() == ""
    if isinstance(value, (list, dict, tuple)):
        return len(value) == 0
    return False


def safe_get(dictionary, key, default=None):
    """
    安全获取字典值
    :param dictionary: 字典
    :param key: 键
    :param default: 默认值
    :return: 字典值或默认值
    """
    return dictionary.get(key, default)
