#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Word转Markdown工具
支持将.docx文件转换为Markdown格式
"""

import os
import sys
import argparse
from pathlib import Path
import mammoth
import re


class WordToMarkdown:
    """Word转Markdown转换器"""
    
    def __init__(self, output_dir=None, extract_images=True):
        """
        初始化转换器
        
        Args:
            output_dir: 输出目录，默认为源文件同目录
            extract_images: 是否提取图片
        """
        self.output_dir = output_dir
        self.extract_images = extract_images
    
    def convert_file(self, docx_path):
        """
        转换单个Word文件
        
        Args:
            docx_path: Word文件路径
            
        Returns:
            转换后的Markdown文件路径
        """
        docx_path = Path(docx_path)
        
        if not docx_path.exists():
            raise FileNotFoundError(f"文件不存在: {docx_path}")
        
        if docx_path.suffix.lower() != '.docx':
            raise ValueError(f"不是有效的Word文档: {docx_path}")
        
        # 确定输出路径
        # 转换文件名：大写并替换空格为下划线
        output_filename = docx_path.stem.upper().replace(' ', '_')
        
        if self.output_dir:
            output_dir = Path(self.output_dir)
            output_dir.mkdir(parents=True, exist_ok=True)
            md_path = output_dir / f"{output_filename}.md"
        else:
            md_path = docx_path.parent / f"{output_filename}.md"
        
        # 创建图片目录
        if self.extract_images:
            img_dir = md_path.parent / f"{output_filename}_images"
            img_dir.mkdir(exist_ok=True)
        else:
            img_dir = None
        
        # 转换文档
        print(f"正在转换: {docx_path.name}")
        
        with open(docx_path, 'rb') as docx_file:
            # 自定义样式映射 - 将Word标题转换为Markdown井号格式
            # 支持英文和中文标题样式
            style_map = """
            p[style-name='Heading 1'] => h1:fresh
            p[style-name='Heading 2'] => h2:fresh
            p[style-name='Heading 3'] => h3:fresh
            p[style-name='Heading 4'] => h4:fresh
            p[style-name='Heading 5'] => h5:fresh
            p[style-name='Heading 6'] => h6:fresh
            p[style-name='标题 1'] => h1:fresh
            p[style-name='标题 2'] => h2:fresh
            p[style-name='标题 3'] => h3:fresh
            p[style-name='标题 4'] => h4:fresh
            p[style-name='标题 5'] => h5:fresh
            p[style-name='标题 6'] => h6:fresh
            p[style-name='heading 1'] => h1:fresh
            p[style-name='heading 2'] => h2:fresh
            p[style-name='heading 3'] => h3:fresh
            p[style-name='heading 4'] => h4:fresh
            p[style-name='heading 5'] => h5:fresh
            p[style-name='heading 6'] => h6:fresh
            """
            
            # 图片处理函数
            image_index = [0]
            
            def convert_image(image):
                image_index[0] += 1
                
                if not self.extract_images or not img_dir:
                    return {}
                
                # 获取图片扩展名
                extension = image.content_type.split('/')[-1]
                if extension == 'jpeg':
                    extension = 'jpg'
                
                # 保存图片
                image_filename = f"image_{image_index[0]:03d}.{extension}"
                image_path = img_dir / image_filename
                
                with open(image_path, 'wb') as image_dest:
                    image_dest.write(image.read())
                
                # 返回相对路径
                relative_path = f"{img_dir.name}/{image_filename}"
                return {"src": relative_path}
            
            # 执行转换 - 先转为HTML
            result = mammoth.convert_to_html(
                docx_file,
                style_map=style_map,
                convert_image=mammoth.images.img_element(convert_image) if self.extract_images else None
            )
            
            html_content = result.value
            
            # 将HTML转换为Markdown
            markdown_content = self._html_to_markdown(html_content)
            
            # 清理和优化Markdown
            markdown_content = self._clean_markdown(markdown_content)
            
            # 保存Markdown文件
            with open(md_path, 'w', encoding='utf-8') as md_file:
                md_file.write(markdown_content)
            
            # 显示警告信息
            if result.messages:
                print(f"  警告信息:")
                for message in result.messages:
                    print(f"    - {message}")
            
            print(f"  ✓ 转换完成: {md_path.name}")
            
            # 删除空的图片目录
            if self.extract_images and img_dir and img_dir.exists():
                if not any(img_dir.iterdir()):
                    img_dir.rmdir()
            
            return md_path
    
    def _html_to_markdown(self, html_content):
        """
        将HTML转换为Markdown格式
        
        Args:
            html_content: HTML内容
            
        Returns:
            Markdown格式内容
        """
        content = html_content
        
        # 转换标题（h1-h6）
        for i in range(6, 0, -1):
            content = re.sub(
                rf'<h{i}[^>]*>(.*?)</h{i}>',
                lambda m: '\n' + '#' * i + ' ' + re.sub(r'<[^>]+>', '', m.group(1)).strip() + '\n',
                content,
                flags=re.DOTALL
            )
        
        # 转换粗体（去除首尾空格以确保正确渲染）
        content = re.sub(r'<strong>(.*?)</strong>', lambda m: f'**{m.group(1).strip()}**', content, flags=re.DOTALL)
        content = re.sub(r'<b>(.*?)</b>', lambda m: f'**{m.group(1).strip()}**', content, flags=re.DOTALL)
        
        # 转换斜体（去除首尾空格以确保正确渲染）
        content = re.sub(r'<em>(.*?)</em>', lambda m: f'*{m.group(1).strip()}*', content, flags=re.DOTALL)
        content = re.sub(r'<i>(.*?)</i>', lambda m: f'*{m.group(1).strip()}*', content, flags=re.DOTALL)
        
        # 转换删除线（去除首尾空格以确保正确渲染）
        content = re.sub(r'<del>(.*?)</del>', lambda m: f'~~{m.group(1).strip()}~~', content, flags=re.DOTALL)
        content = re.sub(r'<s>(.*?)</s>', lambda m: f'~~{m.group(1).strip()}~~', content, flags=re.DOTALL)
        
        # 转换代码
        content = re.sub(r'<code>(.*?)</code>', r'`\1`', content, flags=re.DOTALL)
        
        # 转换链接
        content = re.sub(r'<a[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', r'[\2](\1)', content, flags=re.DOTALL)
        
        # 转换图片
        content = re.sub(r'<img[^>]*src=["\']([^"\']+)["\'][^>]*alt=["\']([^"\']*)["\'][^>]*/?>', r'![\2](\1)', content)
        content = re.sub(r'<img[^>]*alt=["\']([^"\']*)["\'][^>]*src=["\']([^"\']+)["\'][^>]*/?>', r'![\1](\2)', content)
        content = re.sub(r'<img[^>]*src=["\']([^"\']+)["\'][^>]*/?>', r'![](\1)', content)
        
        # 转换无序列表
        content = re.sub(r'<ul[^>]*>', '\n', content)
        content = re.sub(r'</ul>', '\n', content)
        content = re.sub(r'<li[^>]*>(.*?)</li>', lambda m: '- ' + m.group(1).strip() + '\n', content, flags=re.DOTALL)
        
        # 转换有序列表
        content = re.sub(r'<ol[^>]*>', '\n', content)
        content = re.sub(r'</ol>', '\n', content)
        
        # 转换段落
        content = re.sub(r'<p[^>]*>(.*?)</p>', lambda m: '\n' + m.group(1).strip() + '\n', content, flags=re.DOTALL)
        
        # 转换换行
        content = re.sub(r'<br\s*/?>', '\n', content)
        
        # 转换引用
        content = re.sub(r'<blockquote[^>]*>(.*?)</blockquote>', lambda m: '\n> ' + m.group(1).strip().replace('\n', '\n> ') + '\n', content, flags=re.DOTALL)
        
        # 转换水平线
        content = re.sub(r'<hr\s*/?>', '\n---\n', content)
        
        # 移除其他HTML标签
        content = re.sub(r'<[^>]+>', '', content)
        
        # 解码HTML实体
        content = content.replace('&lt;', '<')
        content = content.replace('&gt;', '>')
        content = content.replace('&amp;', '&')
        content = content.replace('&quot;', '"')
        content = content.replace('&#39;', "'")
        content = content.replace('&nbsp;', ' ')
        
        return content
    
    def _clean_markdown(self, content):
        """
        清理和优化Markdown内容
        
        Args:
            content: 原始Markdown内容
            
        Returns:
            清理后的内容
        """
        # 移除多余的空行（超过2个连续空行）
        content = re.sub(r'\n{3,}', '\n\n', content)
        
        # 确保标题前后有空行
        content = re.sub(r'([^\n])\n(#{1,6} )', r'\1\n\n\2', content)
        content = re.sub(r'(#{1,6} .+)\n([^\n#])', r'\1\n\n\2', content)
        
        # 清理行尾空格
        content = re.sub(r' +\n', '\n', content)
        
        # 确保文件以换行符结尾
        if not content.endswith('\n'):
            content += '\n'
        
        return content
    
    def convert_directory(self, dir_path, recursive=False):
        """
        转换目录中的所有Word文件
        
        Args:
            dir_path: 目录路径
            recursive: 是否递归处理子目录
            
        Returns:
            成功转换的文件列表
        """
        dir_path = Path(dir_path)
        
        if not dir_path.is_dir():
            raise NotADirectoryError(f"不是有效的目录: {dir_path}")
        
        # 查找所有.docx文件
        if recursive:
            docx_files = list(dir_path.rglob('*.docx'))
        else:
            docx_files = list(dir_path.glob('*.docx'))
        
        # 过滤临时文件
        docx_files = [f for f in docx_files if not f.name.startswith('~$')]
        
        if not docx_files:
            print(f"在目录 {dir_path} 中未找到Word文档")
            return []
        
        print(f"找到 {len(docx_files)} 个Word文档")
        
        converted_files = []
        failed_files = []
        
        for docx_file in docx_files:
            try:
                md_path = self.convert_file(docx_file)
                converted_files.append(md_path)
            except Exception as e:
                print(f"  ✗ 转换失败: {docx_file.name}")
                print(f"    错误: {str(e)}")
                failed_files.append((docx_file, str(e)))
        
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
        description='Word转Markdown工具 - 将.docx文件转换为Markdown格式',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 转换单个文件
  python word_to_md.py document.docx
  
  # 转换目录中的所有文件
  python word_to_md.py ./documents/ -r
  
  # 指定输出目录
  python word_to_md.py document.docx -o ./output/
  
  # 不提取图片
  python word_to_md.py document.docx --no-images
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
    converter = WordToMarkdown(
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

