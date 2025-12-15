# 🏈 Football Object Detection System

A simple AI-powered system that detects and tracks players, referees, and the ball in football videos with bounding boxes, IDs, and confidence scores.

## 🎯 What Does This Do?

- 🔍 **Detects** players, referees, and ball in video
- 🎯 **Tracks** each person with unique ID numbers
- 📊 **Shows confidence** score for each detection
- 👥 **Assigns teams** based on jersey colors
- ⚽ **Tracks ball possession** percentage per team

## 📋 Requirements

Before you start, make sure you have:
- Python 3.8 or higher
- Windows/Linux/Mac computer
- At least 4GB RAM

## 🚀 Installation Steps

### Step 1: Install Python Packages

Open terminal/command prompt and run:

```bash
pip install ultralytics
pip install supervision
pip install opencv-python
pip install numpy
pip install pandas
pip install scikit-learn
pip install matplotlib
```

Or install all at once:

```bash
pip install ultralytics supervision opencv-python numpy pandas scikit-learn matplotlib
```

### Step 2: Download the Model

1. Download the trained model from: [Google Drive Link](https://drive.google.com/file/d/1DC2kCygbBWUKheQ_9cFziCsYVSRw6axK/view?usp=sharing)
2. Place the downloaded `best.pt` file in the `models/` folder

### Step 3: Add Your Video

1. Get a football match video (MP4 format recommended)
2. Place it in the `input_videos/` folder
3. Rename it to `08fd33_4.mp4` OR update the filename in `main.py` line 17

## ▶️ How to Run

### First Time Run (Generates Tracking Data)

1. Open `main.py`
2. Find line 27 and change:
   ```python
   read_from_stub=False  # Change True to False
   ```
3. Run in terminal:
   ```bash
   cd d:\Project\fuzzy\football_analysis
   python main.py
   ```
4. **Wait 5-10 minutes** for processing (you'll see detection messages)
5. A window will appear showing the video with detections
6. Output video saves to `output_videos/output_video.avi`

### Subsequent Runs (Fast Mode)

1. Keep `read_from_stub=True` in `main.py` line 27
2. Run: `python main.py`
3. Runs in seconds using cached data!

## 🎮 Controls During Playback

| Key | Action |
|-----|--------|
| **SPACE** | Pause/Resume video |
| **Q** | Quit and stop playback |

## 📁 Project Structure

```
football_analysis/
├── input_videos/          # Put your videos here
├── output_videos/         # Processed videos save here
├── models/               # AI model (best.pt) goes here
├── stubs/                # Cached tracking data (auto-generated)
├── trackers/             # Detection and tracking code
├── team_assigner/        # Team color assignment
├── player_ball_assigner/ # Ball possession logic
├── utils/                # Helper functions
└── main.py              # Main script to run
```

## 🎬 Output Video Shows

- **Players**: Colored boxes (red/blue team) with `ID:X Conf:0.XX`
- **Referees**: Yellow boxes with `ID:X Conf:0.XX`
- **Ball**: Green box
- **Stats**: Team ball control percentage at bottom

## ⚙️ Configuration Options

### Change Video Speed

In `main.py` line 88, modify:
```python
cv2.waitKey(40)  # Values:
                 # 40 = Normal speed (25 FPS)
                 # 100 = Slow motion
                 # 10 = Fast playback
```

### Change Input Video

In `main.py` line 17:
```python
video_frames = read_video('input_videos/YOUR_VIDEO_NAME.mp4')
```

### Change Output Location

In `main.py` line 105:
```python
save_video(output_video_frames, 'output_videos/YOUR_OUTPUT_NAME.avi')
```

## 🐛 Troubleshooting

### Problem: "No module named 'ultralytics'"
**Solution:** Install packages again:
```bash
pip install ultralytics supervision opencv-python
```

### Problem: "Cannot find video file"
**Solution:** 
- Check video is in `input_videos/` folder
- Check filename matches in `main.py` line 17

### Problem: "No window appears"
**Solution:**
- Wait for all detection messages to finish
- Look for "DISPLAYING FRAMES..." message
- Press SPACE immediately when window appears
- Check output video in `output_videos/` folder

### Problem: "Takes too long to process"
**Solution:**
- **First run**: Must wait 5-10 minutes (normal!)
- **Next runs**: Set `read_from_stub=True` for instant speed

### Problem: "ModuleNotFoundError: No module named 'camera_movement_estimator'"
**Solution:** This is normal! We removed those modules. If you see this error, you're using old code. Use the updated `main.py` provided above.

## 📊 Sample Output

Your video will look like this:

```
┌─────────────────┐
│ ID:5 Conf:0.89  │ ← Player with confidence score
└─────────────────┘
█ RED TEAM BOX   █

┌─────────────────┐
│ ID:12 Conf:0.92 │
└─────────────────┘
█ BLUE TEAM BOX  █

[Green Box] ← Ball

Bottom of screen:
Team 1 Ball Control: 62.50%
Team 2 Ball Control: 37.50%
```

## 🎓 For Beginners

### What is `read_from_stub`?

- **False** = Process entire video (slow, first time)
- **True** = Use saved results (fast, after first run)

Think of it like:
- False = Cook food from scratch (takes time)
- True = Reheat leftovers (instant!)

### What are the detection messages?

```
0: 384x640 1 ball, 18 players, 4 referees, 226.7ms
```
This means: "Frame 0 found 1 ball, 18 players, 4 referees in 226ms"

Don't worry - these messages are normal! They show the AI is working.

## 📝 Quick Start Checklist

- [ ] Install Python 3.8+
- [ ] Install required packages (`pip install ...`)
- [ ] Download model file (`best.pt`)
- [ ] Place model in `models/` folder
- [ ] Add video to `input_videos/` folder
- [ ] Set `read_from_stub=False` for first run
- [ ] Run `python main.py`
- [ ] Wait for processing to complete
- [ ] Watch the detection window appear
- [ ] Check output video in `output_videos/`
- [ ] Set `read_from_stub=True` for next runs

## 🎯 Tips

1. **Use short videos first** (10-30 seconds) to test
2. **Always run first time with** `read_from_stub=False`
3. **After first run, use** `read_from_stub=True` for speed
4. **Press SPACE to pause** and examine detections
5. **Check output_videos/** if window closes too fast

## 📞 Need Help?

If you encounter issues:
1. Check the **Troubleshooting** section above
2. Make sure all packages are installed correctly
3. Verify video file is in correct format (MP4, AVI)
4. Ensure model file (`best.pt`) is in `models/` folder

## 📄 License

This project uses:
- YOLOv5 for object detection
- ByteTrack for object tracking
- K-Means for team color clustering

---

**Made with ❤️ for football analysis**