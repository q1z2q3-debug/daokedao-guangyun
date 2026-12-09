# -*- coding: utf-8 -*-
"""田字格：300×300，楷字一格。用法 python3 scripts/fig/grid.py [n...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
PAPER = (247, 244, 238)
INK = (37, 33, 29)
LINE = (150, 140, 126)

CHARS = {1: '韵', 2: '東', 3: '先', 4: '董', 5: '送', 6: '屋', 7: '母', 8: '同', 9: '冬', 10: '鍾', 11: '江', 12: '支', 13: '脂', 14: '之', 15: '微', 16: '魚', 17: '虞', 18: '模', 19: '齊', 20: '佳', 21: '皆', 22: '灰', 23: '咍', 24: '真', 25: '諄', 26: '臻', 27: '文', 28: '欣', 29: '元', 30: '魂', 31: '痕', 32: '寒', 33: '桓', 34: '刪', 35: '山', 36: '先', 37: '仙', 38: '蕭', 39: '宵', 40: '肴', 41: '豪', 42: '歌', 43: '戈', 44: '麻', 45: '陽', 46: '唐', 47: '庚', 48: '清', 49: '青', 50: '蒸', 51: '登', 52: '尤', 53: '侯', 54: '幽', 55: '侵', 56: '覃', 57: '談', 58: '鹽', 59: '添', 60: '咸', 61: '銜', 62: '嚴', 63: '凡', 64: '董', 65: '腫', 66: '講', 67: '紙', 68: '旨', 69: '止', 70: '尾', 71: '語', 72: '麌', 73: '姥', 74: '薺', 75: '蟹', 76: '駭', 77: '賄', 78: '海', 79: '軫', 80: '凖', 81: '吻', 82: '隱', 83: '阮', 84: '混', 85: '很', 86: '旱', 87: '緩', 88: '潸', 89: '產', 90: '銑', 91: '獮', 92: '篠', 93: '小', 94: '巧', 95: '晧', 96: '哿', 97: '果', 98: '馬', 99: '養', 100: '蕩', 101: '梗', 102: '耿', 103: '靜', 104: '迥', 105: '拯', 106: '等', 107: '有', 108: '厚', 109: '黝', 110: '寑', 111: '感', 112: '敢', 113: '琰', 114: '忝', 115: '儼', 116: '豏', 117: '檻', 118: '范', 119: '送', 120: '宋', 121: '用', 122: '絳', 123: '寘', 124: '至', 125: '志', 126: '未', 127: '御', 128: '遇', 129: '暮', 130: '霽', 131: '祭', 132: '泰', 133: '卦', 134: '怪', 135: '夬', 136: '隊', 137: '代'}
SS = 2

def build(n):
    ch = CHARS[n]
    S = 300 * SS
    img = Image.new('RGB', (S, S), PAPER)
    d = ImageDraw.Draw(img)
    m = 24 * SS
    d.rectangle([m, m, S - m, S - m], outline=INK, width=SS)
    cx, cy = S // 2, S // 2
    for i in range(0, S - 2 * m, 6 * SS):
        d.line([m + i, cy, m + i + 3 * SS, cy], fill=LINE, width=max(1, SS // 2))
        d.line([cx, m + i, cx, m + i + 3 * SS], fill=LINE, width=max(1, SS // 2))
    f = ImageFont.truetype(SERIF, int(S * 0.46))
    bb = d.textbbox((0, 0), ch, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]), ch, font=f, fill=INK)
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'tian')
    os.makedirs(out, exist_ok=True)
    img.resize((300, 300), Image.LANCZOS).save(os.path.join(out, '%03d.png' % n))
    print('grid', n, ch)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(CHARS)
    for n in ns:
        build(n)
