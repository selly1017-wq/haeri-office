#!/usr/bin/env python3
"""해리 오피스 앱 아이콘 생성 (v18).

원본: assets/office-hero-cute.jpg (1440x810)
  - 민트 의자에 앉아 화이트 책상에서 키보드를 치는 연분홍 ㅊ 클레이 캐릭터
크롭: 캐릭터 머리부터 발끝, 민트 의자, 키보드, 민트 머그가 한 화면에
      들어오도록 정사각 600x600 (610,210)-(1210,810).
출력: 모든 아이콘 파일을 같은 구도로 다시 만든다.

사용: python3 tools/make-icons.py
"""
from PIL import Image, ImageFilter

SRC = "assets/office-hero-cute.jpg"
CROP = (610, 210, 1210, 810)   # left, top, right, bottom — 정사각
SIZES = {
    "assets/icon-1024.png": 1024,
    "assets/apple-touch-icon-512.png": 512,
    "assets/icon-192.png": 192,
    "assets/apple-touch-icon.png": 180,      # <link sizes="180x180">가 가리키는 파일
    "assets/apple-touch-icon-180.png": 180,
    "apple-touch-icon.png": 180,
    "assets/favicon-64.png": 64,
    "favicon.png": 64,
    "assets/favicon-32.png": 32,
}


def build(size: int) -> Image.Image:
    im = Image.open(SRC).convert("RGB").crop(CROP)
    im = im.resize((size, size), Image.LANCZOS)
    # 작은 크기일수록 살짝 선명하게 — 얼굴이 뭉개지지 않게
    if size <= 256:
        im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=2))
    return im


def main():
    for path, size in SIZES.items():
        build(size).save(path, format="PNG", optimize=True)
        print(f"{path}  {size}x{size}")


if __name__ == "__main__":
    main()
