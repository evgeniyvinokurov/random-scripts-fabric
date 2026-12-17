from pathlib import Path
import random
import os
import glob
from lib.VideoCutsAndJoin import VideoCutsAndJoin

from lib.eightball2 import EightBall2

from lib.randomio import RandomIO

from lib.musicle import Musicle

# get song by words
# cut song on pieces
# for one piece
## get bytes and find piece of video
# join all pieces together
# make sound video

from predefined_vars import video_folders_zhszh
from predefined_vars import music_folders
from predefined_vars import text_folders
from predefined_vars import seconds



folderOutput="./splits/videcutsandjoin/"
mode = "vert"

files = glob.glob(folderOutput + '*')
for f in files:
    os.remove(f)

dir_path = Path(folderOutput)
dir_path.mkdir(parents=True, exist_ok=True)

filesofvideos = []

for folder in video_folders_zhszh:
    filesofvideos.extend(RandomIO.files(folder, [".mp4", ".avi"]))


filesofmusic = []

for folder in music_folders:
    filesofmusic.extend(RandomIO.files(folder, [".mp3", ".m4a"]))

txtString = ""

for folder in text_folders:
    txtString += " " + RandomIO.getTextBytesFromTextDir(folder)

e8 = EightBall2(txtString)

# def random_local(ar):
#     return random.choice(ar)

# def random_local_range(min, max):
#     return random.randint(int(min), int(max))

song_length = -1
while song_length <= 0:   
    song = False
    while True:    
        song = e8.get_one_free(filesofmusic)
        good = Musicle.checkfile_nocopy(song)
        print(song)
        x = input()
        if x == "y" and good:
            break

    duration = VideoCutsAndJoin.get_video_duration(song)
    song_length = duration


cuts = []

while song_length > 0:
    cut_time = e8.get_one_free(seconds)
    start = e8.get_one_from_int_range_free(0, duration)
    name = e8.get_one_from_int_range_free(90000, 99999)
    
    cutpath = folderOutput + str(name) + ".mp3"
    path = False
    
    VideoCutsAndJoin.cut_mp3(cut_time, start, song, cutpath)

    p = Path(cutpath)
    if p.is_file():
        if (p.stat().st_size > 300):
            cuts.append({"cutpath": cutpath, "cuttime": cut_time, "cutbegin": start})
            song_length = song_length - cut_time
        else:
            os.remove(cutpath)


print("_______________end of generation mp3 cuts____________________")

x = "n"
while x != "y":
    x = input()

print(cuts)

video_cuts = []
vid_names = []

for cut in cuts:
    try:
        ok = False
        video = "test"
        mode_ok = False
        bytes = RandomIO.getBytesFromMp3Large(cut["cutpath"])
        e8fromSongCut = EightBall2(bytes)

        while ((not mode_ok) and (not ok)):      
            video = e8fromSongCut.get_one_free(filesofvideos)
            isvertical = VideoCutsAndJoin.isVertical(video)
            print(video)

            cut_time = cut["cuttime"]
            start = cut["cutbegin"]
            name = "test"
            
            while True:                
                name = str(e8fromSongCut.get_one_from_int_range_free(90, 9999999))                        
                if (name not in vid_names):
                    vid_names.append(name)
                    break
                else:
                    name = name + "2"
                    vid_names.append(name)
                    break

            cutpathvid = folderOutput + str(name) + ".mp4"
            cutpathvidts = folderOutput + str(name) + ".ts"
            mode_ok = (isvertical and (mode == "vert")) or ((not isvertical) and (mode=="hor"))

            if mode_ok:
                ok = VideoCutsAndJoin.make_ts_cuts_sync(video, start, start + cut_time, cutpathvid, cutpathvidts)
            else:
                ok = False
            
    except Exception as err: 
        print("error of cut trying next")

print("------------------end of second cycle-------------------------")
x = "n"
while x != "y":
    x = input()

def makeTsFilesOneClip(fileOut):
    filesoftsvideos = RandomIO.files(folderOutput, [".ts"])
    vids = []

    for vid in filesoftsvideos:
        p = Path(vid)
        if p.is_file() and p.stat().st_size > 300:
            vids.append(vid)

    VideoCutsAndJoin.concatenate_video_files(vids, fileOut)


out = folderOutput + "final.mp4"

name = e8.get_one_from_int_range_free(0, 100000)


fileOutWidthAudio = out + str(name) + "a_final.mp4"


makeTsFilesOneClip(out)


VideoCutsAndJoin.append_audio_to_video(out, song, folderOutput, fileOutWidthAudio)

