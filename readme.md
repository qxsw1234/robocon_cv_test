# 四川大学川山甲战队 Robocon 视觉组预备考核

## 1.个人信息

姓名：曹哲明

年级专业：测控技术与仪器大二

是否有编程基础：有，学过python,c++,opencv,yolo,ros,mediapipe等

自我介绍：你好，我是2024级测控技术与仪器专业曹哲明，我的QQ号是2741326161。我有过opencv和yolo的基础。去年通过了RC战队视觉组的预备队员考核，但因为时间冲突和要经常去望江放弃了正式队员的考核，下半年我就要搬到望江校区，时间方面会宽裕一点，所以今年我想再试试。我学过python和C++，ros是我去年准备参加正式队员考核的时候学过一部分。今年参加了一个大创项目，主要是用mediapipe来进行人体动作实时检测，同时利用videcoding做了一个微信小程序，我是项目的主要负责人，项目的代码部分基本上都是我来开发的。对机械和硬件我都了解一点，机械学过CAD和SW，并且通过了auto CAD的中级工程师认证。电控部分我学过stm单片机，会画PCB板子。目前正在准备嵌赛，主要是做一个边缘部署的缺陷检测装置。这就是我的一个简单的自我介绍，谢谢你耐心看到这:smile::heart::heart::heart:

---

## 2.科学上网

![屏幕截图 2026-05-17 161847](readme.assets/屏幕截图 2026-05-17 161847.png)

![屏幕截图 2026-05-17 161931](readme.assets/屏幕截图 2026-05-17 161931.png)

---

## 3.AI工具的使用

![屏幕截图 2026-05-17 162638](readme.assets/屏幕截图 2026-05-17 162638.png)

![屏幕截图 2026-05-17 163229](readme.assets/屏幕截图 2026-05-17 163229.png)

---

## 4.Git使用记录

### 4.1 配置 Git 用户信息

首先在终端中检查 Git 是否安装成功：

```bash
git --version
```

终端显示：

```
git version 2.45.1.windows.1
```

说明 Git 已经安装成功。

随后配置 Git 用户名和邮箱：

```
git config --global user.name "曹哲明"
git config --global user.email "2741326161@qq.com"
```

使用以下命令检查配置结果：

```
git config --global --list
```

结果中显示了：

```
user.name=曹哲明
user.email=2741326161@qq.com
```

说明 Git 用户信息配置成功。

### 4.2 初始化本地仓库

进入项目文件夹后，使用以下命令初始化 Git 仓库：

```
git init
```

然后使用：

```
git status
```

查看当前文件状态。此时可以看到 `data/`、`output/`、`src/`、`readme.md`、`requirements.txt` 等文件处于未跟踪状态。

### 4.3 添加文件并提交

使用以下命令将项目中的全部文件添加到暂存区：

```
git add .
```

再次查看状态：

```
git status
```

可以看到相关文件已经进入待提交状态。

随后进行第一次提交：

```
git commit -m "完成视觉组考核项目初始提交"
```

提交完成后，再次使用：

```
git status
```

终端显示：

```
nothing to commit, working tree clean
```

说明本地提交已经完成。

### 4.4 创建 GitHub 仓库并连接远程仓库

我在 GitHub 上新建了一个远程仓库，仓库地址为：

```
https://github.com/qxsw1234/robocon_cv_test
```

然后在本地终端中使用以下命令连接远程仓库：

```
git remote add origin https://github.com/qxsw1234/robocon_cv_test.git
```

使用以下命令检查远程仓库是否连接成功：

```
git remote -v
```

终端显示：

```
origin  https://github.com/qxsw1234/robocon_cv_test.git (fetch)
origin  https://github.com/qxsw1234/robocon_cv_test.git (push)
```

说明本地仓库已经成功连接到 GitHub 远程仓库。

### 4.5 推送代码到 GitHub

最后使用以下命令将本地代码推送到 GitHub：

```
git push -u origin master
```

推送成功后，GitHub 仓库页面中可以看到项目文件，包括：

- `data/`
- `output/`
- `src/`
- `readme.md`
- `requirements.txt`

至此，完成了本次考核中的 Git / GitHub 版本管理流程

