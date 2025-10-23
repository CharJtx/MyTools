#!/usr/bin/env python3
"""
创建示例Logo的脚本
用于测试二维码生成器的Logo功能
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_sample_logo():
    """创建一个彩色的示例Logo"""
    
    # 创建一个200x200的透明图片
    size = 200
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # 创建渐变效果的彩色背景
    center = size // 2
    
    # 绘制多个同心圆创建渐变效果
    colors = [
        (255, 99, 132, 255),   # 粉红色
        (54, 162, 235, 255),   # 蓝色
        (255, 205, 86, 255),   # 黄色
        (75, 192, 192, 255),   # 青色
    ]
    
    # 绘制彩色同心圆
    for i, color in enumerate(colors):
        radius = (size // 2 - 20) - (i * 15)
        if radius > 0:
            bbox = (center - radius, center - radius, center + radius, center + radius)
            draw.ellipse(bbox, fill=color)
    
    # 在中心绘制一个白色圆形作为文字背景
    inner_radius = 40
    inner_bbox = (center - inner_radius, center - inner_radius, 
                  center + inner_radius, center + inner_radius)
    draw.ellipse(inner_bbox, fill=(255, 255, 255, 255))
    
    # 添加彩色文字
    try:
        # 尝试使用系统字体
        font = ImageFont.truetype("arial.ttf", 28)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 28)
        except:
            try:
                # Windows系统字体
                font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 28)
            except:
                # 使用默认字体
                font = ImageFont.load_default()
    
    text = "QR"
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    x = (size - text_width) // 2
    y = (size - text_height) // 2
    
    # 绘制彩色文字
    draw.text((x, y), text, fill=(52, 73, 94, 255), font=font)
    
    # 添加一些装饰性元素
    # 绘制小圆点
    for i in range(8):
        angle = i * 45  # 每45度一个点
        import math
        dot_x = center + int(60 * math.cos(math.radians(angle)))
        dot_y = center + int(60 * math.sin(math.radians(angle)))
        dot_color = colors[i % len(colors)]
        draw.ellipse((dot_x-3, dot_y-3, dot_x+3, dot_y+3), fill=dot_color)
    
    # 保存图片
    filename = "sample_logo.png"
    img.save(filename, "PNG")
    print(f"彩色示例Logo已创建: {filename}")
    print(f"文件位置: {os.path.abspath(filename)}")
    print("这是一个彩色Logo，用于测试二维码生成器的彩色Logo功能")
    
    return filename

if __name__ == "__main__":
    create_sample_logo()
