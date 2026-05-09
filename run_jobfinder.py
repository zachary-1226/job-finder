#!/usr/bin/env python
"""智能求职招聘平台启动入口"""
import os
import sys


def main():
    """本地服务启动与管理"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
    
    # 检测是否为 runserver 启动命令，若是则输出个性化启动提示
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        print("\n==================================================")
        print("Zachary 的本地服务已启动，一切正常...")
        print("==================================================\n")
        
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "无法导入 Django。请确保已安装 Django 并正确配置了 Python 环境变量，或激活了虚拟环境。"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
