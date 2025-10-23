#!/usr/bin/env python3
"""
彩色Logo演示脚本
展示如何创建不同风格的彩色Logo用于测试
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_gradient_logo():
    """创建渐变色Logo"""
    size = 200
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # 创建渐变背景
    for i in range(size):
        # 从红色渐变到蓝色
        r = int(255 * (1 - i / size))
        g = int(100 * (i / size))
        b = int(255 * (i / size))
        color = (r, g, b, 255)
        draw.line([(0, i), (size, i)], fill=color)
    
    # 创建圆形遮罩
    mask = Image.new('L', (size, size), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.ellipse((10, 10, size-10, size-10), fill=255)
    
    # 应用圆形遮罩
    img.putalpha(mask)
    
    # 添加文字
    try:
        font = ImageFont.truetype("arial.ttf", 36)
    except:
        font = ImageFont.load_default()
    
    text = "彩色"
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    x = (size - text_width) // 2
    y = (size - text_height) // 2
    
    # 白色文字带黑色描边
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx != 0 or dy != 0:
                draw.text((x+dx, y+dy), text, fill=(0, 0, 0, 255), font=font)
    draw.text((x, y), text, fill=(255, 255, 255, 255), font=font)
    
    filename = "gradient_logo.png"
    img.save(filename, "PNG")
    print(f"渐变色Logo已创建: {filename}")
    return filename

def create_rainbow_logo():
    """创建彩虹色Logo"""
    size = 200
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # 彩虹色带
    colors = [
        (255, 0, 0, 255),    # 红
        (255, 127, 0, 255),  # 橙
        (255, 255, 0, 255),  # 黄
        (0, 255, 0, 255),    # 绿
        (0, 0, 255, 255),    # 蓝
        (75, 0, 130, 255),   # 靛
        (148, 0, 211, 255),  # 紫
    ]
    
    center = size // 2
    for i, color in enumerate(colors):
        radius = center - 10 - i * 8
        if radius > 0:
            bbox = (center - radius, center - radius, center + radius, center + radius)
            draw.ellipse(bbox, fill=color)
    
    # 中心白色区域
    inner_radius = 50
    inner_bbox = (center - inner_radius, center - inner_radius, 
                  center + inner_radius, center + inner_radius)
    draw.ellipse(inner_bbox, fill=(255, 255, 255, 255))
    
    # 添加星形
    import math
    star_points = []
    for i in range(10):
        angle = i * 36  # 每36度一个点
        if i % 2 == 0:
            # 外点
            radius = 30
        else:
            # 内点
            radius = 15
        x = center + int(radius * math.cos(math.radians(angle - 90)))
        y = center + int(radius * math.sin(math.radians(angle - 90)))
        star_points.append((x, y))
    
    draw.polygon(star_points, fill=(255, 215, 0, 255))  # 金色星星
    
    filename = "rainbow_logo.png"
    img.save(filename, "PNG")
    print(f"彩虹色Logo已创建: {filename}")
    return filename

def create_corporate_logo():
    """创建企业风格Logo"""
    size = 200
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # 现代企业蓝色背景
    draw.ellipse((10, 10, size-10, size-10), fill=(41, 128, 185, 255))
    
    # 添加白色几何图形
    center = size // 2
    
    # 绘制三角形
    triangle_points = [
        (center, center - 30),
        (center - 25, center + 15),
        (center + 25, center + 15)
    ]
    draw.polygon(triangle_points, fill=(255, 255, 255, 255))
    
    # 绘制圆形
    circle_radius = 8
    draw.ellipse((center - circle_radius, center + 25 - circle_radius,
                  center + circle_radius, center + 25 + circle_radius),
                 fill=(255, 255, 255, 255))
    
    filename = "corporate_logo.png"
    img.save(filename, "PNG")
    print(f"企业风格Logo已创建: {filename}")
    return filename

def main():
    print("=" * 50)
    print("彩色Logo演示 - 创建不同风格的测试Logo")
    print("=" * 50)
    
    logos = []
    
    # 创建不同风格的Logo
    logos.append(create_gradient_logo())
    logos.append(create_rainbow_logo())
    logos.append(create_corporate_logo())
    
    print("\n" + "=" * 50)
    print("所有演示Logo已创建完成！")
    print("您可以在二维码生成器中使用这些Logo测试彩色效果：")
    for logo in logos:
        print(f"- {logo}")
    print("\n建议：")
    print("1. 先尝试关闭'为Logo添加白色背景'选项，查看纯彩色效果")
    print("2. 然后开启白色背景选项，对比可读性差异")
    print("3. 调整Logo大小比例，找到最佳平衡点")
    print("=" * 50)

if __name__ == "__main__":
    main()
