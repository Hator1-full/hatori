"""Kontrola gotowego pliku: python check.py plik.mp4 [swieta|crash]. Kończy się błędem, gdy coś odbiega od zadania."""
import sys, json, subprocess, os
f = sys.argv[1]; j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f], capture_output=True, text=True).stdout)
v = next(s for s in j['streams'] if s['codec_type'] == 'video'); a = next(s for s in j['streams'] if s['codec_type'] == 'audio'); d = float(j['format']['duration']); mb = os.path.getsize(f) / 1e6; br = float(j['format']['bit_rate']) / 1e6
e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-vf', 'blackdetect=d=0.05:pix_th=0.03,freezedetect=n=0.0003:d=0.7', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf8').stderr
s = e.split('Summary')[-1]; I = float(s.split('I:')[1].split()[0]); P = float(s.split('Peak:')[1].split()[0]); head = open(f, 'rb').read(200000)
R = {'1080x1920': (v['width'], v['height']) == (1080, 1920), '30 kl/s': v['r_frame_rate'] == '30/1', 'h264 yuv420p': (v['codec_name'], v['pix_fmt']) == ('h264', 'yuv420p'), 'aac 48k': (a['codec_name'], a['sample_rate']) == ('aac', '48000'),
     'długość 20–25 s': 20 <= d <= 25, 'LUFS -14 ±0,7': abs(I + 14) <= .7, 'szczyt ≤ -1,5': P <= -1.5, 'do 60 MB': mb <= 60, 'faststart': b'moov' in head, 'bez czarnych klatek': 'black_start' not in e, 'bez zamrożeń': 'freeze_start' not in e}
sys.stdout.reconfigure(encoding='utf8'); print(f'{f}: {d:.2f} s, {br:.1f} Mb/s, {mb:.1f} MB, {I} LUFS, szczyt {P} dBFS')
for k, ok in R.items(): print('  OK ' if ok else '  !! ', k)
sys.exit(not all(R.values()))
