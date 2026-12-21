# blender -b --python encode_video.py  -> renders/video/gun_rebuild_process.mp4 (H.264, 30 fps) from renders/video/frames/*.png
import bpy, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'renders', 'video', 'frames'); files = sorted(glob.glob(os.path.join(F, '*.png')))
sc = bpy.context.scene; sc.sequence_editor_create()
se = sc.sequence_editor
strips = se.strips if hasattr(se, 'strips') else se.sequences
st = strips.new_image('frames', files[0], 1, 1)
for f in files[1:]: st.elements.append(os.path.basename(f))
sc.frame_start = 1; sc.frame_end = len(files)
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1280, 720, 100; r.fps = 30
r.image_settings.media_type = 'VIDEO' if hasattr(r.image_settings, 'media_type') else None
r.image_settings.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'
r.filepath = os.path.join(ROOT, 'renders', 'video', 'gun_rebuild_process.mp4')
bpy.ops.render.render(animation=True)
print('VIDEO', r.filepath, len(files))
