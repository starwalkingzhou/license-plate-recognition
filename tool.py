
import cv2
import numpy as np
import json
import base64
import requests
import os
from urllib.parse import quote
from PIL import Image

# 参数设定
# 车牌面积范围
MIN_AREA = 7000
MAX_AREA = 200000
# 车牌宽高比值
MIN_RATE = 2.6
MAX_RATE = 3.6
# 蓝色范围
lower_blue = np.array([100, 110, 110])
upper_blue = np.array([130, 255, 255])
# 黄色范围 （暂时没有用到）
lower_yellow = np.array([15, 55, 55])
upper_yellow = np.array([50, 255, 255])

# 检查文件大小


# 图片压缩



# 函数返回灰度化的图像，经过处理，车牌与背景分割出来


# 过滤掉一些不符合要求地轮廓，返回轮廓的最小包围矩形


# 通过minAreaRect得到旋转角度


# 将原图进行旋转



# 根据矩形在原图裁剪图片
# src 原图  rect 最小包围矩形 padding 缩小矩形范围
def getCarNumberByBaiDuAI(access_token, picturePath):
    # 构建请求URL
    url = "https://aip.baidubce.com/rest/2.0/ocr/v1/license_plate"
    url = url + "?access_token=" + access_token

    # 设置请求头
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
    }

    if not check_file_size(picturePath):
        print("图片文件大小超过限制，需要压缩。")
        compress_image(picturePath, picturePath)
    else:
        print("图片文件大小符合要求。")

    # 读取图片文件并进行Base64编码
    f = open(picturePath, 'rb')
    img = base64.b64encode(f.read())

    params = {"image": img}

    # 发送POST请求
    response = requests.post(url, data=params, headers=headers)

    # 解析响应内容
    result = response.json()
    return result
# 识别车牌号 调用百度车牌识别API

#
