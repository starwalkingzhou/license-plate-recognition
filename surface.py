import tkinter as tk
from tkinter import filedialog
import requests
from PIL import Image, ImageTk
import tool
import cv2

# 全局变量
srcPath = ""
pictureName = ""
tempPicturePath = "./tempPicture/"
outputPicturePath = "./outputPicture/"
baiduAIAccessToken = '24.5d22f3f43aaeee80c6bcaafdb72b093c.2592000.1533119124.282335-11475678'
API_KEY = 'OjVUgZBXdzIAy5vUp0rwwNkE'
SECRET_KEY = 'SPY6dQnaNtqhXOBz7FnlZfbtWPyQ7WOI'

# 获取百度ai的access_token


# 改变图片大小
def resize(w_box, h_box, pil_image):
    w, h = pil_image.size
    f1 = 1.0 * w_box / w
    f2 = 1.0 * h_box / h
    factor = min([f1, f2])
    width = int(w * factor)
    height = int(h * factor)
    return pil_image.resize((width, height), Image.LANCZOS)

# 窗口设置
window = tk.Tk()
window.title('车牌自动识别系统')
window.geometry('1000x700')

# 背景颜色
window.configure(bg='#f0f0f0')


# 显示原始图像的canvas
canvas_pic = tk.Canvas(window, width=700, height=600, bg='#ffffff', highlightthickness=1, relief='ridge')
canvas_pic.pack(side='right', padx=10, pady=10)

# 图片选择函数
def printcoords():
    File = filedialog.askopenfilename(parent=window, title='请选择一张图片')
    global srcPath
    srcPath = File
    src = Image.open(File)
    resizePic = resize(700, 600, src)
    filename = ImageTk.PhotoImage(resizePic)
    canvas_pic.image = filename  # keep reference of your image
    canvas_pic.create_image(350, 300, image=filename)
    # 选择图片后立即调用定位和识别
    location()

# 显示定位的车牌的canvas
canvas_plate = tk.Canvas(window, width=200, height=50, bg='#ffffff', highlightthickness=1, relief='ridge')
canvas_plate.place(x=10, y=320)

# 定位调用函数




# 识别结果显示框
var_returnMsg = tk.StringVar()
var_returnMsg.set("识别结果图片")
l = tk.Label(window,
    textvariable=var_returnMsg,
    font=('Arial', 12),  # 字体和字体大小
    width=18, height=4,  # 标签长宽
    bg='#f0f0f0',        # 背景色
    fg='#333333'         # 字体颜色
)
l.place(x=20, y=470)

# 识别说明


# 识别调用函数


# 选择图片按钮
btn_choosePic = tk.Button(window, text='选择图片', command=printcoords, font=('Arial', 12), bg='#007bff', fg='white', width=15)
btn_choosePic.place(x=40, y=190)

# 定位说明
label_location = tk.Label(window, text="定位结果:", font=('Arial', 14, 'bold'), bg='#f0f0f0')
label_location.place(x=20, y=280)

window.mainloop()