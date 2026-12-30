# ML Section — Narration Script

Section: Machine Learning Models, Algorithms & Evaluation
Final video: `ML_Section_MyVoice.mp4` (1:41, recorded by presenter)

| Slide | Narration |
|---|---|
| 1. Tools & algorithms | For the machine learning part, we used Python in Google Colab, and applied three clustering algorithms: K-Means, Agglomerative Clustering, and DBSCAN. |
| 2. Why clustering | We chose clustering because our main dataset contains scheduled departure intervals, not actual bus arrival and delay records. So predicting real bus delays with it would not be appropriate. |
| 3. Setup | Scheduled interval was our main feature, applied to all 56 observations. K-Means and Agglomerative Clustering both used two clusters, while DBSCAN found groups and unusual data points. |
| 4. Results | K-Means and Agglomerative gave similar results: 53 records in one cluster, and 3 in another. DBSCAN found 51 in the main cluster, 3 in another, and 2 as noise. |
| 5. Evaluation | The silhouette scores were very high, but that does not necessarily mean meaningful real-world patterns. 51 of the 56 intervals were exactly 15 minutes. |
| 6. Regression | We also ran a supplementary linear regression, predicting live ETA from stops away. It reached an R-squared of 0.952. But with only six valid observations, it mainly learned the app's ETA formula, not real bus behaviour. |
| 7. Handover | Next, the final speaker will explain our ethical considerations and conclusion. |

## Rebuild
- `python make_video.py "+27%"` — regenerates slides + AI-voice version
- Put recordings `1.m4a` … `7.m4a` in `recordings/`, then `python build_own.py` — builds the own-voice version
- Requires: `pip install matplotlib numpy edge-tts imageio-ffmpeg`
