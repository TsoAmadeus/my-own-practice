import os

# 让 os 工具去扫描当前所在文件夹（点号 . 代表当前目录）里的所有东西
file_list = os.listdir(".")

# 把扫描到的名单打印到屏幕上
print(file_list)
