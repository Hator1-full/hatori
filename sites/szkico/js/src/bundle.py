"""Pakuje js/src/hero3d.js z three.js do js/hero3d.js. Wymaga esbuild i three@0.169 (npm i three@0.169 esbuild, folder w THREE_DIR)."""
import os, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
three = Path(os.environ['THREE_DIR'])  # …/node_modules
exe = os.environ.get('ESBUILD', 'esbuild')
sys.exit(subprocess.call([exe, str(here / 'hero3d.js'), '--bundle', '--minify', '--format=esm', '--target=es2020', '--legal-comments=eof', f'--outfile={here.parent / "hero3d.js"}'], env={**os.environ, 'NODE_PATH': str(three)}))
