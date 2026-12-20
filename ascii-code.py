"""
ASCII art banane wali script (photo ya webcam se).

Install:   pip install opencv-python pillow numpy

Photo se:    python ascii_art.py photo.jpg
Colour me:   python ascii_art.py photo.jpg --color
Zyada detail: python ascii_art.py photo.jpg --cols 300
Sirf chehre: python ascii_art.py photo.jpg --crop 0,0.15,1,0.5 --cols 260
Live webcam: python ascii_art.py --webcam      (band karne ke liye q dabao)
"""
import argparse
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# dark -> bright. Jitna bhara hua character, utna bright pixel
CHARS = np.array(list(" .,:;i1tfLCG08@"))
CHAR_W, CHAR_H = 8, 14          # ek character ka pixel size (PNG me)
CHAR_ASPECT = CHAR_W / CHAR_H   # characters lambe hote hain, isliye rows kam rakhte hain


def to_ascii(img_bgr, cols):
    h, w = img_bgr.shape[:2]
    rows = max(1, int(cols * h / w * CHAR_ASPECT))

    # contrast pehle full-resolution pe badhao, phir chhota karo (aise chehra/aankhein bachti hain)
    gray_full = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    gray_full = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(10, 10)).apply(gray_full)
    blur = cv2.GaussianBlur(gray_full, (0, 0), 3)
    gray_full = cv2.addWeighted(gray_full, 1.8, blur, -0.8, 0)          # sharpen

    gray = cv2.resize(gray_full, (cols, rows), interpolation=cv2.INTER_AREA)
    small = cv2.resize(img_bgr, (cols, rows), interpolation=cv2.INTER_AREA)

    lo, hi = np.percentile(gray, (1, 99))
    gray = np.clip((gray.astype(np.float32) - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)

    idx = (gray.astype(np.float32) / 255 * (len(CHARS) - 1)).astype(int)
    return CHARS[idx], small, gray


def render_png(chars, small_bgr, gray, color):
    rows, cols = chars.shape
    font = None
    for name in ("consolab.ttf", "consola.ttf", "cour.ttf", "DejaVuSansMono-Bold.ttf", "DejaVuSansMono.ttf", "Menlo.ttc"):
        try:
            font = ImageFont.truetype(name, 12)   # Windows / Mac / Linux me jo font mile
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.load_default()
    canvas = Image.new("RGB", (cols * CHAR_W, rows * CHAR_H), (0, 0, 0))
    d = ImageDraw.Draw(canvas)
    for y in range(rows):
        for x in range(cols):
            if color:
                b, g, r = small_bgr[y, x]
                m = max(int(r), int(g), int(b), 1)
                k = 255 / m                          # colour ko bright kar do
                fill = (min(255, int(r * k)), min(255, int(g * k)), min(255, int(b * k)))
            else:
                v = int(110 + gray[y, x] * 0.57)      # video jaisa grey-white
                fill = (v, v, v)
            d.text((x * CHAR_W, y * CHAR_H), chars[y, x], font=font, fill=fill)
    return canvas


def photo_mode(path, cols, color, out, crop=None):
    img = cv2.imread(path)
    if img is None:
        raise SystemExit(f"Photo nahi mili: {path}")
    if crop:  # "x0,y0,x1,y1" fractions 0-1 me, jaise 0,0.15,1,0.5
        x0, y0, x1, y1 = crop
        h, w = img.shape[:2]
        img = img[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    chars, small, gray = to_ascii(img, cols)
    render_png(chars, small, gray, color).save(out + ".png")
    with open(out + ".txt", "w") as f:
        f.write("\n".join("".join(r) for r in chars))
    print("Ban gaya ->", out + ".png", "aur", out + ".txt")


def webcam_mode(cols, color):
    cap = cv2.VideoCapture(0)
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        chars, small, gray = to_ascii(frame, cols)
        pil = render_png(chars, small, gray, color)
        cv2.imshow("ASCII Eyes", cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR))
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("image", nargs="?")
    ap.add_argument("--cols", type=int, default=170, help="kitne characters chaude (zyada = detail)")
    ap.add_argument("--color", action="store_true")
    ap.add_argument("--webcam", action="store_true")
    ap.add_argument("--out", default="ascii_output")
    ap.add_argument("--crop", help="x0,y0,x1,y1 (0-1), jaise 0,0.15,1,0.5 sirf chehre ke liye")
    a = ap.parse_args()
    if a.webcam:
        webcam_mode(min(a.cols, 120), a.color)   # webcam me chhota rakho warna slow
    elif a.image:
        photo_mode(a.image, a.cols, a.color, a.out,
                   [float(v) for v in a.crop.split(",")] if a.crop else None)
    else:
        ap.print_help()
