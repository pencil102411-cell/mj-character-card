"""抹掉三格角色卡左格的五官，只留右侧特写一张正脸。原图不改，另存为 *_单脸.png。

用法：python erase_left_face.py 角色卡.png [更多图片 ...] [--box x,y,宽,高]
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np


def find_face(img):
    """在左格上部找正脸，返回原图坐标 (x, y, w, h)；找不到返回 None。"""
    h, w = img.shape[:2]
    crop = img[: int(h * 0.35), : int(w * 0.27)]
    scale = max(1.0, 1200 / crop.shape[1])  # 全身像的脸很小，放大后再检测
    gray = cv2.cvtColor(cv2.resize(crop, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    # 三格卡里全身像的脸高约为画面高度的 6%–16%
    lo, hi = int(h * 0.05 * scale), int(h * 0.2 * scale)
    for name in ("haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt2.xml"):
        cascade = cv2.CascadeClassifier(cv2.data.haarcascades + name)
        for neighbors in (6, 3):
            faces = cascade.detectMultiScale(gray, 1.05, neighbors, minSize=(lo, lo), maxSize=(hi, hi))
            if len(faces):
                x, y, fw, fh = max(faces, key=lambda f: f[2] * f[3])
                return tuple(int(v / scale) for v in (x, y, fw, fh))
    return None


def erase(img, box):
    x, y, w, h = box
    patch = img[y + h // 3 : y + 3 * h // 4, x + w // 3 : x + 2 * w // 3]
    if patch.size == 0:
        raise ValueError(f"脸的位置超出画面：{box}")
    skin = np.median(patch.reshape(-1, 3), axis=0)
    mask = np.zeros(img.shape[:2], np.float32)
    center = (int(x + w * 0.5), int(y + h * 0.54))
    cv2.ellipse(mask, center, (int(w * 0.36), int(h * 0.46)), 0, 0, 360, 1.0, -1)
    k = max(3, int(w * 0.06) | 1)
    mask = cv2.GaussianBlur(mask, (k, k), 0)[..., None]
    return (img * (1 - mask) + skin * mask).astype(np.uint8)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("images", nargs="+")
    p.add_argument("--box", help="手动指定左格脸的位置：x,y,宽,高（像素）")
    a = p.parse_args()
    if a.box and len(a.images) > 1:
        p.error("--box 一次只能处理一张图")
    failed = False
    for name in a.images:
        path = Path(name)
        # 用 imdecode / imencode 读写，避免 Windows 中文路径读不到
        img = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_COLOR) if path.is_file() else None
        if img is None:
            print(f"读不到图片：{path}")
            failed = True
            continue
        box = tuple(int(v) for v in a.box.split(",")) if a.box else find_face(img)
        if box is None:
            print(f"没找到左格的脸：{path}，请用 --box x,y,宽,高 指定")
            failed = True
            continue
        out = path.with_name(path.stem + "_单脸.png")
        cv2.imencode(".png", erase(img, box))[1].tofile(out)
        print(f"已保存：{out}（脸的位置 {','.join(map(str, box))}）")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