---

## 5. CV 任务思路

本次视觉任务的目标是识别图片中正方体方块的顶面区域，并在结果图中用明显线条框出顶面轮廓。我的实现方法采用传统图像处理方法，没有使用深度学习模型，主要使用 OpenCV 完成颜色分割、轮廓提取和四边形筛选。

### 5.1 整体思路

我观察到图片中正方体顶面的颜色和背景之间存在一定差异，因此选择使用 HSV 颜色空间进行颜色分割。相比直接在 BGR 颜色空间中处理，HSV 更适合按照颜色特征筛选目标区域。

整体处理流程如下：

1. 读取 `data/` 文件夹中的三张原始图片；
2. 将图片从 BGR 颜色空间转换为 HSV 颜色空间；
3. 分别设置偏白色、偏蓝色、偏红色的 HSV 阈值；
4. 使用 `cv2.inRange()` 生成不同颜色区域的二值掩膜；
5. 将多个颜色掩膜合并，得到可能属于正方体顶面的候选区域；
6. 使用 `cv2.findContours()` 提取候选区域轮廓；
7. 根据轮廓面积筛选掉过小或过大的无关区域；
8. 使用 `cv2.approxPolyDP()` 对轮廓进行多边形拟合；
9. 如果拟合结果为四边形，则认为它可能是正方体顶面；
10. 使用 `cv2.drawContours()` 在原图上用绿色线条画出检测结果；
11. 将处理后的图片保存到 `output/` 文件夹中。

### 5.2 颜色分割方法

程序首先将原图从 BGR 转换为 HSV：

```python
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
```

然后分别设置白色、蓝色和红色的 HSV 阈值范围。由于红色在 HSV 中分布在色相轴的两端，所以我将红色分成两段进行提取：

```
lower_red1 = np.array([0,120,70])
upper_red1 = np.array([10,255,255])

lower_red2 = np.array([170,120,70])
upper_red2 = np.array([180,255,255])
```

之后使用 `cv2.bitwise_or()` 将白色、蓝色和红色的掩膜合并，得到最终的候选区域：

```
mask_temp = cv2.bitwise_or(mask_white, mask_blue)
mask = cv2.bitwise_or(mask_temp, mask_red)
```

这样可以让程序同时识别多种颜色的顶面区域，提高对不同图片的适应能力。

### 5.3 轮廓提取与筛选

得到二值掩膜后，使用 OpenCV 提取轮廓：

```
contours, hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
```

由于图像中可能存在噪声和其他干扰区域，所以我没有直接绘制所有轮廓，而是先根据面积进行筛选：

```
if 80000 < area < 300000:
```

这个条件可以过滤掉面积太小的噪声区域，也可以排除面积过大的背景区域。

接着对轮廓进行多边形拟合：

```
perimeter = cv2.arcLength(contour, True)
approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)
```

如果拟合后的多边形有 4 个顶点，则认为它符合正方体顶面近似为四边形的特征：

```
if len(approx) == 4:
    cv2.drawContours(img_final_result, [approx], -1, (0,255,0), 4)
```

最终程序会在原图上用绿色线条框出识别到的顶面区域。

### 5.4 运行结果

程序会依次处理以下三张图片：

- `cube_01.jpg`
- `cube_02.jpg`
- `cube_03.jpg`

处理后的结果保存在 `output/` 文件夹中：

- `cube_01_result.jpg`
- `cube_02_result.jpg`
- `cube_03_result.jpg`

![cube_01_result](readme.assets/cube_01_result.jpg)

![cube_02_result](readme.assets/cube_02_result.jpg)

![cube_03_result](readme.assets/cube_03_result.jpg)

---

## 6. 问题与反思

### 6.1 遇到的问题

在完成本次视觉组预备考核的过程中，我主要遇到了以下几个问题。

首先是 Python 和 OpenCV 环境配置问题。刚开始运行程序时，终端提示 OpenCV 需要 NumPy，但 NumPy 导入失败，出现了 DLL load failed 相关报错。这个问题导致程序无法正常读取和处理图片。

