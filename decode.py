from moviepy import VideoFileClip, clips_array, vfx

# Load clips
clip1 = VideoFileClip("1.mp4")
clip2 = VideoFileClip("2.mp4")
clip3 = VideoFileClip("3.mp4")
clip4 = VideoFileClip("4.mp4")

# Find max duration
max_duration = max(
    clip1.duration,
    clip2.duration,
    clip3.duration,
    clip4.duration
)

# Loop clips using vfx.loop
clip1 = clip1.with_effects([vfx.Loop(duration=max_duration)]).resized((640, 360))
clip2 = clip2.with_effects([vfx.Loop(duration=max_duration)]).resized((640, 360))
clip3 = clip3.with_effects([vfx.Loop(duration=max_duration)]).resized((640, 360))
clip4 = clip4.with_effects([vfx.Loop(duration=max_duration)]).resized((640, 360))

# Create grid
final = clips_array([[clip1, clip2],
                     [clip3, clip4]])

final.write_videofile(
    "output.mp4",
    codec="libx264",
    preset="ultrafast",
    audio=False
)
