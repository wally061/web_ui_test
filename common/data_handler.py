# -*- coding:utf-8 -*-
# @Date：2026/4/2 14:30
# @Author：wally

import json
import csv
import os
import pandas as pd
from common.log import log


def read_json_file(file_path):
    """
    读取JSON文件
    :param file_path: JSON文件路径
    :return: 读取的数据
    """
    log.info(f"开始读取JSON文件：{file_path}")
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        log.info(f"JSON文件读取成功，数据条数：{len(data)}")
        return data
    except Exception as e:
        log.exception(f"读取JSON文件失败！错误信息：{str(e)}")
        raise


def read_csv_file(file_path):
    """
    读取CSV文件
    :param file_path: CSV文件路径
    :return: 读取的数据
    """
    log.info(f"开始读取CSV文件：{file_path}")
    try:
        data = []
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
        log.info(f"CSV文件读取成功，数据条数：{len(data)}")
        return data
    except Exception as e:
        log.exception(f"读取CSV文件失败！错误信息：{str(e)}")
        raise


def read_excel_file(file_path, sheet_name=None):
    """
    读取Excel文件
    :param file_path: Excel文件路径
    :param sheet_name: 工作表名称，默认读取第一个工作表
    :return: 读取的数据
    """
    log.info(f"开始读取Excel文件：{file_path}")
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        # 转换为列表字典格式
        data = df.to_dict('records')
        log.info(f"Excel文件读取成功，数据条数：{len(data)}")
        return data
    except Exception as e:
        log.exception(f"读取Excel文件失败！错误信息：{str(e)}")
        raise


def read_data_file(file_path, sheet_name=None):
    """
    根据文件扩展名自动选择读取方法
    :param file_path: 文件路径
    :param sheet_name: 工作表名称（仅用于Excel文件）
    :return: 读取的数据
    """
    # 获取文件扩展名
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == '.json':
        return read_json_file(file_path)
    elif ext == '.csv':
        return read_csv_file(file_path)
    elif ext in ['.xlsx', '.xls']:
        return read_excel_file(file_path, sheet_name)
    else:
        raise ValueError(f"不支持的文件格式：{ext}")