其次是图片路径问题。最开始读取图片时，需要确保代码运行目录和 `data/` 文件夹的位置对应。如果运行目录不正确，`cv2.imread()` 就会读取失败，返回 `None`，导致后续图像处理无法进行。

第三个问题是 HSV 颜色阈值的选择。由于不同图片中的光照条件、阴影和颜色深浅不同，固定的 HSV 阈值不一定能完美适配所有图片。如果阈值设置过窄，可能会漏掉一部分顶面区域；如果阈值设置过宽，又可能会把背景或其他颜色区域识别进去。

第四个问题是轮廓筛选。通过颜色分割得到的二值图像中可能会包含一些无关区域，因此不能直接绘制所有轮廓。我需要通过面积范围和四边形拟合来筛选目标区域。但是面积阈值也需要根据图片大小和目标大小不断调试。

最后是 Git 和 GitHub 的使用问题。之前对 Git 的完整流程不够熟悉，这次通过实际操作完成了从本地初始化仓库、提交代码到推送 GitHub 的过程，对版本管理有了更直观的认识。

### 6.2 排查和解决方法

针对环境配置问题，我通过查看终端报错信息，确认问题出在 NumPy 依赖上。之后重新检查 Python 环境，并在当前虚拟环境中安装或修复相关依赖，使 OpenCV 能够正常调用 NumPy。

针对图片路径问题，我在代码中加入了判断：

```python
if img is None:
    print(f"错误，无法读取")
    print(f"当前工作目录是：{os.getcwd()}")
    continue
```

这样当图片读取失败时，可以直接输出当前工作目录，方便判断是不是路径写错或者运行位置不正确。

针对颜色阈值问题，我将图片从 BGR 转换到 HSV 颜色空间，然后分别对白色、蓝色和红色设置阈值范围。红色在 HSV 中分布在两端，因此我将红色分成两个范围进行提取，最后再将多个颜色掩膜合并。

针对误检和漏检问题，我使用了面积筛选和四边形筛选。首先通过 `cv2.contourArea()` 计算轮廓面积，过滤掉过小或过大的区域；然后使用 `cv2.approxPolyDP()` 对轮廓进行多边形拟合，只保留顶点数为 4 的轮廓作为候选顶面。

针对 Git 使用问题，我按照以下流程完成了版本管理：

```
git init
git add .
git commit -m "完成视觉组考核项目初始提交"
git remote add origin https://github.com/qxsw1234/robocon_cv_test.git
git push -u origin master
```

通过这个过程，我初步掌握了 Git 本地仓库创建、代码提交和远程仓库推送的基本操作。

### 6.3 不足与改进方向

虽然目前程序可以识别并框出部分正方体顶面，但仍然存在一些不足。

第一，目前主要依赖固定 HSV 阈值进行颜色分割，鲁棒性还不够强。当图片光照变化较大时，识别效果可能会下降。

第二，目前面积筛选阈值是根据现有图片手动调试得到的，如果更换图片尺寸或者目标距离发生变化，可能需要重新调整面积范围。

第三，目前程序只根据颜色、面积和四边形顶点数进行判断，筛选条件还比较简单。如果背景中出现颜色相近且形状类似的区域，可能会产生误检。

第四，目前没有加入形态学处理，例如开运算、闭运算等。如果二值图像中存在噪声点或目标区域内部有空洞，轮廓提取结果可能会受到影响。

后续如果继续改进，我可以从以下几个方面入手：

1. 加入形态学开运算和闭运算，减少噪声并填补目标区域空洞；
2. 根据轮廓的长宽比、凸性、位置等特征进一步筛选目标；
3. 针对不同图片动态调整 HSV 阈值，而不是完全使用固定阈值；
4. 加入中间过程图像保存，例如 mask 图像，方便在报告中展示调试过程；
5. 尝试半自动方法，在自动检测结果不准确时，通过人工修正顶点提高最终结果质量。

通过这次考核，我对 OpenCV 图像处理的基本流程有了初步理解，也熟悉了 Markdown 文档记录、Python 环境配置和 Git 版本管理等工程开发流程。虽然目前实现还比较基础，但已经完成了从读取图片、颜色分割、轮廓提取到结果保存的完整流程。