# -*- coding:utf-8 -*-
# @Date：2024/12/31 15:25
# @Author：wally

import ast
import re
import time
from typing import Dict, Any, Optional, Union

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from common.conf import conf
from common.log import log


class RequestManager:
    """
    HTTP请求管理类
    """
    
    def __init__(self):
        """
        初始化请求管理器
        """
        self.session = self._create_session()
    
    def _create_session(self) -> requests.Session:
        """
        创建带有重试机制的session
        :return: requests.Session
        """
        session = requests.Session()
        # 配置重试策略
        retry_strategy = Retry(
            total=3,  # 总重试次数
            status_forcelist=[429, 500, 502, 503, 504],  # 需要重试的状态码
            backoff_factor=1,  # 重试间隔因子
            allowed_methods=["GET", "POST", "PUT", "DELETE"]  # 允许重试的方法
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        return session
    
    def send_request(self, request_mode: str, request_url: str, request_data=None, 
                    request_headers=None, token=None, platform=None, 
                    files=None, timeout: tuple = (30, 60)) -> requests.Response:
        """
        发送HTTP请求

        Args:
            request_mode: 请求方法（GET/POST/PUT/DELETE）
            request_url: 请求URL路径
            request_data: 请求数据
            request_headers: 请求头
            token: 认证令牌
            platform: 平台类型（app/admin）
            files: 文件数据
            timeout: 超时时间，(连接超时, 读取超时)

        Returns:
            response: HTTP响应对象
        """
        url = self._build_url(request_url)
        log.info(f"请求的URL: {url}")
        
        headers = self._build_headers(request_headers, token, platform)
        log.info(f"请求头: {headers}")
        
        mode = request_mode.upper()
        data = self._process_request_data(request_data)
        log.info(f"请求数据: {data}")

        try:
            # 使用字典映射替代多个if-elif分支
            request_funcs = {
                "POST": self.session.post,
                "GET": self.session.get,
                "PUT": self.session.put,
                "DELETE": self.session.delete
            }

            if mode not in request_funcs:
                log.error(f"不支持的请求方法: {mode}")
                raise ValueError(f"不支持的请求方法: {mode}")

            func = request_funcs[mode]
            if mode == "GET":
                response = func(url, params=data, headers=headers, timeout=timeout)
            else:
                response = func(url, json=data, headers=headers, files=files, timeout=timeout)

            # 记录响应信息
            log.info(f"响应状态码: {response.status_code}")
            try:
                response_json = response.json()
                log.info(f"响应数据: {response_json}")
            except ValueError:
                log.info(f"响应数据: {response.text} (非JSON格式)")
            
            # 检查响应状态码
            response.raise_for_status()
            
            return response
        except requests.exceptions.HTTPError as e:
            log.error(f"HTTP错误: {e}")
            log.error(f"响应内容: {e.response.text if e.response else '无响应内容'}")
            raise
        except requests.exceptions.ConnectionError as e:
            log.error(f"连接错误: {e}")
            raise
        except requests.exceptions.Timeout as e:
            log.error(f"请求超时: {e}")
            raise
        except requests.exceptions.RequestException as e:
            log.error(f"请求失败: {e}")
            raise
        except Exception as e:
            log.error(f"未知错误: {e}")
            raise
    
    def _build_headers(self, request_headers=None, token=None, platform=None) -> Dict[str, str]:
        """
        构建请求头
        :param request_headers: 请求头
        :param token: 认证令牌
        :param platform: 平台类型
        :return: 构建后的请求头
        """
        service = conf.get("services", "service")
        
        if request_headers:
            headers_data = request_headers
            if isinstance(headers_data, str):
                try:
                    headers_data = ast.literal_eval(headers_data)
                except (ValueError, SyntaxError):
                    log.error("请求头格式错误，无法解析")
                    headers_data = {}
        else:
            header_key = "app_headers" if platform == "app" else "admin_headers"
            header_data = conf.get(f"{service}", header_key, fallback="{}")
            try:
                headers_data = ast.literal_eval(header_data)
            except (ValueError, SyntaxError):
                log.error(f"{header_key}配置格式错误")
                headers_data = {}

        if token:
            headers_data['Authorization'] = token
        
        # 确保Content-Type正确设置
        if 'Content-Type' not in headers_data:
            headers_data['Content-Type'] = 'application/json'
            
        return headers_data
    
    def _build_url(self, url: str) -> str:
        """
        构建完整的请求URL
        :param url: URL路径
        :return: 完整的URL
        """
        service = conf.get("services", "service")
        # 根据URL前缀选择合适的主机
        host_key = "admin_host" if url.startswith(('/admin', '/api')) else "host"
        host = conf.get(f"{service}", host_key, fallback="")
        
        if not host:
            log.error(f"配置文件中未找到 {host_key} 配置")
            raise ValueError(f"配置文件中未找到 {host_key} 配置")
            
        pattern = r'^(http|https):\/\/'
        request_url = url if re.match(pattern, url) else host.rstrip('/') + '/' + url.lstrip('/')
        return request_url
    
    def _process_request_data(self, data: Any) -> Any:
        """
        处理请求数据
        :param data: 请求数据
        :return: 处理后的数据
        """
        if data is not None and isinstance(data, str):
            # 替换JSON null为Python None，便于ast.literal_eval解析
            data = data.replace('null', 'None')
            try:
                data = ast.literal_eval(data)
            except (ValueError, SyntaxError):
                log.error("请求数据格式错误，无法解析")
                data = {}
        return data


# 创建全局请求管理器实例
request_manager = RequestManager()


def send_request(request_mode: str, request_url: str, request_data=None, 
                request_headers=None, token=None, platform=None, 
                files=None, timeout: tuple = (30, 60)) -> requests.Response:
    """
    发送HTTP请求的便捷函数
    
    Args:
        request_mode: 请求方法（GET/POST/PUT/DELETE）
        request_url: 请求URL路径
        request_data: 请求数据
        request_headers: 请求头
        token: 认证令牌
        platform: 平台类型（app/admin）
        files: 文件数据
        timeout: 超时时间，(连接超时, 读取超时)

    Returns:
        response: HTTP响应对象
    """
    return request_manager.send_request(
        request_mode=request_mode,
        request_url=request_url,
        request_data=request_data,
        request_headers=request_headers,
        token=token,
        platform=platform,
        files=files,
        timeout=timeout
    )


if __name__ == '__main__':
    # 示例用法
    # login_url = "/admin/login"
    # mode = "POST"
    # data = {"username": "wally", "password": "Aa123456"}
    # response = send_request(mode, login_url, data)
    # print(response.json())
    pass