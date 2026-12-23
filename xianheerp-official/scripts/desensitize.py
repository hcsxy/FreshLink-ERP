# -*- coding: utf-8 -*-
"""Desensitize official-site screenshots: companies, personal names, phones, stores, addresses."""
from __future__ import annotations

import re
import sys
from pathlib import Path

from PIL import Image, ImageFilter
from rapidocr_onnxruntime import RapidOCR

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "docs" / "截屏"
OUT = Path(__file__).resolve().parents[1] / "public" / "screens"

PHONE_RE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
PLATE_RE = re.compile(
    r"[京津沪渝冀豫云辽黑湘皖鲁新苏浙赣鄂桂甘晋蒙陕吉闽贵粤青藏川宁琼][A-Z][A-Z0-9]{4,6}"
)
COMPANY_RE = re.compile(
    r"("
    r"有限公司|有限责任|有限公|合作社|养殖场|农业投资|"
    r"牧业|屠宰活牛|食品有限|食品农行|食品-农行|农发牧|"
    r"个地工商|一号农夫|农夫（|农夫\(|农夫（广东）|农夫（中山）|"
    r"众康时代|小牧牛|谢家食品|牧臻食品|图兴牧|图兴|牧业|丰茂源|"
    r"投资邮政|邮政0093|农行5991|农行0273|中山分公司|广东分公司"
    r")"
)
NAME_CONTAINS = [
    "邓秋祥",
    "何雨娴",
    "朱东曲",
    "郝老板",
    "潘老板",
    "吴卓河",
    "马超群",
    "系统管理员",
    "营业员",
    "盈丰",
    "张小姐",
    "阿杰1",
    "金宝",
    "老慵",
    "老缅",
    "大刘",
    "梁总",
    "金马",
    "阿海",
    "四哥",
    "龙仔",
    "海尾",
    "土匪",
    "山仔",
    "老横",
    "牛杂1",
    "牛头皮",
    "小牧牛",
    "谭俏",
    "谢桂萍",
    "吴后继",
    "黄后继",
    "河仔",
    "高州微信",
    "一号农夫",
]
NAME_EXACT = {
    "管理员",
    "懂",
    "佳",
    "牛皮",
    "牛杂",
    "炳记",
    "老慵",
    "一号农夫",
    "谭俏",
    "谢桂萍",
}
POS_KEEP = {"牛杂", "牛皮"}
KEEP_EXACT = {
    "门店管理员",
    "区域门店管理员",
    "全部门店",
    "散客",
    "admin",
}
STORE_NAMES = (
    "默认总店",
    "淘金店",
    "建设新街市市场",
    "滨江东综合市场",
    "猎德新街市",
    "东山口肉菜市场",
    "东江汇市场",
    "体育东路",
    "中山区域门店管理员",
    "秀山屠宰场",
)
ADDRESS_RE = re.compile(r"(广东省|广州市|中山市|番禺区|天河区|越秀区|海珠区|沙溪镇|秀山|屠宰场)")

FOLDER_MAP = {"PC端": "pc", "手机端": "mobile", "POS端": "pos"}


def publish_name(alias: str, stem: str) -> str:
    # Linux 站点对中文文件名容易在上传时乱码，PC 截屏改用编号文件名。
    if alias == "pc":
        matched = re.search(r"_(\d+)_3$", stem)
        if matched:
            return f"pc-{matched.group(1)}.jpg"
    return f"{stem}.jpg"

# Extra cover for header chips that OCR may miss. Coordinates are original pixels.
SAFETY_MASKS = {
    "pc": [(3120, 12, 3760, 72)],
    "pos": [(2480, 12, 3480, 86), (8, 1720, 240, 1842)],
    "mobile": [],
}


def is_store_or_address(text: str) -> bool:
    compact = re.sub(r"[\s,，]", "", text or "")
    if not compact:
        return False
    if any(name in compact for name in STORE_NAMES):
        return True
    return bool(ADDRESS_RE.search(compact))


def is_sensitive(text: str, alias: str = "") -> bool:
    raw = (text or "").strip()
    if not raw:
        return False
    compact = re.sub(r"\s+", "", raw)
    if is_store_or_address(compact):
        return True
    if compact in KEEP_EXACT:
        return False
    if alias == "pos" and compact in POS_KEEP:
        return False
    if PHONE_RE.search(compact):
        return True
    plate_text = compact.replace("·", "").replace(".", "")
    if PLATE_RE.search(plate_text) and "如" not in compact and "例如" not in compact:
        return True
    if COMPANY_RE.search(compact):
        return True
    if any(name in compact for name in NAME_CONTAINS):
        return True
    if compact in NAME_EXACT:
        return True
    if compact.endswith("管理员") and "门店管理员" not in compact:
        return True
    return False


def box_rect(box, scale, pad, width, height, offset=(0, 0)):
    xs = [p[0] / scale + offset[0] for p in box]
    ys = [p[1] / scale + offset[1] for p in box]
    left = max(0, int(min(xs) - pad))
    top = max(0, int(min(ys) - pad))
    right = min(width, int(max(xs) + pad))
    bottom = min(height, int(max(ys) + pad))
    return left, top, right, bottom


