import tkinter #导入窗口库
import random #随机库
from PIL import Image, ImageTk
import time

def all_pick(pick_catalogue, pick_number):#提取一整个文件夹下的文件
    assets = []#获取文件列表
    for x in range(1,pick_number + 1):
        assets.append(pick_catalogue + str(x) + ".png")#寻找文件
    return assets#返回文件

#创建窗口
WP = tkinter.Tk()
WP.config(bg="black")
WP.attributes("-transparentcolor", "black") #背景透明
WP.overrideredirect(True) #去除窗口边框
WP.state("zoomed") #窗口最大化
WP.lower()#将窗口固定在最下层

# 创建 Canvas
canvas = tkinter.Canvas(WP, bg="black", highlightthickness=0)
canvas.pack(fill="both", expand=True)

particle = all_pick("particle/spring/petal", 3) #提取文件

particle_object = [] #每个元素为{"id":, "x":, "y":, "vx":, "vy":, "img_index":, "rotate":}
tk_image = 0
def create_particle():
    img = random.choice(particle)  # 随机选一张图
    pil_image = Image.open(img)
    tk_image = ImageTk.PhotoImage(pil_image)

    # 初始位置：屏幕顶部随机 x，y 从屏幕外开始（比如 -20 到 -100）
    x = random.randint(0, 1920)# 从上方不同高度出现
    vx = random.uniform(-1, 1)  # 水平飘动速度
    vy = random.uniform(1, 3)  # 下落速度
    rotation = random.uniform(0, 360) #初始旋转
    v_rotate = random.uniform(0, 20) #旋转速度

    # 在 Canvas 上创建图片对象，得到 ID
    pid = canvas.create_image(x, 0, image=tk_image, anchor="center")

    # 保存花瓣信息
    particle_object.append({
        "id": pid,
        "x": x,
        "y": 0,
        "vx": vx,
        "vy": vy,
        "img": tk_image, # 保留图片引用防止被回收
        "rotation": rotation,
        "v_rotate": v_rotate
    })

def update():
    if random.uniform(0,1) <= 0.1:
        create_particle()

    del_list = []
    for x in particle_object:
        x["x"] += x["vx"]
        x["y"] += x["vy"]

        if x["y"] >= 1400:
            canvas.delete(x["id"])
            del_list.append(x)
        else:
            canvas.coords(x["id"], x["x"], x["y"])

    for x in del_list:
        particle_object.remove(x)

    WP.image = tk_image #赋值
    WP.after(30, update)

update()
WP.mainloop()