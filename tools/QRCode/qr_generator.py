import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import qrcode
from PIL import Image, ImageTk
import os
from io import BytesIO

class QRCodeGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("二维码生成器 - 带Logo")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # 设置样式
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
        
    def setup_ui(self):
        # 主标题
        title_label = tk.Label(
            self.root, 
            text="二维码生成器", 
            font=("微软雅黑", 24, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # 创建主框架
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # 左侧控制面板
        control_frame = tk.LabelFrame(
            main_frame, 
            text="设置", 
            font=("微软雅黑", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50',
            padx=15,
            pady=15
        )
        control_frame.pack(side='left', fill='y', padx=(0, 10))
        
        # URL输入
        tk.Label(
            control_frame, 
            text="URL地址:", 
            font=("微软雅黑", 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=(0, 5))
        
        self.url_entry = tk.Entry(
            control_frame, 
            width=30, 
            font=("微软雅黑", 10),
            relief='solid',
            bd=1
        )
        self.url_entry.pack(fill='x', pady=(0, 15))
        self.url_entry.insert(0, "https://www.example.com")
        
        # Logo选择
        tk.Label(
            control_frame, 
            text="中心Logo:", 
            font=("微软雅黑", 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=(0, 5))
        
        logo_frame = tk.Frame(control_frame, bg='#f0f0f0')
        logo_frame.pack(fill='x', pady=(0, 15))
        
        self.logo_path_var = tk.StringVar()
        self.logo_entry = tk.Entry(
            logo_frame, 
            textvariable=self.logo_path_var,
            width=20, 
            font=("微软雅黑", 9),
            relief='solid',
            bd=1
        )
        self.logo_entry.pack(side='left', fill='x', expand=True)
        
        tk.Button(
            logo_frame, 
            text="选择", 
            command=self.select_logo,
            font=("微软雅黑", 9),
            bg='#3498db',
            fg='white',
            relief='flat',
            padx=10
        ).pack(side='right', padx=(5, 0))
        
        # 二维码大小设置
        tk.Label(
            control_frame, 
            text="二维码大小:", 
            font=("微软雅黑", 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=(0, 5))
        
        self.size_var = tk.IntVar(value=10)
        size_scale = tk.Scale(
            control_frame,
            from_=5,
            to=20,
            orient='horizontal',
            variable=self.size_var,
            font=("微软雅黑", 9),
            bg='#f0f0f0',
            highlightthickness=0
        )
        size_scale.pack(fill='x', pady=(0, 15))
        
        # Logo大小设置
        tk.Label(
            control_frame, 
            text="Logo大小比例:", 
            font=("微软雅黑", 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=(0, 5))
        
        self.logo_ratio_var = tk.DoubleVar(value=0.3)
        logo_scale = tk.Scale(
            control_frame,
            from_=0.1,
            to=0.5,
            resolution=0.05,
            orient='horizontal',
            variable=self.logo_ratio_var,
            font=("微软雅黑", 9),
            bg='#f0f0f0',
            highlightthickness=0
        )
        logo_scale.pack(fill='x', pady=(0, 15))
        
        # Logo背景选项
        self.logo_background_var = tk.BooleanVar(value=True)
        logo_bg_check = tk.Checkbutton(
            control_frame,
            text="为Logo添加白色背景",
            variable=self.logo_background_var,
            font=("微软雅黑", 9),
            bg='#f0f0f0',
            activebackground='#f0f0f0'
        )
        logo_bg_check.pack(anchor='w', pady=(0, 15))
        
        # 生成按钮
        generate_btn = tk.Button(
            control_frame,
            text="生成二维码",
            command=self.generate_qr,
            font=("微软雅黑", 12, "bold"),
            bg='#27ae60',
            fg='white',
            relief='flat',
            padx=20,
            pady=10
        )
        generate_btn.pack(fill='x', pady=(10, 0))
        
        # 保存按钮
        save_btn = tk.Button(
            control_frame,
            text="保存二维码",
            command=self.save_qr,
            font=("微软雅黑", 10),
            bg='#e67e22',
            fg='white',
            relief='flat',
            padx=15,
            pady=8
        )
        save_btn.pack(fill='x', pady=(10, 0))
        
        # 右侧预览区域
        preview_frame = tk.LabelFrame(
            main_frame, 
            text="预览", 
            font=("微软雅黑", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50',
            padx=15,
            pady=15
        )
        preview_frame.pack(side='right', fill='both', expand=True)
        
        # 预览画布
        self.preview_canvas = tk.Canvas(
            preview_frame,
            bg='white',
            relief='solid',
            bd=1
        )
        self.preview_canvas.pack(fill='both', expand=True)
        
        # 状态栏
        self.status_var = tk.StringVar(value="准备就绪")
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            relief='sunken',
            anchor='w',
            font=("微软雅黑", 9),
            bg='#ecf0f1'
        )
        status_bar.pack(side='bottom', fill='x')
        
        self.current_qr_image = None
        
    def select_logo(self):
        """选择Logo文件"""
        file_path = filedialog.askopenfilename(
            title="选择Logo图片",
            filetypes=[
                ("图片文件", "*.png *.jpg *.jpeg *.gif *.bmp"),
                ("PNG文件", "*.png"),
                ("JPEG文件", "*.jpg *.jpeg"),
                ("所有文件", "*.*")
            ]
        )
        if file_path:
            self.logo_path_var.set(file_path)
            self.status_var.set(f"已选择Logo: {os.path.basename(file_path)}")
    
    def generate_qr(self):
        """生成二维码"""
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("错误", "请输入URL地址")
            return
        
        try:
            # 创建二维码
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=self.size_var.get(),
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            # 创建二维码图片
            qr_image = qr.make_image(fill_color="black", back_color="white")
            
            # 如果有Logo，添加到中心
            logo_path = self.logo_path_var.get()
            if logo_path and os.path.exists(logo_path):
                qr_image = self.add_logo_to_qr(qr_image, logo_path)
            
            # 显示预览
            self.display_preview(qr_image)
            self.current_qr_image = qr_image
            self.status_var.set("二维码生成成功")
            
        except Exception as e:
            messagebox.showerror("错误", f"生成二维码时出错: {str(e)}")
            self.status_var.set("生成失败")
    
    def add_logo_to_qr(self, qr_image, logo_path):
        """在二维码中心添加彩色Logo"""
        try:
            # 打开Logo图片
            logo = Image.open(logo_path)
            
            # 转换二维码为RGBA模式以支持透明度
            if qr_image.mode != 'RGBA':
                qr_image = qr_image.convert('RGBA')
            
            # 计算Logo大小（基于二维码大小的比例）
            qr_width, qr_height = qr_image.size
            logo_size = int(min(qr_width, qr_height) * self.logo_ratio_var.get())
            
            # 调整Logo大小，保持宽高比和彩色
            logo_ratio = min(logo_size / logo.width, logo_size / logo.height)
            new_logo_width = int(logo.width * logo_ratio)
            new_logo_height = int(logo.height * logo_ratio)
            
            # 使用高质量重采样保持颜色
            logo_resized = logo.resize((new_logo_width, new_logo_height), Image.Resampling.LANCZOS)
            
            # 确保Logo有RGBA模式以处理透明度
            if logo_resized.mode != 'RGBA':
                logo_resized = logo_resized.convert('RGBA')
            
            # 根据用户选择决定是否添加白色背景
            if self.logo_background_var.get():
                # 创建一个稍大的白色背景区域（增强可读性）
                padding = 10  # 白色边框宽度
                bg_size = max(new_logo_width, new_logo_height) + padding * 2
                logo_bg = Image.new('RGBA', (bg_size, bg_size), (255, 255, 255, 255))
                
                # 将调整大小的Logo居中放置在背景上
                bg_x = (bg_size - new_logo_width) // 2
                bg_y = (bg_size - new_logo_height) // 2
                logo_bg.paste(logo_resized, (bg_x, bg_y), logo_resized if logo_resized.mode == 'RGBA' else None)
                
                # 计算Logo在二维码中的位置
                pos_x = (qr_width - bg_size) // 2
                pos_y = (qr_height - bg_size) // 2
                
                # 将Logo粘贴到二维码中心，保持透明度
                qr_image.paste(logo_bg, (pos_x, pos_y), logo_bg)
            else:
                # 直接使用彩色Logo，不添加白色背景
                pos_x = (qr_width - new_logo_width) // 2
                pos_y = (qr_height - new_logo_height) // 2
                
                # 直接将彩色Logo粘贴到二维码中心
                qr_image.paste(logo_resized, (pos_x, pos_y), logo_resized if logo_resized.mode == 'RGBA' else None)
            
            return qr_image
            
        except Exception as e:
            messagebox.showerror("错误", f"添加Logo时出错: {str(e)}")
            return qr_image
    
    def display_preview(self, qr_image):
        """在预览区域显示二维码"""
        # 调整图片大小以适应预览区域
        canvas_width = self.preview_canvas.winfo_width()
        canvas_height = self.preview_canvas.winfo_height()
        
        if canvas_width > 1 and canvas_height > 1:
            # 计算缩放比例
            img_width, img_height = qr_image.size
            scale = min(canvas_width / img_width, canvas_height / img_height) * 0.9
            
            new_width = int(img_width * scale)
            new_height = int(img_height * scale)
            
            # 缩放图片
            resized_image = qr_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # 转换为PhotoImage
            self.photo_image = ImageTk.PhotoImage(resized_image)
            
            # 清除画布并显示新图片
            self.preview_canvas.delete("all")
            x = (canvas_width - new_width) // 2
            y = (canvas_height - new_height) // 2
            self.preview_canvas.create_image(x, y, anchor='nw', image=self.photo_image)
    
    def save_qr(self):
        """保存二维码图片"""
        if not self.current_qr_image:
            messagebox.showwarning("警告", "请先生成二维码")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="保存二维码",
            defaultextension=".png",
            filetypes=[
                ("PNG文件", "*.png"),
                ("JPEG文件", "*.jpg"),
                ("所有文件", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.current_qr_image.save(file_path)
                messagebox.showinfo("成功", f"二维码已保存到: {file_path}")
                self.status_var.set(f"已保存: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("错误", f"保存文件时出错: {str(e)}")

def main():
    root = tk.Tk()
    app = QRCodeGenerator(root)
    
    # 绑定窗口大小改变事件
    def on_resize(event):
        if hasattr(app, 'current_qr_image') and app.current_qr_image:
            app.display_preview(app.current_qr_image)
    
    app.preview_canvas.bind('<Configure>', on_resize)
    
    root.mainloop()

if __name__ == "__main__":
    main()
