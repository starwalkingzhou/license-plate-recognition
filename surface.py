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
def get_access_token():
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {"grant_type": "client_credentials", "client_id": API_KEY, "client_secret": SECRET_KEY}
    return str(requests.post(url, params=params).json().get("access_token"))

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
def location():
    global tempPicturePath
    global outputPicturePath
    global pictureName
    pictureName = srcPath.split('/')[-1]
    src = cv2.imread(srcPath)
    afterPreProcess = tool.preProcess(src)
    contours, hierarchy = cv2.findContours(afterPreProcess, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    rect = tool.getRect(contours)
    if len(rect) != 1:
        print('最小包围矩形有：', len(rect), '系统无法识别')
    else:
        Rotation_M = tool.getRotation_M(rect[0])
        rotatePic = tool.rotateSrc(src, Rotation_M)
        cv2.imwrite(tempPicturePath + pictureName, rotatePic)
        src = cv2.imread(tempPicturePath + pictureName)
        afterPreProcess = tool.preProcess(src)
        contours, hierarchy = cv2.findContours(afterPreProcess, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        rect = tool.getRect(contours)
        if len(rect) != 1:
            print('最小包围矩形有：', len(rect), '系统无法识别')
        else:
            result = tool.cutSrcByRect(src, rect[0], -5)
            cv2.imwrite(outputPicturePath + pictureName, result)
            print(pictureName, "成功定位到车牌")
            src = Image.open(outputPicturePath + pictureName)
            resizePic = resize(200, 50, src)
            filename = ImageTk.PhotoImage(resizePic)
            canvas_plate.image = filename
            canvas_plate.create_image(100, 25, image=filename)
            # 定位完成后立即调用识别函数
            recognition()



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
label_recognition = tk.Label(window, text="车牌识别结果:", font=('Arial', 14, 'bold'), bg='#f0f0f0')
label_recognition.place(x=20, y=440)

# 识别调用函数
def recognition():
    global baiduAIAccessToken
    global outputPicturePath
    global pictureName
    result = tool.getCarNumberByBaiDuAI(get_access_token(), outputPicturePath + pictureName)
    if 'error_code' in result:
        print("--------  " + outputPicturePath + pictureName)
        print("!!!!错误：百度ai识别失败，错误信息为", result)
    else:
        print("--------  " + outputPicturePath + pictureName)
        print("颜色：" + result['words_result']['color'])
        print("号码：" + result['words_result']['number'])
        var_returnMsg.set(result['words_result']['color'] + "  " + result['words_result']['number'])

# 选择图片按钮
btn_choosePic = tk.Button(window, text='选择图片', command=printcoords, font=('Arial', 12), bg='#007bff', fg='white', width=15)
btn_choosePic.place(x=40, y=190)

# 定位说明
label_location = tk.Label(window, text="定位结果:", font=('Arial', 14, 'bold'), bg='#f0f0f0')
label_location.place(x=20, y=280)

window.mainloop()