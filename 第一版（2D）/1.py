import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 生成立体爱心点云
theta = np.linspace(0, np.pi, 100)        # 纬度
phi = np.linspace(0, 2 * np.pi, 100)      # 经度
theta, phi = np.meshgrid(theta, phi)

# 爱心的三维参数方程
r = 1 - np.sin(theta)  # 控制心形的鼓起程度
x = r * np.sin(theta) * np.cos(phi)
y = r * np.sin(theta) * np.sin(phi)
z = r * np.cos(theta)

# 拉伸/缩放调整，让它更像立体爱心
x *= 16
y *= 16
z *= 13

# 绘图
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x, y, z, c=theta, cmap='plasma', s=1)  # 小点可视化


ax.axis('off')
ax.set_box_aspect([1, 1, 1])  # 保持立体比例
plt.show()
