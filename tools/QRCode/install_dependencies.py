#!/usr/bin/env python3
"""
依赖包安装脚本
帮助解决可能的版本冲突问题
"""

import subprocess
import sys
import os

def run_command(command, description):
    """运行命令并显示结果"""
    print(f"\n{description}...")
    print(f"执行命令: {command}")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ 成功")
            if result.stdout:
                print(result.stdout)
        else:
            print("❌ 失败")
            if result.stderr:
                print(f"错误信息: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 执行失败: {e}")
        return False
    
    return True

def main():
    print("=" * 50)
    print("二维码生成器 - 依赖包安装脚本")
    print("=" * 50)
    
    # 检查Python版本
    python_version = sys.version_info
    print(f"Python版本: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version < (3, 7):
        print("❌ 错误: 需要Python 3.7或更高版本")
        return
    
    # 升级pip
    run_command("python -m pip install --upgrade pip", "升级pip")
    
    # 尝试安装Pillow
    print("\n" + "=" * 30)
    print("安装Pillow...")
    
    pillow_commands = [
        "pip install Pillow>=9.0.0",
        "pip install Pillow",
        "pip install --only-binary=all Pillow"
    ]
    
    pillow_installed = False
    for cmd in pillow_commands:
        if run_command(cmd, f"尝试安装Pillow"):
            pillow_installed = True
            break
    
    if not pillow_installed:
        print("❌ 无法安装Pillow，请手动安装")
        return
    
    # 尝试安装qrcode
    print("\n" + "=" * 30)
    print("安装qrcode...")
    
    qrcode_commands = [
        "pip install qrcode[pil]>=7.3.1",
        "pip install qrcode[pil]",
        "pip install qrcode"
    ]
    
    qrcode_installed = False
    for cmd in qrcode_commands:
        if run_command(cmd, f"尝试安装qrcode"):
            qrcode_installed = True
            break
    
    if not qrcode_installed:
        print("❌ 无法安装qrcode，请手动安装")
        return
    
    # 验证安装
    print("\n" + "=" * 30)
    print("验证安装...")
    
    try:
        import PIL
        print(f"✅ Pillow已安装，版本: {PIL.__version__}")
    except ImportError:
        print("❌ Pillow未正确安装")
        return
    
    try:
        import qrcode
        print(f"✅ qrcode已安装，版本: {qrcode.__version__}")
    except ImportError:
        print("❌ qrcode未正确安装")
        return
    
    print("\n" + "=" * 50)
    print("✅ 所有依赖包安装成功！")
    print("现在可以运行二维码生成器了:")
    print("python qr_generator.py")
    print("=" * 50)

if __name__ == "__main__":
    main()