def blur_region(image: Image.Image, rect):
    left, top, right, bottom = rect
    if right - left < 2 or bottom - top < 2:
        return
    crop = image.crop((left, top, right, bottom))
    radius = max(12, min(crop.size) // 2)
    blurred = crop.filter(ImageFilter.GaussianBlur(radius=radius))
    image.paste(blurred, (left, top))


def ocr_image(ocr: RapidOCR, image: Image.Image, tmp: Path, max_w: int):
    width, height = image.size
    target_w = max_w if width > max_w else width
    scale = target_w / width
    small = image if scale == 1 else image.resize((target_w, max(1, int(height * scale))), Image.Resampling.LANCZOS)
    tmp.parent.mkdir(parents=True, exist_ok=True)
    small.save(tmp)
    result, _ = ocr(str(tmp))
    tmp.unlink(missing_ok=True)
    return result or [], scale


def collect_hits(ocr: RapidOCR, image: Image.Image, alias: str, tmp: Path):
    width, height = image.size
    hits = []
    regions = [(image, (0, 0), 2400, 1)]
    header_h = min(height, 160 if alias != "mobile" else 120)
    regions.append((image.crop((0, 0, width, header_h)), (0, 0), width, 1))
    bottom_h = min(height, 280 if alias != "mobile" else 220)
    regions.append((image.crop((0, height - bottom_h, width, height)), (0, height - bottom_h), width, 1))
    # Clipped last rows are often only a few pixels tall; zoom them before OCR.
    clip_h = min(height, 72 if alias != "mobile" else 56)
    clip = image.crop((0, height - clip_h, width, height))
    zoom = clip.resize((clip.width * 2, clip.height * 2), Image.Resampling.LANCZOS)
    regions.append((zoom, (0, height - clip_h), zoom.width, 2))

    seen = set()
    for region, offset, max_w, zoom_factor in regions:
        result, scale = ocr_image(ocr, region, tmp, max_w=max_w)
        for item in result:
            text = item[1]
            if not is_sensitive(text, alias):
                continue
            rect = box_rect(item[0], scale * zoom_factor, pad=12, width=width, height=height, offset=offset)
            key = (text, rect)
            if key in seen:
                continue
            seen.add(key)
            hits.append((text, rect))
    return hits


def process_image(ocr: RapidOCR, src: Path, dest: Path, alias: str):
    image = Image.open(src).convert("RGB")
    width, height = image.size
    tmp = dest.with_suffix(".ocr.png")
    hits = collect_hits(ocr, image, alias, tmp)
    for _, rect in hits:
        blur_region(image, rect)

    for rect in SAFETY_MASKS.get(alias, []):
        sx = width / (3820 if alias != "mobile" else width)
        sy = height / (1850 if alias != "mobile" else height)
        scaled = (
            int(rect[0] * sx),
            int(rect[1] * sy),
            int(rect[2] * sx),
            int(rect[3] * sy),
        )
        blur_region(image, scaled)
        hits.append(("safety-mask", scaled))

    dest.parent.mkdir(parents=True, exist_ok=True)
    web = image.copy()
    if web.width > 1920:
        ratio = 1920 / web.width
        web = web.resize((1920, int(web.height * ratio)), Image.Resampling.LANCZOS)
    web.save(dest, format="JPEG", quality=84, optimize=True)

    # Store list showcase: cover name and address columns even if one OCR box is short.
    if dest.name in {"pc-375.jpg", "微信图片_20261220102247_375_3.jpg"}:
        published = Image.open(dest).convert("RGB")
        for rect in ((318, 276, 520, 800), (1030, 276, 1240, 800)):
            blur_region(published, rect)
        published.save(dest, format="JPEG", quality=84, optimize=True)

    # Second pass on the published JPEG, because clipped last rows are easy to miss.
    published = Image.open(dest).convert("RGB")
    remain = collect_hits(ocr, published, alias, tmp)
    if remain:
        for _, rect in remain:
            blur_region(published, rect)
        published.save(dest, format="JPEG", quality=84, optimize=True)
        hits.extend([(f"pass2:{text}", rect) for text, rect in remain])
    return [text for text, _ in hits]


def verify_outputs(ocr: RapidOCR):
    leftovers = []
    files = sorted(OUT.rglob("*.jpg"))
    tmp = OUT / "_verify.ocr.png"
    for path in files:
        alias = path.parent.name
        image = Image.open(path).convert("RGB")
        hits = collect_hits(ocr, image, alias, tmp)
        if hits:
            leftovers.append((path, [text for text, _ in hits]))
            print(f"LEAK {alias}/{path.name}", flush=True)
            for text, _ in hits:
                print(f"    - {text}", flush=True)
        else:
            print(f"OK {alias}/{path.name}", flush=True)
    tmp.unlink(missing_ok=True)
    return leftovers


def main():
    ocr = RapidOCR()
    args = sys.argv[1:]
    if args == ["--verify"]:
        leftovers = verify_outputs(ocr)
        print(f"leaks={len(leftovers)}", flush=True)
        return 1 if leftovers else 0

    only = set(args)
    files = []
    for folder, alias in FOLDER_MAP.items():
        src_dir = SRC / folder
        for path in sorted(src_dir.glob("*.png")):
            if only and path.stem not in only and path.name not in only:
                continue
            files.append((alias, path))

    print(f"processing {len(files)} screenshots", flush=True)
    for index, (alias, path) in enumerate(files, 1):
        dest = OUT / alias / publish_name(alias, path.stem)
        hits = process_image(ocr, path, dest, alias)
        print(f"[{index}/{len(files)}] {alias}/{path.name} masked={len(hits)}", flush=True)
        for hit in hits:
            print(f"    - {hit}", flush=True)
    print("done", flush=True)
    leftovers = verify_outputs(ocr)
    print(f"leaks={len(leftovers)}", flush=True)
    return 1 if leftovers else 0


if __name__ == "__main__":
    sys.exit(main())
