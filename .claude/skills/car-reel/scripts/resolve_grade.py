"""Grade a folder of Canon C-Log3 clips in DaVinci Resolve Studio with a saved DRX (PowerGrade),
copying project/timeline settings and clip transforms from a template project.

python -X utf8 resolve_grade.py setup  <template_project> <new_project> <media_dir> <drx>
python -X utf8 resolve_grade.py stills <project> <out_dir>          # one graded still per clip (mid-clip)
python -X utf8 resolve_grade.py render <project> <out_dir>          # individual clips, H.264 .mov
Needs env RESOLVE_SCRIPT_API / RESOLVE_SCRIPT_LIB / PYTHONPATH set to Resolve's scripting module.
"""
import sys, os, glob, time
import DaVinciResolveScript as dvr

r = dvr.scriptapp('Resolve')
pm = r.GetProjectManager()
cmd = sys.argv[1]

COPY_KEYS = ['timelineResolutionWidth', 'timelineResolutionHeight', 'timelineOutputResolutionWidth',
             'timelineOutputResolutionHeight', 'timelineFrameRate', 'colorScienceMode', 'colorSpaceInput',
             'colorSpaceTimeline', 'colorSpaceOutput', 'imageResizeMode', 'superScale']
ITEM_KEYS = ['ZoomX', 'ZoomY', 'ZoomGang', 'RotationAngle', 'Pan', 'Tilt', 'FlipX', 'FlipY']


def open_project(name):
    cur = pm.GetCurrentProject()
    if cur and cur.GetName() == name:
        return cur
    pm.SaveProject()
    p = pm.LoadProject(name)
    if not p:
        sys.exit(f'cannot open project {name}')
    return p


if cmd == 'setup':
    tpl_name, new_name, media_dir, drx = sys.argv[2:6]
    tpl = open_project(tpl_name)
    settings = {k: tpl.GetSetting(k) for k in COPY_KEYS}
    tl0 = tpl.GetCurrentTimeline()
    item0 = tl0.GetItemListInTrack('video', 1)[0]
    props = {k: item0.GetProperty(k) for k in ITEM_KEYS}
    pm.SaveProject()
    p = pm.CreateProject(new_name)
    if not p:
        sys.exit(f'project {new_name} already exists or could not be created')
    for k, v in settings.items():
        if v not in (None, ''):
            p.SetSetting(k, str(v))
    mp = p.GetMediaPool()
    files = sorted(glob.glob(os.path.join(media_dir, '*.MP4')) + glob.glob(os.path.join(media_dir, '*.mp4')))
    files = sorted(set(os.path.normpath(f) for f in files))
    clips = mp.ImportMedia(files)
    clips = sorted(clips, key=lambda c: c.GetName())
    tl = mp.CreateTimelineFromClips(new_name, clips)
    items = tl.GetItemListInTrack('video', 1)
    for it in items:
        for k, v in props.items():
            it.SetProperty(k, v)
    pm.SaveProject()
    print('settings', settings)
    print('transform', props)
    print('imported', len(clips), 'timeline items', len(items))
    sys.argv = [sys.argv[0], 'grade', new_name, drx]
    cmd = 'grade'

if cmd == 'grade':
    # Proven route (Resolve 20.2): Graph methods only work for the CURRENT clip on the Color page.
    # Calling them on another clip returns None and can crash Resolve. So: DRX on the current clip,
    # set the LUT node (DRX does not carry the LUT path), then CopyGrades to every other clip.
    p = open_project(sys.argv[2]); drx = os.path.normpath(sys.argv[3])
    lut = sys.argv[4] if len(sys.argv) > 4 else '5 Free Luts\\Rec709_Cinematic.cube'
    r.OpenPage('color'); time.sleep(3)
    tl = p.GetCurrentTimeline(); items = tl.GetItemListInTrack('video', 1)
    tl.SetCurrentTimecode(tl.GetStartTimecode()); time.sleep(1)
    cur = tl.GetCurrentVideoItem(); g = cur.GetNodeGraph(1)
    print('drx', g.ApplyGradeFromDRX(drx, 0), 'nodes', g.GetNumNodes())
    p.RefreshLUTList()
    n = g.GetNumNodes()
    if g.GetNodeLabel(n) == 'LUT':
        print('lut', g.SetLUT(n, lut), g.GetLUT(n))
    print('copy', cur.CopyGrades([it for it in items if it.GetName() != cur.GetName()]))
    time.sleep(2)
    for it in items:
        gg = it.GetNodeGraph(1); print(it.GetName(), gg.GetNumNodes(), gg.GetLUT(gg.GetNumNodes()))
    print('saved', pm.SaveProject())

elif cmd == 'stills':
    p = open_project(sys.argv[2]); out = sys.argv[3]; os.makedirs(out, exist_ok=True)
    r.OpenPage('color')
    tl = p.GetCurrentTimeline()
    fps = float(tl.GetSetting('timelineFrameRate'))
    for it in tl.GetItemListInTrack('video', 1):
        mid = (it.GetStart() + it.GetEnd()) // 2
        f = int(round(mid)); fr = int(round(fps))
        tc = '%02d:%02d:%02d:%02d' % (f // (3600 * fr), f // (60 * fr) % 60, f // fr % 60, f % fr)
        tl.SetCurrentTimecode(tc); time.sleep(0.6)
        path = os.path.join(out, os.path.splitext(it.GetName())[0] + '.png')
        print(it.GetName(), tc, p.ExportCurrentFrameAsStill(path))

elif cmd == 'render':
    p = open_project(sys.argv[2]); out = sys.argv[3]; os.makedirs(out, exist_ok=True)
    p.SetCurrentRenderMode(0)  # individual clips
    print('format', p.SetCurrentRenderFormatAndCodec('mov', 'H264'))
    p.SetRenderSettings({'SelectAllFrames': True, 'TargetDir': os.path.normpath(out), 'ExportVideo': True,
                         'ExportAudio': True, 'FormatWidth': int(p.GetSetting('timelineResolutionWidth')),
                         'FormatHeight': int(p.GetSetting('timelineResolutionHeight'))})
    job = p.AddRenderJob(); print('job', job)
    p.StartRendering(job)
    while p.IsRenderingInProgress():
        time.sleep(3)
    print('status', p.GetRenderJobStatus(job))
    pm.SaveProject()
