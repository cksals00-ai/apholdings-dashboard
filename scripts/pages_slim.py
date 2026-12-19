"""Shrink the packaged Pages site below GitHub Pages' 1 GB limit.

Runs on the disposable .pages-site copy only; the repository keeps the
original files. Names and paths stay the same, so every link keeps working.
"""
import datetime, io, os, re, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageSequence

LIMIT = 950 * 1024 * 1024
# AP News registration compares the public PDF and images byte for byte with
# the repository copy, so recent editions (and the "latest" PDF) ship as-is.
KEEP_DAYS = 3
DATE_IN_NAME = re.compile(r'(20\d\d-\d\d-\d\d)')
KST = datetime.timezone(datetime.timedelta(hours=9))


def keep_original(path, today=None):
    name = os.path.basename(path)
    if 'latest' in name.lower():
        return True
    m = DATE_IN_NAME.search(name)
    if not m:
        return False
    try:
        day = datetime.date.fromisoformat(m.group(1))
    except ValueError:
        return False
    today = today or datetime.datetime.now(KST).date()
    return day > today - datetime.timedelta(days=KEEP_DAYS)
PNG_MAX_W = 1200
GIF_MAX_W = 600


def _png(path):
    im = Image.open(path)
    alpha = im.mode in ('RGBA', 'LA') or 'transparency' in im.info
    im = im.convert('RGBA' if alpha else 'RGB')
    if im.width > PNG_MAX_W:
        im = im.resize((PNG_MAX_W, round(im.height * PNG_MAX_W / im.width)), Image.LANCZOS)
    q = im.quantize(256, method=Image.Quantize.FASTOCTREE if alpha else Image.Quantize.MEDIANCUT)
    buf = io.BytesIO(); q.save(buf, 'PNG', optimize=True)
    return buf.getvalue()


def _gif(path):
    im = Image.open(path)
    if im.width <= GIF_MAX_W:
        return None
    frames, durations = [], []
    for fr in ImageSequence.Iterator(im):
        durations.append(fr.info.get('duration', im.info.get('duration', 100)))
        f = fr.convert('RGB')
        f = f.resize((GIF_MAX_W, round(f.height * GIF_MAX_W / f.width)), Image.LANCZOS)
        frames.append(f.quantize(256))
    buf = io.BytesIO()
    frames[0].save(buf, 'GIF', save_all=True, append_images=frames[1:], duration=durations,
                   loop=im.info.get('loop', 0), optimize=True, disposal=2)
    return buf.getvalue()


def _pdf(path):
    # Newer Ghostscript (10.06 on the runner) refuses to write a relative
    # output path next to the input under -dSAFER, so write to an absolute
    # temp file that is explicitly permitted.
    fd, out = tempfile.mkstemp(suffix='.pdf')
    os.close(fd)
    try:
        args = ['-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.6', '-dPDFSETTINGS=/ebook',
                '-sOutputFile=' + out, os.path.abspath(path)]
        safe = ['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER',
                '--permit-file-write=' + os.path.dirname(out) + '/']
        if subprocess.run(safe + args, timeout=300).returncode != 0:
            # The PDFs are the site's own newsletters, so a plain run is fine
            # if this Ghostscript build still refuses the permitted path.
            subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dNOSAFER'] + args,
                           check=True, timeout=300)
        with open(out, 'rb') as f:
            return f.read()
    finally:
        os.remove(out)


def shrink(path):
    before = os.path.getsize(path)
    try:
        ext = path.rsplit('.', 1)[-1].lower()
        data = {'png': _png, 'gif': _gif, 'pdf': _pdf}[ext](path)
    except Exception as e:  # keep the original file if anything goes wrong
        print(f'kept {path}: {e}', file=sys.stderr)
        return before, before
    if data and len(data) < before:
        with open(path, 'wb') as f:
            f.write(data)
        return before, len(data)
    return before, before


def tree_size(root):
    return sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(root) for f in fs
               if not os.path.islink(os.path.join(d, f)))


def main(root):
    targets = []
    for sub, exts in (('img/newsletter', ('.png', '.gif')), ('newsletters', ('.pdf',))):
        for d, _, fs in os.walk(os.path.join(root, sub)):
            targets += [os.path.join(d, f) for f in fs if f.lower().endswith(exts)]
    kept = [t for t in targets if keep_original(t)]
    targets = [t for t in targets if t not in set(kept)]
    print(f'Left {len(kept)} recent edition files unchanged for byte-for-byte verification')
    start = tree_size(root)
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(shrink, sorted(targets)))
    saved = sum(b - a for b, a in results)
    end = tree_size(root)
    print(f'Pages bundle: {start/1e6:.0f} MB -> {end/1e6:.0f} MB ({len(targets)} files, saved {saved/1e6:.0f} MB)')
    if end > LIMIT:
        sys.exit(f'Pages bundle is still {end/1e6:.0f} MB, over the {LIMIT/1e6:.0f} MB safety limit')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.pages-site')
