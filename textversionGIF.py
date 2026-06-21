from moviepy import VideoFileClip, TextClip, CompositeVideoClip

# 1. 准备底纸：载入视频并截取、缩放
video = VideoFileClip("test.mp4").subclipped(3, 7).resized(width=480)

# 2. 准备贴纸：创建一个白色的文字贴纸
# （注意：默认需要使用电脑里自带的英文字体，比如 Arial）
txt_clip = TextClip(text="go deeply\n", font="C:/Windows/Fonts/arial.ttf",
                    font_size=30, color="white").with_position(("center", "bottom")).with_duration(4)

# 3. 🍔 组合图层：把文字盖在视频上
final_video = CompositeVideoClip([video, txt_clip])

# 4. 输出最终成果
final_video.write_gif("with_text3.gif", fps=10)
