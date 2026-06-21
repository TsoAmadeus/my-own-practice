from moviepy import VideoFileClip

# 1. 载入视频
clip = VideoFileClip("test.mp4")

# 2. 提取前 5 秒片段，缩小宽度（注意这里换成了新版本的语法）
sub_clip = clip.subclipped(3, 7).resized(width=480)

# 3. 输出 GIF
sub_clip.write_gif("second_test.gif", fps=10)
