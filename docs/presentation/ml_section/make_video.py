import asyncio, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import edge_tts
import subprocess, re, imageio_ffmpeg

OUT = os.path.dirname(os.path.abspath(__file__))
RATE = sys.argv[1] if len(sys.argv) > 1 else "+10%"
VOICE = "en-US-AndrewNeural"

BG, FG, ACC, ACC2, ACC3, MUTED = "#0f172a", "#f8fafc", "#38bdf8", "#f472b6", "#facc15", "#94a3b8"

NARR = [
    "For the machine learning part, we used Python in Google Colab, and applied three clustering algorithms: K-Means, Agglomerative Clustering, and DBSCAN.",
    "We chose clustering because our main dataset contains scheduled departure intervals, not actual bus arrival and delay records. So predicting real bus delays with it would not be appropriate.",
    "Scheduled interval was our main feature, applied to all 56 observations. K-Means and Agglomerative Clustering both used two clusters, while DBSCAN found groups and unusual data points.",
    "K-Means and Agglomerative gave similar results: 53 records in one cluster, and 3 in another. DBSCAN found 51 in the main cluster, 3 in another, and 2 as noise.",
    "The silhouette scores were very high, but that does not necessarily mean meaningful real-world patterns. 51 of the 56 intervals were exactly 15 minutes.",
    "We also ran a supplementary linear regression, predicting live E.T.A. from stops away. It reached an R-squared of 0.952. But with only six valid observations, it mainly learned the app's E.T.A. formula, not real bus behaviour.",
    "Next, the final speaker will explain our ethical considerations and conclusion.",
]

# interval distribution reconstructed from notebook stats (n=56, mean 15.268, min 13, max 20, sd 1.198)
intervals = np.array([15] * 51 + [20] * 3 + [13, 17])
km = np.where(intervals == 20, 1, 0); km[intervals == 17] = 0
# ETA pairs (valid only)
stops = np.array([10, 15, 15, 7, 8, 15]); eta = np.array([13, 25, 25, 12, 13, 25])
m, b = np.polyfit(stops, eta, 1)
pred = m * stops + b
r2 = 1 - ((eta - pred) ** 2).sum() / ((eta - eta.mean()) ** 2).sum()
print("regression R2 =", round(r2, 3))


def fig():
    f = plt.figure(figsize=(19.2, 10.8), dpi=100)
    f.patch.set_facecolor(BG)
    return f


def header(f, tag, title):
    f.text(0.06, 0.88, tag, color=ACC, fontsize=22, weight="bold")
    f.text(0.06, 0.80, title, color=FG, fontsize=46, weight="bold")
    f.text(0.06, 0.04, "WIA1007  |  Route T789  |  Machine Learning Models, Algorithms & Evaluation", color=MUTED, fontsize=14)


def card(f, x, y, w, h, title, body, col):
    ax = f.add_axes([x, y, w, h]); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.06", fc="#1e293b", ec=col, lw=3, transform=ax.transAxes))
    ax.text(0.5, 0.68, title, color=col, fontsize=34, weight="bold", ha="center", va="center")
    ax.text(0.5, 0.32, body, color=FG, fontsize=19, ha="center", va="center", linespacing=1.5)


def style(ax):
    ax.set_facecolor(BG)
    for s in ax.spines.values(): s.set_color(MUTED)
    ax.tick_params(colors=FG, labelsize=16)
    ax.xaxis.label.set_color(FG); ax.yaxis.label.set_color(FG)


slides = []

# 1 tools + algorithms
f = fig(); header(f, "MACHINE LEARNING", "Python  ·  Google Colab")
card(f, 0.06, 0.25, 0.27, 0.42, "K-Means", "centroid-based\nk = 2", ACC)
card(f, 0.365, 0.25, 0.27, 0.42, "Agglomerative", "hierarchical\n2 clusters", ACC2)
card(f, 0.67, 0.25, 0.27, 0.42, "DBSCAN", "density-based\nfinds noise / outliers", ACC3)
slides.append(f)

# 2 why clustering
f = fig(); header(f, "WHY CLUSTERING?", "Our data = schedules, not delays")
ax = f.add_axes([0.06, 0.15, 0.88, 0.55]); ax.axis("off")
ax.text(0.0, 0.85, "✔  Main dataset: scheduled departure intervals", color=FG, fontsize=32)
ax.text(0.0, 0.60, "✘  No actual bus arrival or delay records", color=FG, fontsize=32)
ax.text(0.0, 0.35, "→  Predicting real delays would NOT be appropriate", color=ACC3, fontsize=32, weight="bold")
ax.text(0.0, 0.08, "So we used unsupervised clustering to explore interval groups instead.", color=MUTED, fontsize=24)
slides.append(f)

# 3 feature + setup with dot strip
f = fig(); header(f, "SETUP", "Feature: scheduled interval  ·  n = 56")
ax = f.add_axes([0.08, 0.38, 0.84, 0.3]); style(ax)
rng = np.random.default_rng(1)
ax.scatter(intervals, rng.uniform(-1, 1, 56), s=160, c=ACC, alpha=0.75, edgecolor=FG)
ax.set_yticks([]); ax.set_xlabel("Scheduled interval (minutes)", fontsize=18); ax.set_xlim(12, 21)
f.text(0.08, 0.20, "K-Means: 2 clusters     Agglomerative: 2 clusters     DBSCAN (eps=1.5, min_samples=2): groups + unusual points", color=FG, fontsize=20)
slides.append(f)

