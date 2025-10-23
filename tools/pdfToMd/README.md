# PDF转Markdown工具

一个简单易用的PDF文档转Markdown格式的Python脚本。

## 功能特性

- ✅ 支持.pdf格式转换为Markdown
- ✅ 保留文档结构（标题、段落等）
- ✅ **智能识别标题**：根据字体大小和样式自动识别标题层级
- ✅ **保留文本格式**：支持粗体、斜体等格式
- ✅ 自动提取并保存图片
- ✅ 支持批量转换
- ✅ 支持递归处理子目录
- ✅ 自动清理和优化Markdown格式
- ✅ 输出文件名自动转大写，空格转下划线

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本用法

**转换单个文件：**
```bash
python pdf_to_md.py document.pdf
```

**转换目录中的所有PDF文档：**
```bash
python pdf_to_md.py ./documents/
```

### 高级选项

**递归处理子目录：**
```bash
python pdf_to_md.py ./documents/ -r
```

**指定输出目录：**
```bash
python pdf_to_md.py document.pdf -o ./output/
```

**不提取图片：**
```bash
python pdf_to_md.py document.pdf --no-images
```

### 参数说明

- `input`: 输入文件或目录路径（必需）
- `-o, --output`: 指定输出目录（可选，默认为源文件同目录）
- `-r, --recursive`: 递归处理子目录（可选）
- `--no-images`: 不提取图片（可选）

## 输出说明

- Markdown文件将保存为与原文件同名的`.md`文件（文件名转大写，空格变下划线）
- 如果文档包含图片，将创建一个`{文件名}_images`目录存放图片
- 图片在Markdown中使用相对路径引用

### 文件名转换示例

| 原文件名 | 输出文件名 |
|---------|----------|
| `my document.pdf` | `MY_DOCUMENT.md` |
| `项目报告 2024.pdf` | `项目报告_2024.md` |
| `Meeting Notes.pdf` | `MEETING_NOTES.md` |

## 代码使用示例

你也可以在Python代码中直接使用转换器：

```python
from pdf_to_md import PDFToMarkdown

# 创建转换器实例
converter = PDFToMarkdown(
    output_dir='./output',  # 输出目录
    extract_images=True     # 是否提取图片
)

# 转换单个文件
converter.convert_file('document.pdf')

# 转换目录
converter.convert_directory('./documents/', recursive=True)
```

## 标题识别规则

脚本会根据以下规则智能识别标题：

- **字体大小 >= 20**：一级标题 `#`
- **字体大小 >= 18**：二级标题 `##`
- **字体大小 >= 16**：三级标题 `###`
- **字体大小 >= 14 + 粗体**：四级标题 `####`
- **字体大小 >= 13 + 粗体**：五级标题 `#####`

## 注意事项

- PDF格式复杂多样，转换质量取决于源PDF的结构
- 扫描版PDF（图片）无法提取文字，建议先进行OCR处理
- 复杂的表格和特殊布局可能无法完美转换
- 某些PDF可能有文本提取限制或加密，需要先解密

## 与Word转换工具的区别

- **Word转Markdown**：格式保留更好，标题识别更准确（基于样式）
- **PDF转Markdown**：适用范围更广，但格式识别相对启发式

## 技术说明

本工具使用[PyMuPDF (fitz)](https://pymupdf.readthedocs.io/)库进行PDF解析和内容提取。该库功能强大，性能优秀，支持提取文本、图片和格式信息。

## 许可证

MIT License

