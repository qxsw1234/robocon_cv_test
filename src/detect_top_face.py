import cv2
import numpy as np
import os

#图片选择
image_list = [f"cube_{i:02d}.jpg" for i in range(1,4)]
for image_name in image_list:
    print(f"\n 正在处理：{image_name}")

    #图片读取
    image_path = f"data/{image_name}"
    img = cv2.imread(image_path)

    if img is None:
        print(f"错误，无法读取")
        print(f"当前工作目录是：{os.getcwd()}")
        continue 

    print("图片读取成功")


    #BGR转HSV
    hsv_img = cv2.cvtColor (img,cv2.COLOR_BGR2HSV)

    #偏白色的规则
    lower_white = np.array([0,0,140])
    upper_white = np.array([180,80,255])
    mask_white = cv2.inRange(hsv_img,lower_white,upper_white)
    #偏蓝色的规则
    lower_blue = np.array([95,50,80])
    upper_blue = np.array([135,255,255])
    mask_blue = cv2.inRange(hsv_img,lower_blue,upper_blue)
    #偏红色的规则
    lower_red1 = np.array([0,120,70])
    upper_red1 = np.array([10,255,255])
    mask_red1 = cv2.inRange(hsv_img,lower_red1,upper_red1)
    
    lower_red2 = np.array([170,120,70])
    upper_red2 = np.array([180,255,255])
    mask_red2 = cv2.inRange(hsv_img,lower_red2,upper_red2)    
    #合并红色
    mask_red=cv2.bitwise_or(mask_red1,mask_red2)
    #合并
    mask_temp = cv2.bitwise_or(mask_white,mask_blue)
    mask = cv2.bitwise_or(mask_temp,mask_red)
    
    #寻找轮廓 
    contours,hierarchy = cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    #COPY一个图
    img_all_contours = img.copy()
    img_final_result = img.copy()

    # ##分析每个轮廓的面积
    # print("分析每个轮廓的面积")
    # for i, contour in enumerate(contours):  #编号，面积
    #     area = cv2.contourArea(contour)  #计算面积
    #     print(f"第{i}个轮廓的面积是：{area}")  #输出编号，面积##

    #遍历所有轮廓
    for contour in contours:
        area = cv2.contourArea(contour)

        #面积筛选
        if 80000< area <300000:

            #形状筛选
            perimeter = cv2.arcLength(contour, True)  #计算周长
            approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)  #拉直

            #判断点数
            if len(approx) == 4 :
                print(f"成功锁定四边形，面积为:{area}")

            #拟合
                cv2.drawContours(img_final_result,[approx],-1,(0,255,0),4)

    #替换路径
    result_name = image_name.replace(".jpg","_result.jpg")
    save_path = f"output/{result_name}"

    #保存结果
    cv2.imwrite(save_path,img_final_result)
    print(f"处理完成，结果保存至:{save_path}")
    
    cv2.imshow(f"Mask Result - {image_name}", mask)  #显示二值图像
    # cv2.imshow ("1",img)  #显示原图
    cv2.imshow (f"Final Target - {image_name}",img_final_result)   #红色轮廓
    cv2.waitKey(0)
    cv2.destroyAllWindows()