# 故障排除指南

## 常见问题及解决方案

### 1. 依赖包安装失败

#### 问题描述
```
× Getting requirements to build wheel did not run successfully.
│ exit code: 1
```

#### 解决方案

**方法1: 使用自动安装脚本**
```bash
python install_dependencies.py
```

**方法2: 手动安装（推荐）**
```bash
# 升级pip
pip install --upgrade pip

# 安装Pillow
pip install Pillow

# 安装qrcode
pip install qrcode[pil]
```

**方法3: 使用conda（如果您使用Anaconda）**
```bash
conda install pillow
conda install -c conda-forge qrcode
```

**方法4: 使用预编译包**
```bash
pip install --only-binary=all Pillow
pip install --only-binary=all qrcode[pil]
```

### 2. Python版本问题

#### 检查Python版本
```bash
python --version
```

#### 要求
- Python 3.7 或更高版本
- 如果版本过低，请从 [Python官网](https://www.python.org/downloads/) 下载最新版本

### 3. 权限问题

#### Windows
- 以管理员身份运行命令提示符
- 或使用用户安装模式：
```bash
pip install --user Pillow qrcode[pil]
```

#### Linux/Mac
```bash
sudo pip install Pillow qrcode[pil]
```

### 4. 网络问题

#### 使用国内镜像源
```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple Pillow qrcode[pil]
```

或
```bash
pip install -i https://pypi.douban.com/simple Pillow qrcode[pil]
```

### 5. 虚拟环境问题

#### 创建虚拟环境
```bash
# 创建虚拟环境
python -m venv qr_env

# 激活虚拟环境
# Windows:
qr_env\Scripts\activate
# Linux/Mac:
source qr_env/bin/activate

# 安装依赖
pip install Pillow qrcode[pil]
```

### 6. 程序运行错误

#### 检查依赖是否正确安装
```bash
python -c "import PIL; print('Pillow版本:', PIL.__version__)"
python -c "import qrcode; print('qrcode版本:', qrcode.__version__)"
```

#### 常见错误及解决

**错误: No module named 'tkinter'**
- 解决方案: 安装tkinter（通常Python自带）
- Ubuntu/Debian: `sudo apt-get install python3-tk`
- CentOS/RHEL: `sudo yum install tkinter`

**错误: 字体相关错误**
- 解决方案: 程序会自动使用系统默认字体，无需担心

### 7. 性能问题

#### 二维码生成慢
- 减小二维码大小设置（5-10）
- 使用较小的Logo图片
- 关闭其他占用资源的程序

#### 内存不足
- 关闭其他程序
- 重启计算机
- 使用较小的图片文件

### 8. 二维码扫描问题

#### 二维码无法扫描
- 减小Logo大小比例（0.1-0.2）
- 增加二维码大小设置（15-20）
- 确保二维码有足够的对比度
- 检查URL格式是否正确

### 9. 图片格式问题

#### 支持的Logo格式
- PNG (.png) - 推荐
- JPEG (.jpg, .jpeg)
- GIF (.gif)
- BMP (.bmp)

#### 图片处理建议
- 使用PNG格式的Logo
- 确保Logo有透明背景
- 图片分辨率建议200x200像素左右

## 获取帮助

如果以上方法都无法解决问题，请：

1. 检查错误信息的具体内容
2. 确认您的操作系统和Python版本
3. 尝试在命令行中运行程序以查看详细错误信息
4. 记录错误信息以便进一步诊断

## 系统要求

- **操作系统**: Windows 7+, macOS 10.12+, Ubuntu 16.04+
- **Python**: 3.7 或更高版本
- **内存**: 至少 2GB RAM
- **磁盘空间**: 至少 100MB 可用空间
