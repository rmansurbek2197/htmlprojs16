from tkinter import *
from pygame import mixer

root = Tk()
root.title("Video va Audio Player")

def play_music():
    mixer.init()
    mixer.music.load("music.mp3")
    mixer.music.play()

def stop_music():
    mixer.music.stop()

def play_video():
    import os
    os.system("start video.mp4")

button_frame = Frame(root)
button_frame.pack()

play_button = Button(button_frame, text="Play Music", command=play_music)
play_button.pack(side=LEFT)

stop_button = Button(button_frame, text="Stop Music", command=stop_music)
stop_button.pack(side=LEFT)

video_button = Button(button_frame, text="Play Video", command=play_video)
video_button.pack(side=LEFT)

root.mainloop()