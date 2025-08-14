import subprocess
import sys
import os
import tkinter as tk
from tkinter import filedialog

def combine_m4s_files(video_file, audio_file, output_file):
    """
    使用 ffmpeg 合并 .m4s 视频和音频文件到 .mp4 文件。
    :param video_file: .m4s 视频文件的路径。
    :param audio_file: .m4s 音频文件的路径。
    :param output_file: 输出 .mp4 文件的路径。
    """
    if not os.path.exists(video_file):
        print(f"错误：视频文件不存在：{video_file}")
        return
    if not os.path.exists(audio_file):
        print(f"错误：音频文件不存在：{audio_file}")
        return

    command = [
        'ffmpeg',
        '-i', video_file,
        '-i', audio_file,
        '-c:v', 'copy',
        '-c:a', 'copy',
        '-map', '0:v:0',
        '-map', '1:a:0',
        output_file
    ]

    print(f"正在执行命令：{' '.join(command)}")
    try:
        subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        print(f"文件合并成功：{output_file}")
    except subprocess.CalledProcessError as e:
        print(f"合并文件时发生错误：")
        print(f"标准输出：\n{e.stdout}")
        print(f"标准错误：\n{e.stderr}")
        print(f"返回码：{e.returncode}")
    except FileNotFoundError:
        print("错误：ffmpeg 未找到。请确保 ffmpeg 已安装并已添加到系统 PATH 环境变量中。")

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw() # 隐藏主窗口

    print("请选择视频文件 (.m4s 或其他视频格式)")
    video_path = filedialog.askopenfilename(
        title="选择视频文件",
        filetypes=[("视频文件", "*.m4s *.mp4 *.flv *.avi *.mov"), ("所有文件", "*.*")]
    )

    if not video_path:
        print("未选择视频文件，程序退出。")
        sys.exit(0)

    print("请选择音频文件 (.m4s 或其他音频格式)")
    audio_path = filedialog.askopenfilename(
        title="选择音频文件",
        filetypes=[("音频文件", "*.m4s *.mp3 *.aac *.flac *.wav"), ("所有文件", "*.*")]
    )

    if not audio_path:
        print("未选择音频文件，程序退出。")
        sys.exit(0)

    print("请选择输出MP4文件的保存位置和文件名")
    output_path = filedialog.asksaveasfilename(
        title="保存合并后的MP4文件为",
        defaultextension=".mp4",
        filetypes=[("MP4文件", "*.mp4"), ("所有文件", "*.*")]
    )

    if not output_path:
        print("未选择输出文件路径，程序退出。")
        sys.exit(0)

    combine_m4s_files(video_path, audio_path, output_path)


