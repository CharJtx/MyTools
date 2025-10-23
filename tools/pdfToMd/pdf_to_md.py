#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
PDF转Markdown工具
支持将.pdf文件转换为Markdown格式
"""

import os
import sys
import argparse
from pathlib import Path
import re
import fitz  # PyMuPDF


class PDFToMarkdown:
    """PDF转Markdown转换器"""
    
    def __init__(self, output_dir=None, extract_images=True):
        """
        初始化转换器
        
        Args:
            output_dir: 输出目录，默认为源文件同目录
            extract_images: 是否提取图片
        """
        self.output_dir = output_dir
        self.extract_images = extract_images
    
    def convert_file(self, pdf_path):
        """
        转换单个PDF文件
        
        Args:
            pdf_path: PDF文件路径
            
        Returns:
            转换后的Markdown文件路径
        """
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"文件不存在: {pdf_path}")
        
        if pdf_path.suffix.lower() != '.pdf':
            raise ValueError(f"不是有效的PDF文档: {pdf_path}")
        
        # 确定输出路径
        # 转换文件名：大写并替换空格为下划线
        output_filename = pdf_path.stem.upper().replace(' ', '_')
        
        if self.output_dir:
            output_dir = Path(self.output_dir)
            output_dir.mkdir(parents=True, exist_ok=True)
            md_path = output_dir / f"{output_filename}.md"
        else:
            md_path = pdf_path.parent / f"{output_filename}.md"
        
        # 创建图片目录
        if self.extract_images:
            img_dir = md_path.parent / f"{output_filename}_images"
            img_dir.mkdir(exist_ok=True)
        else:
            img_dir = None
        
        # 转换文档
        print(f"正在转换: {pdf_path.name}")
        
        try:
            # 打开PDF文档
            doc = fitz.open(pdf_path)
            markdown_content = []
            image_index = 0
            
            # 遍历每一页
            for page_num in range(len(doc)):
                page = doc[page_num]
                
                # 提取文本块
                blocks = page.get_text("dict")["blocks"]
                
                for block in blocks:
                    # 处理文本块
                    if block.get("type") == 0:  # 文本块
                        block_text = self._extract_block_text(block)
                        if block_text.strip():
                            # 尝试识别标题
                            formatted_text = self._format_text_block(block, block_text)
                            markdown_content.append(formatted_text)
                    
                    # 处理图片块
                    elif block.get("type") == 1 and self.extract_images:  # 图片块
                        image_index += 1
                        img_path = self._extract_image(
                            page, block, image_index, img_dir, output_filename
                        )
                        if img_path:
                            relative_path = f"{img_dir.name}/{img_path.name}"
                            markdown_content.append(f"\n![]({relative_path})\n")
            
            # 如果启用了图片提取，单独提取所有图片
            if self.extract_images:
                image_index = self._extract_all_images(
                    doc, img_dir, output_filename, image_index
                )
            
            doc.close()
            
            # 合并内容
            full_content = '\n'.join(markdown_content)
            
            # 清理和优化Markdown
            full_content = self._clean_markdown(full_content)
            
            # 保存Markdown文件
            with open(md_path, 'w', encoding='utf-8') as md_file:
                md_file.write(full_content)
            
            print(f"  ✓ 转换完成: {md_path.name}")
            
            # 删除空的图片目录
            if self.extract_images and img_dir and img_dir.exists():
                if not any(img_dir.iterdir()):
                    img_dir.rmdir()
            
            return md_path
            
        except Exception as e:
            raise Exception(f"转换PDF时出错: {str(e)}")
    
    def _extract_block_text(self, block):
        """
        从文本块中提取文本
        
        Args:
            block: PDF文本块
            
        Returns:
            提取的文本
        """
        text_parts = []
        
        for line in block.get("lines", []):
            line_text = ""
            for span in line.get("spans", []):
                text = span.get("text", "")
                
                # 检查文本样式
                flags = span.get("flags", 0)
                is_bold = flags & 2**4  # 粗体标志
                is_italic = flags & 2**1  # 斜体标志
                
                # 应用Markdown格式
                if is_bold and is_italic:
                    text = f"***{text}***"
                elif is_bold:
                    text = f"**{text}**"
                elif is_italic:
                    text = f"*{text}*"
                
                line_text += text
            
            if line_text.strip():
                text_parts.append(line_text)
        
        return '\n'.join(text_parts)
    
    def _format_text_block(self, block, text):
        """
        格式化文本块，识别标题等
        
        Args:
            block: PDF文本块
            text: 提取的文本
            
        Returns:
            格式化后的Markdown文本
        """
        # 获取第一个span的字体大小作为参考
        first_span = None
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                first_span = span
                break
            if first_span:
                break
        
        if not first_span:
            return text + '\n'
        
        font_size = first_span.get("size", 12)
        flags = first_span.get("flags", 0)
        is_bold = flags & 2**4
        
        # 根据字体大小和粗体判断是否为标题
        # 这是一个启发式方法，可能需要根据实际PDF调整
        if font_size >= 20:
            return f"\n# {text.strip()}\n"
        elif font_size >= 18:
            return f"\n## {text.strip()}\n"
        elif font_size >= 16:
            return f"\n### {text.strip()}\n"
        elif font_size >= 14 and is_bold:
            return f"\n#### {text.strip()}\n"
        elif font_size >= 13 and is_bold:
            return f"\n##### {text.strip()}\n"
        else:
            return text + '\n'
    
    def _extract_image(self, page, block, image_index, img_dir, base_name):
        """
        从块中提取图片
        
        Args:
            page: PDF页面对象
            block: 图片块
            image_index: 图片索引
            img_dir: 图片保存目录
            base_name: 基础文件名
            
        Returns:
            保存的图片路径
        """
        if not img_dir:
            return None
        
        try:
            # 获取图片的xref
            if "image" in block:
                xref = block["image"]
            else:
                return None
            
            # 提取图片
            base_image = page.parent.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            
            # 保存图片
            image_filename = f"image_{image_index:03d}.{image_ext}"
            image_path = img_dir / image_filename
            
            with open(image_path, "wb") as img_file:
                img_file.write(image_bytes)
            
            return image_path
            
        except Exception as e:
            print(f"    警告: 提取图片失败 - {str(e)}")
            return None
    
    def _extract_all_images(self, doc, img_dir, base_name, start_index=0):
        """
        提取PDF中的所有图片
        
        Args:
            doc: PDF文档对象
            img_dir: 图片保存目录
            base_name: 基础文件名
            start_index: 起始索引
            
        Returns:
            最终图片索引
        """
        if not img_dir:
            return start_index
        
        image_index = start_index
        
        try:
            # 遍历所有页面
            for page_num in range(len(doc)):
                page = doc[page_num]
                image_list = page.get_images()
                
                for img in image_list:
                    try:
                        xref = img[0]
                        base_image = doc.extract_image(xref)
                        image_bytes = base_image["image"]
                        image_ext = base_image["ext"]
                        
                        # 检查图片是否已存在（通过大小判断）
                        image_size = len(image_bytes)
                        existing = False
                        
                        if img_dir.exists():
                            for existing_img in img_dir.glob(f"*.{image_ext}"):
                                if existing_img.stat().st_size == image_size:
                                    existing = True
                                    break
                        
                        if not existing:
                            image_index += 1
                            image_filename = f"image_{image_index:03d}.{image_ext}"
                            image_path = img_dir / image_filename
                            
                            with open(image_path, "wb") as img_file:
                                img_file.write(image_bytes)
                    
                    except Exception as e:
                        continue
            
        except Exception as e:
            print(f"    警告: 批量提取图片时出错 - {str(e)}")
        
        return image_index
    
    def _clean_markdown(self, content):
        """
        清理和优化Markdown内容
        
        Args:
            content: 原始Markdown内容
            
        Returns:
            清理后的内容
        """
        # 移除多余的空行（超过2个连续空行）
        content = re.sub(r'\n{4,}', '\n\n\n', content)
        
        # 确保标题前后有空行
        content = re.sub(r'([^\n])\n(#{1,6} )', r'\1\n\n\2', content)
        content = re.sub(r'(#{1,6} .+)\n([^\n#])', r'\1\n\n\2', content)
        
        # 清理行尾空格
        content = re.sub(r' +\n', '\n', content)
        
        # 修复连续的格式标记
        content = re.sub(r'\*\*\s+\*\*', ' ', content)
        content = re.sub(r'\*\s+\*', ' ', content)
        
        # 确保文件以换行符结尾
        if not content.endswith('\n'):
            content += '\n'
        
        return content
    
    def convert_directory(self, dir_path, recursive=False):
        """
        转换目录中的所有PDF文件
        
        Args:
            dir_path: 目录路径
            recursive: 是否递归处理子目录
            
        Returns:
            成功转换的文件列表
        """
        dir_path = Path(dir_path)
        
        if not dir_path.is_dir():
            raise NotADirectoryError(f"不是有效的目录: {dir_path}")
        
        # 查找所有.pdf文件
        if recursive:
            pdf_files = list(dir_path.rglob('*.pdf'))
        else:
            pdf_files = list(dir_path.glob('*.pdf'))
        
        if not pdf_files:
            print(f"在目录 {dir_path} 中未找到PDF文档")
            return []
        
        print(f"找到 {len(pdf_files)} 个PDF文档")
        
        converted_files = []
        failed_files = []
        
        for pdf_file in pdf_files:
            try:
                md_path = self.convert_file(pdf_file)
                converted_files.append(md_path)
            except Exception as e:
                print(f"  ✗ 转换失败: {pdf_file.name}")
                print(f"    错误: {str(e)}")
                failed_files.append((pdf_file, str(e)))
        
        # 显示摘要
        print("\n" + "="*50)
        print(f"转换完成: {len(converted_files)} 成功, {len(failed_files)} 失败")
        
        if failed_files:
            print("\n失败的文件:")
            for file, error in failed_files:
                print(f"  - {file.name}: {error}")
        
        return converted_files


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='PDF转Markdown工具 - 将.pdf文件转换为Markdown格式',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 转换单个文件
  python pdf_to_md.py document.pdf
  
  # 转换目录中的所有文件
  python pdf_to_md.py ./documents/ -r
  
  # 指定输出目录
  python pdf_to_md.py document.pdf -o ./output/
  
  # 不提取图片
  python pdf_to_md.py document.pdf --no-images
        """
    )
    
    parser.add_argument(
        'input',
        help='输入文件或目录路径'
    )
    
    parser.add_argument(
        '-o', '--output',
        dest='output_dir',
        help='输出目录（默认为源文件同目录）'
    )
    
    parser.add_argument(
        '-r', '--recursive',
        action='store_true',
        help='递归处理子目录'
    )
    
    parser.add_argument(
        '--no-images',
        action='store_true',
        help='不提取图片'
    )
    
    args = parser.parse_args()
    
    # 创建转换器
    converter = PDFToMarkdown(
        output_dir=args.output_dir,
        extract_images=not args.no_images
    )
    
    input_path = Path(args.input)
    
    try:
        if input_path.is_file():
            # 转换单个文件
            converter.convert_file(input_path)
        elif input_path.is_dir():
            # 转换目录
            converter.convert_directory(input_path, recursive=args.recursive)
        else:
            print(f"错误: 路径不存在: {input_path}")
            sys.exit(1)
    except Exception as e:
        print(f"错误: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()

