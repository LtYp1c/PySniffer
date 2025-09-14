#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
网络数据包抓取与分析程序主入口
"""

from controllers.app_controller import AppController

if __name__ == "__main__":
    # 创建应用控制器并运行
    controller = AppController()
    exit_code = controller.run()
    exit(exit_code)