# 4 results
f = fig(); header(f, "RESULTS", "Cluster sizes (56 observations)")
ax = f.add_axes([0.17, 0.14, 0.76, 0.52]); style(ax)
models = ["K-Means", "Agglomerative", "DBSCAN"]
main = [53, 53, 51]; second = [3, 3, 3]; noise = [0, 0, 2]
y = np.arange(3)[::-1]
ax.barh(y, main, color=ACC, height=0.55, label="Main cluster")
ax.barh(y, second, left=main, color=ACC2, height=0.55, label="Second cluster")
ax.barh(y, noise, left=np.add(main, second), color=ACC3, height=0.55, label="Noise")
for yi, a, s, n in zip(y, main, second, noise):
    ax.text(a / 2, yi, str(a), color=BG, fontsize=26, weight="bold", ha="center", va="center")
    lab = f"+{s}" + (f"  +{n} noise" if n else "")
    ax.text(58.5, yi, lab, color=FG, fontsize=22, va="center")
ax.set_yticks(y); ax.set_yticklabels(models, fontsize=22); ax.set_xlim(0, 70); ax.set_xticks([])
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=3, fontsize=16, facecolor="#1e293b", labelcolor=FG, edgecolor=MUTED)
slides.append(f)

# 5 silhouette caveat
f = fig(); header(f, "EVALUATION", "High silhouette ≠ real-world insight")
ax = f.add_axes([0.06, 0.15, 0.42, 0.55]); style(ax)
vals, cnts = np.unique(intervals, return_counts=True)
bars = ax.bar([str(v) for v in vals], cnts, color=[MUTED, ACC, MUTED, ACC2])
for bb, c in zip(bars, cnts): ax.text(bb.get_x() + bb.get_width() / 2, c + 1, str(c), color=FG, fontsize=22, ha="center")
ax.set_xlabel("Interval (minutes)", fontsize=18); ax.set_ylabel("Count", fontsize=18); ax.set_ylim(0, 60)
ax2 = f.add_axes([0.54, 0.15, 0.40, 0.55]); ax2.axis("off")
ax2.text(0, 0.88, "Silhouette scores", color=ACC, fontsize=28, weight="bold")
ax2.text(0, 0.72, "K-Means / Agglomerative: 0.969", color=FG, fontsize=24)
ax2.text(0, 0.60, "DBSCAN (excl. noise): 1.000", color=FG, fontsize=24)
ax2.text(0, 0.34, "51 / 56 intervals = 15 min", color=ACC3, fontsize=30, weight="bold")
ax2.text(0, 0.18, "Near-identical values make clusters\ntrivially 'perfect'.", color=MUTED, fontsize=22)
slides.append(f)

# 6 regression
f = fig(); header(f, "SUPPLEMENTARY", "Linear regression: live ETA ~ stops away")
ax = f.add_axes([0.08, 0.14, 0.48, 0.58]); style(ax)
ax.scatter(stops, eta, s=260, c=ACC2, edgecolor=FG, zorder=3)
xx = np.linspace(6, 16, 10); ax.plot(xx, m * xx + b, color=ACC, lw=4)
ax.set_xlabel("Stops away", fontsize=18); ax.set_ylabel("Live ETA (min)", fontsize=18)
ax2 = f.add_axes([0.60, 0.14, 0.36, 0.58]); ax2.axis("off")
ax2.text(0, 0.85, "R² = 0.952", color=ACC3, fontsize=54, weight="bold")
ax2.text(0, 0.66, "only 6 valid observations", color=FG, fontsize=26)
ax2.text(0, 0.40, "⚠ Model learned the app's\nETA calculation pattern,\nnot actual bus arrivals.", color=FG, fontsize=24, linespacing=1.5)
slides.append(f)

# 7 handover
f = fig()
f.text(0.5, 0.58, "Next up", color=ACC, fontsize=36, ha="center", weight="bold")
f.text(0.5, 0.45, "Ethical Considerations & Conclusion", color=FG, fontsize=54, ha="center", weight="bold")
f.text(0.5, 0.34, "— final speaker —", color=MUTED, fontsize=26, ha="center")
slides.append(f)

paths = []
for i, f in enumerate(slides):
    os.makedirs(os.path.join(OUT, "slides"), exist_ok=True); p = os.path.join(OUT, "slides", f"slide{i+1}.png"); f.savefig(p, facecolor=BG); plt.close(f); paths.append(p)


async def tts():
    for i, t in enumerate(NARR):
        await edge_tts.Communicate(t, VOICE, rate=RATE).save(os.path.join(OUT, f"a{i+1}.mp3"))
asyncio.run(tts())



FF = imageio_ffmpeg.get_ffmpeg_exe()


def dur(path):
    r = subprocess.run([FF, "-i", path], capture_output=True, text=True)
    h, mi, se = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr).groups()
    return int(h) * 3600 + int(mi) * 60 + float(se)


segs, total = [], 0
for i, p in enumerate(paths):
    a = os.path.join(OUT, f"a{i+1}.mp3")
    d = dur(a) + 0.3
    total += d
    n = int(d * 30)
    seg = os.path.join(OUT, f"seg{i+1}.mp4")
    vf = (f"scale=3840:2160,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps=30,"
          f"fade=t=in:st=0:d=0.3,fade=t=out:st={d-0.3:.2f}:d=0.3,format=yuv420p")
    subprocess.run([FF, "-y", "-loop", "1", "-i", p, "-i", a, "-vf", vf, "-af", f"apad,afade=t=out:st={d-0.2:.2f}:d=0.2",
                    "-t", f"{d:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-ar", "44100", "-b:a", "160k", seg],
                   check=True, capture_output=True)
    segs.append(seg)
print("TOTAL DURATION", round(total, 2))
lst = os.path.join(OUT, "list.txt")
open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run([FF, "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(OUT, "ML_Section_1min.mp4")], check=True, capture_output=True)
print("done")

