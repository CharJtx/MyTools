# MyTools - 实用工具集

这是一个包含多个实用Python工具的集合项目，旨在提高日常工作效率。

## 📦 工具列表

### 1. 📄 Word转Markdown工具 (wordToMd)

将Word文档（.docx）转换为Markdown格式的工具。

**主要特性：**
- ✅ 支持.docx格式转换
- ✅ 保留文档结构（标题、段落、列表等）
- ✅ 自动提取并保存图片
- ✅ 支持批量转换和递归处理子目录
- ✅ 输出文件名自动转大写，空格转下划线

**快速开始：**
```bash
cd wordToMd
pip install -r requirements.txt
python word_to_md.py document.docx
```

[查看详细文档](./wordToMd/README.md)

---

### 2. 📑 PDF转Markdown工具 (pdfToMd)

将PDF文档转换为Markdown格式的工具，支持智能识别标题和提取图片。

**主要特性：**
- ✅ 支持.pdf格式转换
- ✅ 智能识别标题层级
- ✅ 保留文本格式（粗体、斜体等）
- ✅ 自动提取并保存图片
- ✅ 支持批量转换和递归处理子目录

**快速开始：**
```bash
cd pdfToMd
pip install -r requirements.txt
python pdf_to_md.py document.pdf
```

[查看详细文档](./pdfToMd/README.md)

---

### 3. 🎨 二维码生成器 (QRCode)

功能强大的二维码生成工具，支持在中心添加彩色Logo。

**主要特性：**
- 🎯 URL转二维码
- 🖼️ 支持彩色中心Logo
- 🎨 美观的图形用户界面
- ⚙️ 可调节参数（大小、Logo比例等）
- 👀 实时预览
- 💾 保存为PNG或JPEG格式

**快速开始：**
```bash
cd QRCode
pip install -r requirements.txt
python qr_generator.py
```

[查看详细文档](./QRCode/README.md)

---

## 🚀 通用安装说明

### 环境要求
- Python 3.7 或更高版本
- pip 包管理器

### 安装步骤

1. **克隆项目**
   ```bash
   git clone <项目地址>
   cd tools
   ```

2. **选择需要的工具并安装依赖**
   ```bash
   # 进入对应工具目录
   cd wordToMd  # 或 pdfToMd 或 QRCode
   
   # 安装依赖
   pip install -r requirements.txt
   ```

3. **运行工具**
   ```bash
   # 按照各工具的使用说明运行
   ```

## 📖 使用场景

### Word/PDF转Markdown工具
- 📝 技术文档迁移到Markdown平台
- 📚 将Word/PDF文档转换为GitHub README
- 🌐 博客文章格式转换
- 📋 批量处理文档库

### 二维码生成器
- 🔗 生成带品牌Logo的营销二维码
- 📱 创建个性化名片二维码
- 🎫 活动门票和优惠券
- 📲 产品包装上的二维码

## 🛠️ 技术栈

- **Word转Markdown**: [mammoth](https://github.com/mwilliamson/python-mammoth)
- **PDF转Markdown**: [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/)
- **二维码生成**: [qrcode](https://github.com/lincolnloop/python-qrcode) + [Pillow](https://python-pillow.org/)

## 📋 项目结构

```
tools/
├── wordToMd/           # Word转Markdown工具
│   ├── word_to_md.py   # 主程序
│   ├── requirements.txt
│   └── README.md
├── pdfToMd/            # PDF转Markdown工具
│   ├── pdf_to_md.py    # 主程序
│   ├── requirements.txt
│   └── README.md
├── QRCode/             # 二维码生成器
│   ├── qr_generator.py # 主程序
│   ├── requirements.txt
│   └── README.md
└── README.md           # 本文件
```

## 📝 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这些工具！

## 📧 联系方式

如有问题或建议，请通过Issue与我们联系。

---

⭐ 如果这些工具对你有帮助，请给项目一个星标！

