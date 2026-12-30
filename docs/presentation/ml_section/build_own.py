import os, re, subprocess, imageio_ffmpeg
OUT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(OUT, "recordings")
FF = imageio_ffmpeg.get_ffmpeg_exe()


def dur(path):
    r = subprocess.run([FF, "-i", path], capture_output=True, text=True)
    h, mi, se = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr).groups()
    return int(h) * 3600 + int(mi) * 60 + float(se)


segs, total = [], 0
for i in range(1, 8):
    p = os.path.join(OUT, "slides", f"slide{i}.png"); a = os.path.join(SRC, f"{i}.m4a")
    d = dur(a) + 0.4; total += d; n = int(d * 30)
    print(f"slide {i}: {d:.2f}s")
    seg = os.path.join(OUT, f"own{i}.mp4")
    vf = (f"scale=3840:2160,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps=30,"
          f"fade=t=in:st=0:d=0.3,fade=t=out:st={d-0.3:.2f}:d=0.3,format=yuv420p")
    subprocess.run([FF, "-y", "-loop", "1", "-i", p, "-i", a, "-vf", vf,
                    "-af", f"loudnorm=I=-16:TP=-1.5,apad,afade=t=in:st=0:d=0.05,afade=t=out:st={d-0.2:.2f}:d=0.2",
                    "-t", f"{d:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", seg], check=True, capture_output=True)
    segs.append(seg)
lst = os.path.join(OUT, "own_list.txt")
open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run([FF, "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(OUT, "ML_Section_MyVoice.mp4")], check=True, capture_output=True)
print("TOTAL", round(total, 2))
