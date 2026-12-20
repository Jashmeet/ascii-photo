"""
ASCII photo animation: Run dabao -> window khulegi -> photo blank screen se apne aap banegi.

Zaroorat: pip install opencv-python pillow numpy
Photo: isi folder me 'photo.jpg' rakho (ya koi bhi .jpg/.png, pehli mil jayegi).

Keys (window pe):  R = dobara chalao   C = color on/off   Q ya Esc = band
"""
import glob
import os
import time

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# ============ yahan se settings badal sakte ho ============
PHOTO = "photo.jpg"                 # photo ka naam
CROP = (0.0, 0.05, 1.0, 0.75)       # (left, top, right, bottom) 0-1 me. Poori photo: (0, 0, 1, 1)
COLS = 300                          # zyada = zyada detail (par slow)
DURATION = 20.0                      # photo banne me kitne second lagenge
SETTLE = 0.22                       # har character kitni der "random" rehta hai phir sahi bann jata hai
START_COLOR = True                  # True = rangeen shuru se
MAX_W, MAX_H = 1500, 820            # window ka max size
# ===========================================================

CHARS = np.array(list(" .,:;i1tfLCG08@"))
CW, CH = 6, 10                      # ek character ka pixel size
ASPECT = CW / CH
HERE = os.path.dirname(os.path.abspath(__file__))


def find_photo():
    p = os.path.join(HERE, PHOTO)
    if os.path.exists(p):
        return p
    for ext in ("jpg", "jpeg", "png", "webp"):
        found = glob.glob(os.path.join(HERE, f"*.{ext}"))
        if found:
            return found[0]
    raise SystemExit("Photo nahi mili! 'photo.jpg' isi folder me rakho jisme ye script hai.")


def load_font():
    for name in ("consolab.ttf", "consola.ttf", "cour.ttf", "DejaVuSansMono-Bold.ttf",
                 "DejaVuSansMono.ttf", "Menlo.ttc"):
        try:
            return ImageFont.truetype(name, 10)
        except OSError:
            pass
    return ImageFont.load_default()


def make_atlas():
    """Har character ki ek chhoti image (glyph) pehle se bana lo."""
    font = load_font()
    atlas = np.zeros((len(CHARS), CH, CW), np.float32)
    for i, c in enumerate(CHARS):
        im = Image.new("L", (CW, CH), 0)
        ImageDraw.Draw(im).text((0, -1), c, font=font, fill=255)
        atlas[i] = np.asarray(im, np.float32) / 255.0
    return atlas


def prepare(path):
    img = cv2.imread(path)
    h, w = img.shape[:2]
    x0, y0, x1, y1 = CROP
    img = img[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    h, w = img.shape[:2]
    rows = max(1, int(COLS * h / w * ASPECT))

    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    g = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(10, 10)).apply(g)
    g = cv2.addWeighted(g, 1.8, cv2.GaussianBlur(g, (0, 0), 3), -0.8, 0)
    g = cv2.resize(g, (COLS, rows), interpolation=cv2.INTER_AREA)
    lo, hi = np.percentile(g, (1, 99))
    g = np.clip((g.astype(np.float32) - lo) / max(hi - lo, 1), 0, 1)

    idx = (g * (len(CHARS) - 1)).astype(int)                  # asli character
    bright = 0.43 + g * 0.57                                  # asli brightness

    small = cv2.resize(img, (COLS, rows), interpolation=cv2.INTER_AREA).astype(np.float32)
    col = small[..., ::-1]                                    # BGR -> RGB
    col = col / np.maximum(col.max(axis=2, keepdims=True), 1) # colour bright karo
    return idx, bright, col, rows


class Anim:
    def __init__(self):
        self.atlas = make_atlas()
        self.idx, self.bright, self.col, self.rows = prepare(find_photo())
        self.color = START_COLOR
        self.reset()

    def reset(self):
        rng = np.random.default_rng()
        yy = np.linspace(0, 1, self.rows)[:, None]
        # har cell ke "ban-ne ka time": mostly random, thoda upar se neeche
        self.t = 0.78 * rng.random((self.rows, COLS)) + 0.22 * yy
        self.rng = rng
        self.t0 = time.time()

    def frame(self, p):
        """p = 0..1 progress. Return BGR image."""
        w = SETTLE
        q = p * (1 + w)                                        # taaki p=1 pe sab settle ho chuke hon
        started = q >= self.t
        settled = q >= self.t + w

        rand_idx = self.rng.integers(1, len(CHARS), self.idx.shape)
        idx = np.where(settled, self.idx, rand_idx)
        # shuru hote hi dim, phir tez, phir asli brightness
        ramp = np.clip((q - self.t) / w, 0, 1)
        b = np.where(settled, self.bright, 0.25 + 0.5 * ramp)
        b = np.where(started, b, 0.0).astype(np.float32)

        glyph = self.atlas[idx] * b[:, :, None, None]          # (rows, cols, CH, CW)
        gray = glyph.transpose(0, 2, 1, 3).reshape(self.rows * CH, COLS * CW)
        if self.color:
            c = np.where(settled[..., None], self.col, 0.75).astype(np.float32)   # beech me safed-sa
            cfull = cv2.resize(c, (COLS * CW, self.rows * CH), interpolation=cv2.INTER_NEAREST)
            out = gray[..., None] * cfull[..., ::-1]                              # RGB -> BGR
        else:
            out = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        return np.clip(out * 255, 0, 255).astype(np.uint8)


def main():
    a = Anim()
    win = "ASCII Photo"
    cv2.namedWindow(win, cv2.WINDOW_AUTOSIZE)
    while True:
        p = min((time.time() - a.t0) / DURATION, 1.0)
        img = a.frame(p)
        H, W = img.shape[:2]
        s = min(1.0, MAX_W / W, MAX_H / H)
        if s < 1.0:
            img = cv2.resize(img, (int(W * s), int(H * s)), interpolation=cv2.INTER_AREA)
        cv2.imshow(win, img)
        k = cv2.waitKey(15) & 0xFF
        if k in (ord("q"), 27):
            break
        if k == ord("r"):
            a.reset()
        if k == ord("c"):
            a.color = not a.color
        if cv2.getWindowProperty(win, cv2.WND_PROP_VISIBLE) < 1:
            break
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
