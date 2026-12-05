import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.png')
dst_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
os.makedirs(dst_dir, exist_ok=True)
dst = os.path.join(dst_dir, 'entry.png')
shutil.copyfile(src, dst)
print('entry written to', dst)
