# Word转Markdown工具

一个简单易用的Word文档转Markdown格式的Python脚本。

## 功能特性

- ✅ 支持.docx格式转换为Markdown
- ✅ 保留文档结构（标题、段落、列表等）
- ✅ **标准Markdown格式**：使用井号（#）表示标题层级
- ✅ 自动提取并保存图片
- ✅ 支持批量转换
- ✅ 支持递归处理子目录
- ✅ 自动清理和优化Markdown格式
- ✅ 中英文标题样式支持
- ✅ 输出文件名自动转大写，空格转下划线

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本用法

**转换单个文件：**
```bash
python word_to_md.py document.docx
```

**转换目录中的所有Word文档：**
```bash
python word_to_md.py ./documents/
```

### 高级选项

**递归处理子目录：**
```bash
python word_to_md.py ./documents/ -r
```

**指定输出目录：**
```bash
python word_to_md.py document.docx -o ./output/
```

**不提取图片：**
```bash
python word_to_md.py document.docx --no-images
```

### 参数说明

- `input`: 输入文件或目录路径（必需）
- `-o, --output`: 指定输出目录（可选，默认为源文件同目录）
- `-r, --recursive`: 递归处理子目录（可选）
- `--no-images`: 不提取图片（可选）

## 输出说明

- Markdown文件将保存为与原文件同名的`.md`文件
- 如果文档包含图片，将创建一个`{文件名}_images`目录存放图片
- 图片在Markdown中使用相对路径引用

## 代码使用示例

你也可以在Python代码中直接使用转换器：

```python
from word_to_md import WordToMarkdown

# 创建转换器实例
converter = WordToMarkdown(
    output_dir='./output',  # 输出目录
    extract_images=True     # 是否提取图片
)

# 转换单个文件
converter.convert_file('document.docx')

# 转换目录
converter.convert_directory('./documents/', recursive=True)
```

## 注意事项

- 仅支持`.docx`格式（不支持旧版`.doc`格式）
- 转换质量取决于源Word文档的格式规范程度
- 复杂的表格和特殊格式可能无法完美转换
- 建议转换前检查Word文档格式是否正确

## 技术说明

本工具使用[mammoth](https://github.com/mwilliamson/python-mammoth)库进行转换，该库专注于将Word文档转换为简洁的HTML/Markdown格式，而不是试图精确重现所有格式细节。

## 许可证

MIT License

