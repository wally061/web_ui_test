# -*- coding:utf-8 -*-
# @Date：2026/4/2 15:00
# @Author：wally

import os
import subprocess
import argparse
from common.log import log


def run_tests(parallel=False, workers=4, report_dir="./allure-results", test_file=None, headless=False):
    """
    运行测试用例
    :param parallel: 是否并行运行
    :param workers: 并行运行的进程数
    :param report_dir: Allure 报告目录
    :param test_file: 测试文件路径，默认运行所有测试
    :param headless: 是否使用无头模式运行测试
    :return:
    """
    log.info(f"开始运行测试，无头模式：{headless}")
    
    # 构建 pytest 命令
    cmd = ["pytest"]
    
    # 添加 Allure 报告参数
    cmd.extend(["--alluredir", report_dir])
    
    # 添加无头模式参数
    if headless:
        cmd.append("--headless")
        log.info("启用无头模式")
    
    # 添加并行测试参数
    if parallel:
        cmd.extend(["-n", str(workers)])
        log.info(f"启用并行测试，进程数：{workers}")
    
    # 添加测试文件路径
    if test_file:
        cmd.append(test_file)
    else:
        cmd.append("./testcases")
    
    # 执行命令
    log.info(f"执行命令：{' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        log.info("测试执行完成")
        log.info(f"标准输出：{result.stdout}")
        
        # 生成 Allure 报告
        generate_report(report_dir)
        
        return 0
    except subprocess.CalledProcessError as e:
        log.exception(f"测试执行失败！错误信息：{e.stderr}")
        return e.returncode


def generate_report(report_dir="./allure-results", output_dir="./allure-report"):
    """
    生成 Allure 报告
    :param report_dir: Allure 报告数据目录
    :param output_dir: Allure 报告输出目录
    :return:
    """
    log.info("开始生成 Allure 报告")
    
    # 构建 allure 命令
    cmd = ["allure", "generate", report_dir, "-o", output_dir, "--clean"]
    
    # 执行命令
    log.info(f"执行命令：{' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        log.info("Allure 报告生成完成")
        log.info(f"报告路径：{os.path.abspath(output_dir)}")
        return 0
    except subprocess.CalledProcessError as e:
        log.exception(f"生成 Allure 报告失败！错误信息：{e.stderr}")
        return e.returncode


def main():
    """
    主函数
    :return:
    """
    # 解析命令行参数
    parser = argparse.ArgumentParser(description="运行测试用例")
    parser.add_argument("-p", "--parallel", action="store_true", help="是否并行运行测试")
    parser.add_argument("-w", "--workers", type=int, default=4, help="并行运行的进程数")
    parser.add_argument("-r", "--report-dir", default="./allure-results", help="Allure 报告目录")
    parser.add_argument("-t", "--test-file", help="测试文件路径")
    parser.add_argument("--headless", action="store_true", default=False, help="是否使用无头模式运行测试")
    
    args = parser.parse_args()
    
    # 运行测试
    run_tests(
        parallel=args.parallel,
        workers=args.workers,
        report_dir=args.report_dir,
        test_file=args.test_file,
        headless=args.headless
    )


if __name__ == "__main__":
    main()
