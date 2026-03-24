#!/usr/bin/env python3
"""Split videos by segment length or timestamps."""
import argparse, shutil, subprocess
from pathlib import Path

def require(x):
    if shutil.which(x) is None: raise SystemExit(f'Missing required binary: {x}')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); p.add_argument('output_dir'); g=p.add_mutually_exclusive_group(required=True); g.add_argument('--segment-seconds',type=int); g.add_argument('--timestamps'); p.add_argument('--dry-run',action='store_true')
    a=p.parse_args(); require('ffmpeg'); out=Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    if a.segment_seconds:
        cmd=['ffmpeg','-y','-i',a.input,'-c','copy','-f','segment','-segment_time',str(a.segment_seconds),str(out/'part_%03d.mp4')]
        print(' '.join(cmd));
        if not a.dry_run: subprocess.check_call(cmd)
    else:
        prev='00:00:00'
        for idx,t in enumerate(a.timestamps.split(',')):
            cmd=['ffmpeg','-y','-i',a.input,'-ss',prev,'-to',t,'-c','copy',str(out/f'clip_{idx:03d}.mp4')]
            print(' '.join(cmd));
            if not a.dry_run: subprocess.check_call(cmd)
            prev=t
if __name__ == '__main__': main()
