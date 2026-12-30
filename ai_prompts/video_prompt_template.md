# Presentation Video Prompt Template (WIA1007 T789 style)

Copy everything below the line, fill in the [BRACKETS], and give it to an AI assistant that can run Python (OpenBot, ChatGPT with code, Claude, etc.).

---

Make a 1080p presentation video (1920x1080, 30 fps, MP4) for my section of our group project. Use EXACTLY this design so it matches my teammates' videos.

## My section
- Section title: [e.g. Ethical Considerations & Conclusion]
- Script (one paragraph per slide):
  1. [slide 1 narration]
  2. [slide 2 narration]
  3. [...]
- Data / repo (optional): https://github.com/Fawwaz-05/WIA1007-GROUP-PROJECT.git
- Audio: [EITHER "I will send my own recordings named 1.m4a, 2.m4a ..." OR "use AI voice en-US-AndrewNeural via edge-tts"]

## Design system (must follow)
- Background: #0f172a (dark navy), every slide
- Text: #f8fafc (white); muted text: #94a3b8
- Accent colours, used in this order: #38bdf8 (sky blue), #f472b6 (pink), #facc15 (yellow)
- Font: DejaVu Sans (matplotlib default), bold for titles
- Slide layout:
  - Small UPPERCASE tag at top-left (x=6%, y=88%), sky blue, bold, 22pt, e.g. "RESULTS"
  - Big title under it (x=6%, y=80%), white, bold, 46pt
  - Footer at bottom-left (x=6%, y=4%), muted, 14pt: "WIA1007  |  Route T789  |  [Section title]"
  - Content area between y=14% and y=72%
- Content styles:
  - Cards: rounded boxes, fill #1e293b, 3px border in an accent colour, accent-colour title 34pt, white body 19pt, centred
  - Bullet lines: 32pt white, use ✔ / ✘ / → symbols; key takeaway line in yellow bold
  - Charts (matplotlib): navy background, muted axis lines, white tick labels 16pt, accent colours for bars/points, value labels on bars
  - Big stat callout: yellow bold 54pt (e.g. "R² = 0.952")
- Last slide: centred "Next up" (sky blue 36pt) + next section name (white bold 54pt) + "— final speaker —" (muted 26pt), no header/footer

## Motion & audio
- Each slide = one still image with slow Ken Burns zoom from 1.00 to 1.04 over the slide
- 0.3 s fade in and fade out per slide
- Slide length = its narration audio length + 0.4 s (do NOT cut audio; it may run longer than 1 minute)
- Normalise audio loudness (ffmpeg loudnorm I=-16, TP=-1.5), AAC 192k stereo

## How to build
- Python: matplotlib (slides → PNG), edge-tts (only if AI voice), imageio-ffmpeg (bundled ffmpeg)
- Per slide ffmpeg filter:
  `scale=3840:2160,zoompan=z='1+0.04*on/N':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=N:s=1920x1080:fps=30,fade=t=in:st=0:d=0.3,fade=t=out:st=D-0.3:d=0.3,format=yuv420p`
  (N = frames, D = slide seconds), libx264 crf 20
- Join the segments with the ffmpeg concat demuxer (`-c copy`)
- Check every slide PNG for cut-off or overlapping text before rendering
- Only use numbers from my script/data; do not invent results

Output: the final MP4, plus the slide PNGs and the Python script.
