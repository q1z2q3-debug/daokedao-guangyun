# -*- coding: utf-8 -*-
"""图一：纸本（1328×699），Pillow 分层手绘。"""
"""（广韵版）
画布 760×400，三倍超采（SS=3），落盘 resize 1328×699。
五色：纸(245,238,222) 墨(52,48,44) 淡(118,112,102) 赭(164,92,48) 白(250,247,240)
用法：python3 scripts/fig/scene.py [n...]
"""
import os, sys, random, math
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
W, H, SS = 760, 400, 3
KW = 0.95
PAPER = (245, 238, 222)
INK = (52, 48, 44)
FADE = (118, 112, 102)
ZHE = (164, 92, 48)
WHITE = (250, 247, 240)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig1')


def canvas():
    img = Image.new('RGB', (int(W * SS), int(H * SS)), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261208)
    for _ in range(int(9000 * KW)):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        c = rnd.randrange(18)
        d.point((x, y), fill=(236 - c, 229 - c, 212 - c))
    for _ in range(240):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        r = rnd.randrange(30, 130) * SS // 3
        d.ellipse([x - r, y - r, x + r, y + r], outline=(238, 231, 214))
    return img, d


def P(x, y):
    return (int(x * SS), int(y * SS))


def ink(d, pts, w=2.2, col=INK, jit=0.7):
    rnd = random.Random(hash(tuple(pts[:3])) % 99991)
    for k in range(2):
        pp = []
        for (x, y) in pts:
            pp.append(P(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)))
        d.line(pp, fill=col, width=max(1, int(w * SS * 0.7)))


def arc(d, cx, cy, r, a0, a1, w=2.0, col=INK):
    d.arc([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
          a0, a1, fill=col, width=max(1, int(w * SS * 0.7)))


def line(d, x0, y0, x1, y1, w=1.8, col=INK):
    d.line([P(x0, y0), P(x1, y1)], fill=col, width=max(1, int(w * SS * 0.7)))


def box(d, x0, y0, x1, y1, w=1.8, col=INK):
    ink(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w=w, col=col)


def dot(d, x, y, r=3, col=ZHE):
    d.ellipse([x * SS - r * SS, y * SS - r * SS, x * SS + r * SS, y * SS + r * SS], fill=col)


def txt(d, x, y, s, size=22, col=INK, bold=False, anchor='mm'):
    f = ImageFont.truetype(SERIF_B if bold else SERIF, int(size * SS))
    d.text((x * SS, y * SS), s, font=f, fill=col, anchor=anchor)


def caption(d, x, y, s, size=15, col=FADE):
    f = ImageFont.truetype(SERIF, int(size * SS))
    for i, ch in enumerate(s):
        d.text((x * SS, (y + i * size * 1.12) * SS), ch, font=f, fill=col, anchor='mt')


def seal(d, x, y, s=26):
    d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=ZHE)
    f = ImageFont.truetype(SERIF, int(s * 0.62 * SS))
    d.text(((x + s / 2) * SS, ((y + s * 0.28) * SS)), '潤', font=f, fill=PAPER, anchor='mm')
    d.text(((x + s / 2) * SS, ((y + s * 0.74) * SS)), '澤', font=f, fill=PAPER, anchor='mm')


# ---------- 场景 ----------

def sc_qie(d):
    """001 切：一枚韵简中分，上段为声，下段为韵，侧置一刀。"""
    txt(d, 320, 26, '廣韻序例　反切　一音中分，上取聲，下取韻', 13, FADE)
    # 简（竖长）
    box(d, 268, 96, 372, 322, w=1.6)
    line(d, 268, 168, 372, 168, w=2.4, col=ZHE)      # 切口
    txt(d, 320, 130, '聲', 24, INK, True)
    txt(d, 320, 226, '韻', 24, INK, True)
    txt(d, 320, 286, '調', 18, FADE)
    # 上下错位一丝，示两段可分
    line(d, 372, 168, 392, 164, w=1.0, col=FADE)
    line(d, 268, 168, 248, 172, w=1.0, col=FADE)
    # 刀（右侧，简笔）
    ink(d, [(468, 118), (498, 108), (514, 148), (504, 162), (486, 130), (468, 118)], w=1.4)
    ink(d, [(504, 158), (520, 176)], w=1.6)
    ink(d, [(490, 128), (506, 160)], w=0.7, col=FADE)
    txt(d, 500, 184, '切', 15, ZHE)
    # 两字注
    txt(d, 176, 160, '上字取聲', 11, FADE)
    txt(d, 176, 244, '下字取韻與調', 11, FADE)
    ink(d, [(214, 168), (262, 172)], w=0.6, col=FADE)
    ink(d, [(250, 250), (262, 246)], w=0.6, col=FADE)
    txt(d, 320, 356, '徳紅切　得　東', 12, FADE)
    caption(d, 692, 48, '廣韻序例　切')
    seal(d, 690, 330)


def sc_ershiba(d):
    """002 上平二十八韵：二十八简自右而左，三群三种结。"""
    txt(d, 250, 26, '廣韻卷一　上平聲　二十八韻　三群一線', 13, FADE)
    full = ['東', '冬', '鍾', '江', '支', '脂', '之', '微', '魚', '虞', '模', '齊',
            '佳', '皆', '灰', '咍', '真', '諄', '臻', '文', '欣', '元', '魂', '痕', '寒', '桓', '刪', '山']
    x0, step, top, h = 618, 17.6, 76, 222
    for i, nm in enumerate(full):
        x = x0 - i * step
        box(d, x - 7, top, x + 7, top + h, w=0.6, col=FADE)
        # 结：I 群 0-3 小方，II 群 4-10 双圈，III 群 11-27 单圈
        yb = top + h + 10
        if i < 4:
            line(d, x - 4, yb, x + 4, yb, w=1.0, col=ZHE)
            line(d, x - 4, yb + 4, x + 4, yb + 4, w=1.0, col=ZHE)
        elif i < 11:
            arc(d, x, yb + 5, 4.2, 0, 360, w=0.9, col=ZHE)
            arc(d, x, yb + 5, 1.8, 0, 360, w=0.7, col=ZHE)
        else:
            arc(d, x, yb + 5, 3.6, 0, 360, w=1.0, col=ZHE)
    # 标首尾与三群
    for i, nm in [(0, '東'), (3, '江'), (4, '支'), (10, '模'), (11, '齊'), (27, '山')]:
        x = x0 - i * step
        txt(d, x, top + 16, nm, 9, INK)
    txt(d, 300, 334, '一結　東冬鍾江　｜　二結　支脂之微魚虞模　｜　三結　其餘十七', 11, FADE)
    txt(d, 300, 360, '三群以結別之，非以聲類別之', 10, FADE)
    caption(d, 692, 48, '廣韻卷一　二十八韻')
    seal(d, 690, 330)


def sc_jium(d):
    """003 下平二十九韵之末：九枚收口小钟悬于一线。"""
    txt(d, 320, 26, '廣韻卷二　下平聲　末九韻皆收 -m　鐘口皆收', 13, FADE)
    m_rims = ['侵', '覃', '談', '鹽', '添', '咸', '銜', '嚴', '凡']
    ink(d, [(110, 96), (650, 96)], w=1.2, col=FADE)
    for i, nm in enumerate(m_rims):
        x = 126 + i * 56
        ink(d, [(x, 96), (x, 112)], w=0.8, col=FADE)
        # 钟形：肩弧、身竖、口平
        ink(d, [(x - 16, 158), (x - 12, 130), (x - 6, 116), (x + 6, 116), (x + 12, 130), (x + 16, 158)], w=1.5)
        line(d, x - 16, 158, x + 16, 158, w=2.2, col=ZHE)   # 口沿
        ink(d, [(x - 20, 162), (x + 20, 162)], w=1.0, col=FADE)
        txt(d, x, 186, nm, 12, INK)
        txt(d, x, 208, '-m', 10, FADE)
    txt(d, 300, 250, '陽聲收鼻　入聲收塞　一 -m 對一 -p', 11, FADE)
    # 下方示 -p 六韵
    p_rimes = ['緝', '合', '盍', '葉', '怗', '洽', '狎', '業', '乏']
    for i, nm in enumerate(p_rimes):
        x = 126 + i * 56
        box(d, x - 9, 292, x + 9, 320, w=0.8, col=FADE)
        line(d, x - 9, 292, x + 9, 292, w=1.6, col=ZHE)
        txt(d, x, 340, nm, 10, FADE)
    caption(d, 692, 48, '廣韻卷二　收 -m 之韻')
    seal(d, 690, 330)


def sc_wushi(d):
    """004 上声五十五韵：十一列五行的方格阵，末以两虚格示并合。"""
    txt(d, 300, 26, '廣韻卷三　上聲五十五韻　平五十七而少其二', 13, FADE)
    x0, y0, cw, chh, gx, gy = 132, 100, 25, 17, 7, 11
    names = {0: '董', 3: '紙', 27: '獮', 54: '范'}
    for k in range(55):
        r, c = divmod(k, 11)
        x = x0 + c * (cw + gx)
        y = y0 + r * (chh + gy)
        box(d, x, y, x + cw, y + chh, w=0.6, col=FADE)
        if k in names:
            txt(d, x + cw / 2, y + chh / 2 + 3, names[k], 8, INK)
    # 两虚格：冬之上、臻之上
    for (k, lab, tx) in [(1, '冬之上', 1), (19, '臻之上', 19)]:
        x = 500 + (0 if k == 1 else 40)
        box(d, x, 104 + (0 if k == 1 else 34), x + 46, 104 + (0 if k == 1 else 34) + 20, w=0.6, col=ZHE)
        txt(d, x + 23, 118 + (0 if k == 1 else 34), lab, 9, ZHE)
        r, c = divmod(tx, 11)
        tx0 = x0 + c * (cw + gx) + cw
        ty0 = y0 + r * (chh + gy) + chh / 2
        line(d, x, 114 + (0 if k == 1 else 34), tx0, ty0, w=0.6, col=ZHE)
    txt(d, 380, 300, '少二者：冬之上并入腫，臻之上并入隠', 11, FADE)
    txt(d, 380, 326, '并入非漏，乃字少而附', 11, FADE)
    txt(d, 380, 358, '五十五格具在，一格一韻', 10, FADE)
    caption(d, 692, 48, '廣韻卷三　五十五韻')
    seal(d, 690, 330)


def sc_liushi(d):
    """005 去声六十韵：瓦当圆纹，中央三门独高。"""
    txt(d, 300, 26, '廣韻卷四　去聲六十韻　祭・泰・廢有去無平', 13, FADE)
    cx, cy, r = 300, 210, 150
    arc(d, cx, cy, r, 0, 360, w=1.4, col=ZHE)
    arc(d, cx, cy, r - 16, 0, 360, w=0.8, col=FADE)
    arc(d, cx, cy, r - 46, 0, 360, w=0.8, col=FADE)
    # 六十道辐线，每 6 度一线
    for k in range(60):
        a = math.radians(k * 6)
        line(d, cx + (r - 46) * math.cos(a), cy + (r - 46) * math.sin(a),
             cx + r * math.cos(a), cy + r * math.sin(a), w=0.5, col=FADE)
    # 中央三门
    for i, nm in enumerate(['祭', '泰', '廢']):
        x = cx - 44 + i * 44
        box(d, x - 15, cy - 46, x + 15, cy + 30, w=1.4)   # 门高于纹
        ink(d, [(x - 15, cy - 46), (x, cy - 62), (x + 15, cy - 46)], w=1.2)
        txt(d, x, cy - 8, nm, 15, ZHE)
        txt(d, x, cy + 52, '無平', 9, FADE)
    txt(d, cx, cy + 116, '六十　多於平聲者三', 11, FADE)
    txt(d, 480, 330, '有去必有平　此三韻解不通', 10, FADE)
    caption(d, 692, 48, '廣韻卷四　六十韻')
    seal(d, 690, 330)


def sc_sanse(d):
    """006 入声三十四韵：三列，三种塞尾，三样结。"""
    txt(d, 300, 26, '廣韻卷五　入聲三十四韻　-k・-t・-p 三塞', 13, FADE)
    cols = [('-k', '屋沃燭覺藥鐸陌麥昔錫職德', 120, 'square'),
            ('-t', '質術櫛物迄月没曷末黠鎋屑薛', 340, 'diamond'),
            ('-p', '緝合盍葉怗洽狎業乏', 560, 'round')]
    for (lab, s, x, kn) in cols:
        box(d, x - 20, 96, x + 20, 104 + len(s) * 11 + 10, w=0.9, col=FADE)
        txt(d, x, 82, lab, 13, ZHE)
        for i in range(len(s)):
            y = 108 + i * 11
            line(d, x - 13, y, x + 7, y, w=0.5, col=FADE)   # 字位小横
            dot(d, x + 12, y, 1.2, FADE)
        # 结
        yb = 300
        if kn == 'square':
            box(d, x - 5, yb, x + 5, yb + 10, w=1.0, col=ZHE)
        elif kn == 'diamond':
            ink(d, [(x, yb), (x + 5, yb + 5), (x, yb + 10), (x - 5, yb + 5), (x, yb)], w=1.0, col=ZHE)
        else:
            arc(d, x, yb + 5, 5, 0, 360, w=1.2, col=ZHE)
        txt(d, x, yb + 30, {'square': '一結', 'diamond': '二結', 'round': '三結'}[kn], 9, FADE)
    txt(d, 300, 330, '陽聲鼻尾配入聲塞尾　-ng・-n・-m 各有其對', 11, FADE)
    txt(d, 300, 358, '束之長短即韻之多少　十五・十四・九', 10, FADE)
    caption(d, 692, 48, '廣韻卷五　三十四韻')
    seal(d, 690, 330)


def sc_jingwei(d):
    """007 经纬：横为韵，纵为纽，交点落定一音。"""
    txt(d, 300, 26, '廣韻附論　韻為經　紐為緯　一交而定一音', 13, FADE)
    x0, y0, cw, ch = 340, 96, 46, 34
    # 横线（韵目简写 6 条）
    ys = ['東', '鍾', '支', '真', '先', '陽']
    for i in range(6):
        line(d, x0, y0 + i * ch, x0 + 5 * cw, y0 + i * ch, w=0.7, col=FADE)
        txt(d, x0 - 22, y0 + i * ch + 4, ys[i], 11, INK)
    # 纵线（纽简写 5 条）
    ns = ['見', '端', '幫', '精', '影']
    for j in range(5):
        line(d, x0 + j * cw, y0, x0 + j * cw, y0 + 5 * ch, w=0.7, col=FADE)
        txt(d, x0 + j * cw, y0 - 10, ns[j], 11, INK)
    # 交点
    for i in range(6):
        for j in range(5):
            dot(d, x0 + j * cw, y0 + i * ch, 2.0, ZHE)
    dot(d, x0 + 0 * cw, y0 + 0 * ch, 4.2, ZHE)
    txt(d, x0 + 18, y0 - 6, '一交', 9, ZHE)
    txt(d, 300, 330, '左為紐　上為韻　交點即小韻之首', 11, FADE)
    txt(d, 300, 358, '徳紅切　上字歸端　下字歸東', 10, FADE)
    caption(d, 692, 48, '廣韻附論　經與緯')
    seal(d, 690, 330)


def sc_dong(d):
    """008 東第一：一韵之格，三十四小韵各为户。"""
    txt(d, 300, 26, '廣韻卷一　東第一　獨用　一韻三十四小韻', 13, FADE)
    box(d, 96, 78, 630, 306, w=1.4)
    # 34 圆，6 列 6 行，半径按字数开方
    counts = [17, 45, 4, 7, 15, 3, 4, 9, 9, 6, 4, 2, 6, 7, 3, 7, 7, 8,
              7, 6, 14, 13, 27, 27, 22, 5, 8, 15, 9, 21, 10, 6, 1, 3]
    labs = {0: '東', 1: '同', 22: '蒙', 23: '籠', 24: '洪', 29: '葼'}
    for i, c in enumerate(counts):
        col, row = i % 6, i // 6
        cx, cy = 130 + col * 88, 108 + row * 36
        r = 4 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 11, ZHE, True)
    txt(d, 300, 330, '圓之大小，即小韻收字之數：同 45、蒙 27、籠 27、洪 22、葼 21', 12, FADE)
    txt(d, 300, 356, '一韻之內，聲同者聚為一戶；戶有大小，格無大小', 12, INK)
    caption(d, 692, 48, '廣韻卷一　東第一')
    seal(d, 690, 330)


def sc_dong2(d):
    """009 冬第二：一格十户，与鍾同用。"""
    txt(d, 300, 26, '廣韻卷一　冬第二　鍾同用　一韻十小韻', 13, FADE)
    box(d, 78, 80, 470, 300, w=1.4)
    counts = [7, 22, 11, 12, 2, 4, 3, 2, 2, 1]
    labs = {0: '冬', 1: '彤', 2: '賨', 3: '農'}
    for i, c in enumerate(counts):
        col, row = i % 5, i // 5
        cx, cy = 116 + col * 82, 120 + row * 74
        r = 4 + math.sqrt(c) * 4.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 12, ZHE, True)
    # 鍾格（示意，右侧偏小）
    box(d, 512, 108, 620, 272, w=1.2, col=FADE)
    txt(d, 566, 128, '鍾', 14, INK, True)
    for k in range(3):
        cx, cy = 540 + k * 30, 180
        d.ellipse([P(cx - 16, cy - 16), P(cx + 16, cy + 16)], outline=FADE, width=1)
    # 桥
    ink(d, [(474, 190), (508, 190)], w=1.6, col=ZHE)
    txt(d, 491, 176, '同用', 11, ZHE)
    txt(d, 566, 250, '一格一界，此界可通', 10, FADE)
    txt(d, 300, 330, '冬 7、彤 22、賨 11、農 12、攻 2、䃔 4、䃧 3、宗 2、鬆 2、炵 1', 12, FADE)
    txt(d, 300, 356, '收六十六字；同用者，押韻之許可，非音之相同', 12, INK)
    caption(d, 692, 48, '廣韻卷一　冬第二')
    seal(d, 690, 330)


def sc_zhong(d):
    """010 鍾第三：一格十八户，容最大。"""
    txt(d, 300, 26, '廣韻卷一　鍾第三　冬同用　一韻十八小韻', 13, FADE)
    box(d, 90, 80, 560, 300, w=1.4)
    counts = [18, 9, 6, 4, 11, 35, 5, 10, 4, 16, 8, 7, 8, 16, 10, 16, 6, 2]
    labs = {0: '鍾', 5: '容', 13: '峰'}
    for i, c in enumerate(counts):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 80, 116 + row * 60
        r = 4 + math.sqrt(c) * 3.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 11, ZHE, True)
    # 鍾鐘二字并列
    box(d, 576, 108, 662, 190, w=1.0, col=FADE)
    txt(d, 602, 140, '鍾', 18, INK, True)
    txt(d, 640, 140, '鐘', 18, INK, True)
    txt(d, 619, 172, '一音兩形', 9, FADE)
    txt(d, 619, 214, '酒器與樂器', 9, FADE)
    txt(d, 300, 330, '鍾 18、龍 9、舂 6、松 4、衝 11、容 35、封 5、胷 10 ……', 12, FADE)
    txt(d, 300, 356, '十八戶約一百九十字；容之一戶三十五，為全韻之最', 12, INK)
    caption(d, 692, 48, '廣韻卷一　鍾第三')
    seal(d, 690, 330)


def sc_jiang(d):
    """011 江第四：窄韵独用，一墙隔之。"""
    txt(d, 300, 26, '廣韻卷一　江第四　獨用　一韻十八小韻', 13, FADE)
    box(d, 82, 84, 400, 296, w=1.4)
    counts = [11, 14, 8, 9, 4, 8, 5, 2, 7, 5, 4, 1, 12, 6, 5, 2, 1, 4]
    labs = {0: '江', 1: '厖', 12: '腔'}
    for i, c in enumerate(counts):
        col, row = i % 5, i // 5
        cx, cy = 116 + col * 62, 112 + row * 44
        r = 3 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 10, ZHE, True)
    # 墙
    for y in range(96, 290, 10):
        ink(d, [(430, y), (434, y + 8)], w=1.0, col=ZHE)
    txt(d, 432, 74, '獨用之界', 11, ZHE)
    # 对照三格
    txt(d, 560, 108, '東　356 字', 11, FADE)
    txt(d, 560, 146, '冬　 65 字（鍾同用）', 11, FADE)
    txt(d, 560, 184, '鍾　190 字（冬同用）', 11, FADE)
    txt(d, 560, 232, '江　108 字（獨用）', 12, ZHE, True)
    txt(d, 560, 262, '窄而獨立，界不由字數', 10, FADE)
    txt(d, 300, 330, '江 11、厖 14、囱 9、邦 4、栙 8、腔 12、幢 6 ……', 12, FADE)
    txt(d, 300, 356, '十八戶一百八十字；江之獨用，是音理之界，非功令之寬', 12, INK)
    caption(d, 692, 48, '廣韻卷一　江第四')
    seal(d, 690, 330)


def sc_zhi(d):
    """012 支第五：五十六户，与脂之三韵同用。"""
    txt(d, 300, 26, '廣韻卷一　支第五　脂之同用　一韻五十六小韻', 13, FADE)
    box(d, 80, 84, 470, 296, w=1.4)
    for i in range(56):
        col, row = i % 8, i // 8
        cx, cy = 108 + col * 46, 104 + row * 28
        r = 5 + (3 if i in (0, 1, 2, 12, 25) else 0)
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in (0, 1, 2) else FADE, width=1)
    txt(d, 108, 100, '支', 9, ZHE, True)
    txt(d, 154, 100, '移', 9, ZHE, True)
    # 三韵桥
    for (x, lab) in ((504, "支"), (582, "脂"), (660, "之")):
        box(d, x - 26, 112, x + 26, 172, w=1.0, col=FADE)
        txt(d, x, 142, lab, 15, INK, True)
    ink(d, [(518, 142), (544, 142)], w=1.2, col=ZHE)
    ink(d, [(596, 142), (622, 142)], w=1.2, col=ZHE)
    txt(d, 570, 96, '三韻同用', 9, ZHE)
    txt(d, 602, 126, '同', 9, ZHE)
    txt(d, 570, 200, '通押，如一大韻', 10, FADE)
    txt(d, 570, 226, '支五十六戶　脂之各數十戶', 9, FADE)
    txt(d, 300, 330, '支、移、爲、嬀、逶、糜、羸、隨、虧、闚、奇、祇、宜、皮、離 ……', 12, FADE)
    txt(d, 300, 356, '五十六戶，平聲第一巨韻；三韻同用，故支之窄不為病', 12, INK)
    caption(d, 692, 48, '廣韻卷一　支第五')
    seal(d, 690, 330)


def sc_zhi2(d):
    """013 脂第六：六十二户，与之同用。"""
    txt(d, 300, 26, '廣韻卷一　脂第六　之同用　一韻四十一小韻', 13, FADE)
    box(d, 80, 84, 470, 296, w=1.4)
    for i in range(41):
        col, row = i % 8, i // 8
        cx, cy = 106 + col * 46, 102 + row * 26
        big = 3 if i in (0, 1, 2) else 0
        r = 4 + big
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in (0, 1, 2) else FADE, width=1)
    txt(d, 106, 98, '脂', 8, ZHE, True)
    # 两韵桥：脂—之
    for (x, lab) in ((530, '脂'), (628, '之')):
        box(d, x - 30, 112, x + 30, 174, w=1.0, col=FADE)
        txt(d, x, 143, lab, 15, INK, True)
    ink(d, [(560, 143), (598, 143)], w=1.2, col=ZHE)
    txt(d, 579, 108, '同用', 9, ZHE)
    txt(d, 579, 200, '脂與之通押', 10, FADE)
    txt(d, 579, 226, '支亦在其中', 10, FADE)
    txt(d, 300, 330, '脂、姨、師、毗、咨、飢、鴟、茨、尼、墀、私、尸、伊、梨、龜、錐 ……', 12, FADE)
    txt(d, 300, 356, '四十一戶；脂凝而支分，兩韻並列而音相近', 12, INK)
    caption(d, 692, 48, '廣韻卷一　脂第六')
    seal(d, 690, 330)


def sc_zhi3(d):
    """014 之第七：二十五户，独用。"""
    txt(d, 300, 26, '廣韻卷一　之第七　獨用　一韻二十五小韻', 13, FADE)
    box(d, 100, 86, 460, 290, w=1.4)
    counts = [4, 27, 7, 2, 3, 2, 2, 2, 21, 2, 12, 7, 2, 2, 15, 2, 4, 3, 2, 2, 14, 1, 1, 1, 1]
    labs = {1: '飴', 8: '而', 14: '僖', 20: '茲'}
    for i, c in enumerate(counts):
        col, row = i % 5, i // 5
        cx, cy = 136 + col * 66, 110 + row * 42
        r = 4 + math.sqrt(c) * 3.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 10, ZHE, True)
    txt(d, 480, 130, '之', 20, INK, True)
    txt(d, 480, 162, '止而切　止也', 9, FADE)
    txt(d, 480, 196, '㞢：篆文象芝草形', 9, FADE)
    txt(d, 480, 234, '出也　往也　適也', 9, ZHE)
    txt(d, 300, 326, '之 4、飴 27、時 7、而 21、僖 15、茲 14、詞 7 ……', 12, FADE)
    txt(d, 300, 354, '二十五戶；一字之戶凡四（茬・漦・抾・䀵）', 12, INK)
    caption(d, 692, 48, '廣韻卷一　之第七')
    seal(d, 690, 330)


def sc_wei(d):
    """015 微第八：十四户，独用。"""
    txt(d, 300, 26, '廣韻卷一　微第八　獨用　一韻十四小韻', 13, FADE)
    box(d, 110, 90, 450, 286, w=1.4)
    counts = [8, 6, 15, 4, 3, 5, 6, 4, 5, 3, 8, 2, 2, 3]
    labs = {2: '幃', 10: '依'}
    for i, c in enumerate(counts):
        col, row = i % 5, i // 5
        cx, cy = 148 + col * 64, 118 + row * 52
        r = 5 + math.sqrt(c) * 4.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 11, ZHE, True)
    txt(d, 148, 112, '微', 9, ZHE, True)
    txt(d, 468, 120, '妙也　細也　少也', 9, FADE)
    txt(d, 468, 148, '説文曰：隱行也', 10, ZHE)
    txt(d, 468, 178, '三訓皆自隱生', 9, FADE)
    txt(d, 300, 326, '微、揮、幃 15、霏、猆、肥、威、祈、機、希、依 8、沂、巍、歸、蘬', 11, FADE)
    txt(d, 300, 354, '十四戶；字少而常用，形容之字多聚於此', 12, INK)
    caption(d, 692, 48, '廣韻卷一　微第八')
    seal(d, 690, 330)


def sc_yu(d):
    """016 鱼第九：二十四户，开口独用。"""
    txt(d, 300, 26, '廣韻卷一　魚第九　獨用　一韻二十四小韻', 13, FADE)
    box(d, 100, 88, 450, 288, w=1.4)
    counts = [10, 2, 7, 4, 3, 4, 5, 6, 6, 4, 11, 3, 4, 4, 6, 17, 7, 4, 5, 4, 4, 3, 2, 2]
    labs = {0: '魚', 15: '臚', 10: '疏'}
    for i, c in enumerate(counts):
        col, row = i % 6, i // 6
        cx, cy = 128 + col * 52, 112 + row * 40
        r = 4 + math.sqrt(c) * 3.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    txt(d, 572, 118, '魚：開口三等', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '虞．模：合口', 9, FADE, anchor='lm')
    txt(d, 572, 174, '魚獨用，虞模同用', 9, FADE, anchor='lm')
    txt(d, 572, 210, '今音皆讀 yu', 9, FADE, anchor='lm')
    txt(d, 300, 326, '魚 10、書 7、疏 11、臚 17、諸 7、鉏 6、豬 6 ……', 11, FADE)
    txt(d, 300, 354, '二十四戶；開口之韻，字多日常', 12, INK)
    caption(d, 692, 48, '廣韻卷一　魚第九')
    seal(d, 690, 330)


def sc_yu2(d):
    """017 虞第十：二十七户，与模同用。"""
    txt(d, 300, 26, '廣韻卷一　虞第十　模同用　一韻二十七小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [10, 2, 6, 4, 3, 4, 5, 6, 5, 2, 12, 4, 4, 10, 4, 4, 5, 3, 3, 4, 3, 3, 5, 4, 14, 2, 2]
    labs = {0: '虞', 10: '殊', 24: '拘'}
    for i, c in enumerate(counts):
        col, row = i % 6, i // 6
        cx, cy = 124 + col * 52, 108 + row * 38
        r = 4 + math.sqrt(c) * 2.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    for (x, lab) in ((490, '虞'), (580, '模')):
        box(d, x - 26, 110, x + 26, 170, w=1.0, col=FADE)
        txt(d, x, 140, lab, 14, INK, True)
    ink(d, [(516, 140), (554, 140)], w=1.2, col=ZHE)
    txt(d, 572, 106, '同用', 9, ZHE, anchor='lm')
    txt(d, 572, 196, '虞模通押', 9, FADE, anchor='lm')
    txt(d, 572, 224, '皆合口', 9, FADE, anchor='lm')
    txt(d, 300, 326, '虞 10、芻 2、無 6、于 4、衢 4、儒 5、須 6、殊 12、朱 10、拘 14 ……', 11, FADE)
    txt(d, 300, 354, '二十七戶；合口三等，字多雅言', 12, INK)
    caption(d, 692, 48, '廣韻卷一　虞第十')
    seal(d, 690, 330)


def sc_mu(d):
    """018 模第十一：十八户，胡三十与徒三十一为双巨户。"""
    txt(d, 300, 26, '廣韻卷一　模第十一　獨用　一韻十八小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [4, 10, 30, 3, 31, 3, 3, 4, 4, 5, 4, 4, 5, 13, 3, 6, 3, 12]
    labs = {2: '胡', 4: '徒'}
    for i, c in enumerate(counts):
        col, row = i % 5, i // 5
        cx, cy = 140 + col * 82, 122 + row * 52
        r = 5 + math.sqrt(c) * 3.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 10, ZHE, True)
    txt(d, 572, 108, '胡 30、徒 31', 12, ZHE, anchor='lm')
    txt(d, 572, 136, '兩戶幾占全韻之半', 10, FADE, anchor='lm')
    txt(d, 572, 172, '模 4、酺 10、逋 13、麤 6', 10, FADE, anchor='lm')
    txt(d, 572, 198, '其餘多一二字', 10, FADE, anchor='lm')
    txt(d, 572, 232, '合口一等', 10, INK, anchor='lm')
    txt(d, 572, 258, '無介音，字多俗用', 10, FADE, anchor='lm')
    txt(d, 300, 326, '模、酺、胡、孤、徒、奴、呼、吾、租、盧、蘇、徂、烏、逋、枯、麤、㻌、都', 10, FADE)
    txt(d, 300, 354, '十八戶；胡徒二戶獨盛，俗語之名多在此', 12, INK)
    caption(d, 692, 48, '廣韻卷一　模第十一')
    seal(d, 690, 330)


def sc_qi(d):
    """019 齊第十二：二十五户，西十六为最大。"""
    txt(d, 300, 26, '廣韻卷一　齊第十二　獨用　一韻二十五小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [9, 3, 4, 3, 3, 2, 10, 3, 2, 2, 6, 16, 3, 7, 2, 3, 6, 4, 8, 4, 3, 3, 2, 1, 3]
    labs = {0: '齊', 6: '雞', 11: '西'}
    for i, c in enumerate(counts):
        col, row = i % 5, i // 5
        cx, cy = 132 + col * 74, 110 + row * 40
        r = 4 + math.sqrt(c) * 3.1
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    txt(d, 572, 108, '西 16、雞 10、齊 9', 11, ZHE, anchor='lm')
    txt(d, 572, 134, '谿 8、鼙 7、醯 6', 10, FADE, anchor='lm')
    txt(d, 572, 160, '迷 6、泥 4、圭 4', 10, FADE, anchor='lm')
    txt(d, 572, 190, '開口四等與', 10, INK, anchor='lm')
    txt(d, 572, 214, '合口四等並存', 10, INK, anchor='lm')
    txt(d, 572, 244, '字多器物與', 10, FADE, anchor='lm')
    txt(d, 572, 268, '日常之稱', 10, FADE, anchor='lm')
    txt(d, 300, 326, '齊、黎、妻、低、嗁、豍、雞、奚、鷖、倪、醯、西、梯、鼙 ……', 10, FADE)
    txt(d, 300, 354, '二十五戶；西十六獨盛，雞十次之', 12, INK)
    caption(d, 692, 48, '廣韻卷一　齊第十二')
    seal(d, 690, 330)


def sc_jia(d):
    """020 佳第十三：十六户，釵九为最大。"""
    txt(d, 300, 26, '廣韻卷一　佳第十三　皆同用　一韻十六小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [2, 8, 7, 7, 3, 2, 3, 9, 4, 3, 7, 5, 2, 2, 1, 2]
    labs = {0: '佳', 7: '釵', 10: '崖'}
    for i, c in enumerate(counts):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 92, 118 + row * 58
        r = 5 + math.sqrt(c) * 3.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    txt(d, 572, 112, '釵 9、㥟 8', 11, ZHE, anchor='lm')
    txt(d, 572, 140, '牌 7、媧 7、崖 7', 10, FADE, anchor='lm')
    txt(d, 572, 168, '娃 5、竵 4', 10, FADE, anchor='lm')
    txt(d, 572, 198, '二等開口為主', 10, INK, anchor='lm')
    txt(d, 572, 226, '合口僅數戶', 10, FADE, anchor='lm')
    txt(d, 572, 256, '（媧、蛙、咼、竵）', 9, FADE, anchor='lm')
    txt(d, 300, 326, '佳、㥟、牌、媧、蛙、咼、柴、釵、竵、䍲、崖、娃、崽、㗨、扠、䁲', 10, FADE)
    txt(d, 300, 354, '十六戶；釵九為最大，戶多而字寡', 12, INK)
    caption(d, 692, 48, '廣韻卷一　佳第十三')
    seal(d, 690, 330)


def sc_jie(d):
    """021 皆第十四：二十四户，皆十九为最大。"""
    txt(d, 300, 26, '廣韻卷一　皆第十四　佳同用　一韻二十四小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [19, 1, 9, 6, 4, 2, 3, 4, 2, 2, 2, 4, 1, 4, 1, 1, 4, 1, 2, 2, 1, 1, 1, 2]
    labs = {0: '皆', 2: '諧'}
    for i, c in enumerate(counts):
        col, row = i % 6, i // 6
        cx, cy = 134 + col * 62, 112 + row * 44
        r = 3 + math.sqrt(c) * 2.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    txt(d, 572, 112, '皆 19、諧 9', 11, ZHE, anchor='lm')
    txt(d, 572, 140, '排 6、乖 4、豺 4', 10, FADE, anchor='lm')
    txt(d, 572, 168, '埋 4、崴 4、揩 4', 10, FADE, anchor='lm')
    txt(d, 572, 198, '其餘戶多一二字', 10, FADE, anchor='lm')
    txt(d, 572, 228, '皆為俱詞，虛字居首', 10, INK, anchor='lm')
    txt(d, 300, 326, '皆、諧、排、乖、懷、匯、豺、差、虺、埋、齋、崴、唻、揩、摨、崽、搋、䐯、膗', 10, FADE)
    txt(d, 300, 354, '二十四戶；皆十九獨盛，虛字領一韻', 12, INK)
    caption(d, 692, 48, '廣韻卷一　皆第十四')
    seal(d, 690, 330)


def sc_hui(d):
    """022 灰第十五：十八户，枚磓各十五为最大。"""
    txt(d, 300, 26, '廣韻卷一　灰第十五　咍同用　一韻十八小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [6, 6, 11, 13, 15, 10, 13, 13, 6, 15, 6, 5, 12, 3, 8, 5, 7, 3, 4]
    labs = {4: '枚', 9: '磓', 3: '囘'}
    for i, c in enumerate(counts):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 74, 112 + row * 44
        r = 3 + math.sqrt(c) * 2.7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    txt(d, 572, 112, '枚 15、磓 15', 11, ZHE, anchor='lm')
    txt(d, 572, 140, '囘 13、雷 13、穨 13', 10, FADE, anchor='lm')
    txt(d, 572, 168, '裵 12、隈 11、傀 10', 10, FADE, anchor='lm')
    txt(d, 572, 198, '戶多而字不寡', 10, INK, anchor='lm')
    txt(d, 572, 226, '合口一等', 10, FADE, anchor='lm')
    txt(d, 300, 326, '灰、恢、隈、囘、枚、傀、雷、穨、崔、磓、摧、裵、桮、肧、鮠、嗺', 10, FADE)
    txt(d, 300, 354, '十八戶；枚磓各十五，灰戶僅六字', 12, INK)
    caption(d, 692, 48, '廣韻卷一　灰第十五')
    seal(d, 690, 330)


def sc_hai(d):
    """023 咍第十六：十六户，来二十五为大。"""
    txt(d, 300, 26, '廣韻卷一　咍第十六　灰同用　一韻十六小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [3, 5, 6, 15, 9, 25, 12, 4, 2, 7, 8, 8, 7, 1, 2, 1]
    labs = {5: '來', 3: '臺'}
    for i, c in enumerate(counts):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 94, 116 + row * 56
        r = 4 + math.sqrt(c) * 3.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    txt(d, 572, 112, '來 25、臺 15、烖 12', 10, ZHE, anchor='lm')
    txt(d, 572, 140, '裁 9、孩 8、鰓 8、皚 7', 10, FADE, anchor='lm')
    txt(d, 572, 168, '胎 7、哀 6、開 5', 10, FADE, anchor='lm')
    txt(d, 572, 198, '開口一等', 10, INK, anchor='lm')
    txt(d, 572, 226, '來戶二十五字，', 10, FADE, anchor='lm')
    txt(d, 572, 250, '一族之字皆歸之', 10, FADE, anchor='lm')
    txt(d, 300, 326, '咍、開、哀、臺、裁、來、烖、猜、胎、孩、鰓、皚、能、㹗……', 10, FADE)
    txt(d, 300, 354, '十六戶；來二十五獨盛，來族盡聚一戶', 12, INK)
    caption(d, 692, 48, '廣韻卷一　咍第十六')
    seal(d, 690, 330)


def sc_zhen(d):
    """024 真第十七：三十三户，因二十三、珉十九为大。"""
    txt(d, 300, 26, '廣韻卷一　真第十七　諄臻同用　一韻三十三小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [16, 3, 23, 3, 13, 3, 2, 3, 2, 16, 10, 2, 5, 3, 2, 5, 6, 3, 2, 1, 5, 10, 16, 1, 6, 4, 2, 19, 2, 3, 4, 13, 5]
    labs = {0: '真', 2: '因', 27: '珉', 9: '申'}
    for i, c in enumerate(counts):
        col, row = i % 6, i // 6
        cx, cy = 132 + col * 62, 104 + row * 34
        r = 3 + math.sqrt(c) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '因 23、珉 19', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '真 16、申 16、銀 16', 9, FADE, anchor='lm')
    txt(d, 572, 156, '辰 13、彬 13、賔 10', 9, FADE, anchor='lm')
    txt(d, 572, 182, '頻 10、津 5', 9, FADE, anchor='lm')
    txt(d, 572, 212, '三十三戶，平聲巨韻', 9, INK, anchor='lm')
    txt(d, 572, 238, '開口三等為主', 9, FADE, anchor='lm')
    txt(d, 572, 264, '合口（筠、囷、贇）', 8, FADE, anchor='lm')
    txt(d, 572, 286, '附於末', 8, FADE, anchor='lm')
    txt(d, 300, 326, '真、㺦、因、新、辰、仁、神、親、礥、申、賔、珍、陳、津、瞋、秦、寅 ……', 9, FADE)
    txt(d, 300, 354, '三十三戶；因二十三為最大，真韻字二百餘', 11, INK)
    caption(d, 692, 48, '廣韻卷一　真第十七')
    seal(d, 690, 330)


def sc_zhun(d):
    """025 谆第十八：十七户，旬十七为最大。"""
    txt(d, 300, 26, '廣韻卷一　諄第十八　臻同用　一韻十七小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [5, 8, 2, 4, 13, 4, 5, 15, 3, 10, 5, 1, 1, 2, 17, 4, 2]
    labs = {14: '旬', 7: '淪', 4: '純'}
    for i, c in enumerate(counts):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 94, 114 + row * 44
        r = 4 + math.sqrt(c) * 3.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 9, ZHE, True)
    txt(d, 572, 110, '旬 17、淪 15、純 13', 9, FADE, anchor='lm')
    txt(d, 572, 136, '逡 10、椿 8', 9, FADE, anchor='lm')
    txt(d, 572, 162, '諄 5、脣 5、遵 5、均 4', 9, FADE, anchor='lm')
    txt(d, 572, 194, '十七戶，全為合口', 9, INK, anchor='lm')
    txt(d, 572, 220, '三等', 9, INK, anchor='lm')
    txt(d, 572, 250, '字多水、木、', 8, FADE, anchor='lm')
    txt(d, 572, 272, '動作之名', 8, FADE, anchor='lm')
    txt(d, 300, 326, '諄、椿、荀、純、犉、脣、淪、屯、逡、遵、春、鷷、勻、旬、均、砏', 9, FADE)
    txt(d, 300, 354, '十七戶；旬十七為最大，全韻皆合口三等', 11, INK)
    caption(d, 692, 48, '廣韻卷一　諄第十八')
    seal(d, 690, 330)


def sc_zhen19(d):
    """026 臻第十九：五户，全书最小之韵之一。"""
    txt(d, 300, 26, '廣韻卷一　臻第十九　諄同用　一韻五小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    counts = [(11, '臻'), (20, '莘'), (3, '榛'), (1, ''), (1, '')]
    for i, (c, lab) in enumerate(counts):
        cx, cy = 160 + i * 66, 168
        r = 6 + math.sqrt(c) * 5.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab else FADE, width=1)
        if lab:
            txt(d, cx, cy, lab, 11, ZHE, True)
    txt(d, 572, 120, '莘 20、臻 11', 10, ZHE, anchor='lm')
    txt(d, 572, 148, '榛 3', 9, FADE, anchor='lm')
    txt(d, 572, 176, '另二戶各一字', 9, FADE, anchor='lm')
    txt(d, 572, 208, '全韻僅五戶', 10, INK, anchor='lm')
    txt(d, 572, 234, '字不過三十六', 9, FADE, anchor='lm')
    txt(d, 572, 262, '廣韻中最小的', 9, FADE, anchor='lm')
    txt(d, 572, 284, '平声韵之一', 9, FADE, anchor='lm')
    txt(d, 300, 316, '五個圓，即一韻之全', 10, FADE)
    txt(d, 300, 344, '臻、莘、榛，餘二戶各一形；莘二十字為最大', 12, INK)
    caption(d, 692, 48, '廣韻卷一　臻第十九')
    seal(d, 690, 330)


def sc_wen(d):
    """027 文第二十：九户、一百二十九字，汾三十七为最大。"""
    txt(d, 300, 26, '廣韻卷一　文第二十　欣同用　九戶　一百二十九字', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(16, '文'), (22, '雲'), (10, '煴'), (37, '汾'), (6, '分'),
            (5, '羣'), (12, '薰'), (8, '君'), (13, '芬')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 3, i // 3
        cx, cy = 170 + col * 110, 124 + row * 66
        r = 8 + math.sqrt(c) * 4.4
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if lab in ('文', '汾') else INK, width=1)
        txt(d, cx, cy + 1, lab, 10, ZHE if lab in ('文', '汾') else INK)
    txt(d, 572, 110, '汾 37、雲 22', 11, ZHE, anchor='lm')
    txt(d, 572, 138, '文 16、芬 13', 9, FADE, anchor='lm')
    txt(d, 572, 164, '薰 12、煴 10', 9, FADE, anchor='lm')
    txt(d, 572, 196, '全為合口三等', 9, INK, anchor='lm')
    txt(d, 572, 224, '文戶切語', 9, FADE, anchor='lm')
    txt(d, 572, 246, '「無分切十六」', 9, FADE, anchor='lm')
    txt(d, 300, 326, '文、雲、煴、汾、分、羣、薰、君、芬', 9, FADE)
    txt(d, 300, 354, '九戶百二十九字；汾三十七為最大，全韻合口三等', 11, INK)
    caption(d, 692, 48, '廣韻卷一　文第二十')
    seal(d, 690, 330)


def sc_xin(d):
    """028 欣第二十一：六户。"""
    txt(d, 300, 26, '廣韻卷一　欣第二十一　文同用　一韻六小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(1, '欣'), (4, '殷'), (8, '勤'), (4, '斤'), (12, '䖐'), (16, '垠')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 3, i // 3
        cx, cy = 160 + col * 118, 148 + row * 92
        r = 8 + math.sqrt(c) * 6.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('欣', '垠') else FADE, width=1)
        txt(d, cx, cy, lab, 10, ZHE)
    txt(d, 572, 118, '垠 16、䖐 12', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '勤 8、殷 4、斤 4', 9, FADE, anchor='lm')
    txt(d, 572, 174, '欣戶一字起韻', 9, FADE, anchor='lm')
    txt(d, 572, 206, '開口三等', 10, INK, anchor='lm')
    txt(d, 572, 234, '字多斤、力、', 9, FADE, anchor='lm')
    txt(d, 572, 256, '言之名', 9, FADE, anchor='lm')
    txt(d, 300, 326, '欣、殷、勤、斤、䖐、垠，六戶即一韻之全', 9, FADE)
    txt(d, 300, 354, '六戶；垠十六為最大，欣戶僅一字', 11, INK)
    caption(d, 692, 48, '廣韻卷一　欣第二十一')
    seal(d, 690, 330)


def sc_yuan(d):
    """029 元第二十二：十三户，烦三十八为最大。"""
    txt(d, 300, 26, '廣韻卷一　元第二十二　魂痕同用　一韻十三小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(22, '元'), (38, '煩'), (10, '飜'), (19, '暄'), (18, '鴛'), (16, '袁'),
            (5, '言'), (6, '軒'), (12, ''), (2, ''), (2, ''), (6, '蕃'), (2, '')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 148 + col * 96, 118 + row * 54
        r = 3 + math.sqrt(c) * 3.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('元', '煩') else FADE, width=1)
        if lab:
            txt(d, cx, cy, lab, 9, ZHE, True)
    txt(d, 572, 110, '煩 38、元 22', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '暄 19、鴛 18、袁 16', 9, FADE, anchor='lm')
    txt(d, 572, 162, '飜 10、軒 6、蕃 6', 9, FADE, anchor='lm')
    txt(d, 572, 192, '合口三等', 9, INK, anchor='lm')
    txt(d, 572, 220, '字多火、鳥、', 9, FADE, anchor='lm')
    txt(d, 572, 242, '言、衣之屬', 9, FADE, anchor='lm')
    txt(d, 300, 326, '元、袁、煩、飜、暄、鴛、言、攑、軒、蔫、蕃、樠', 9, FADE)
    txt(d, 300, 354, '十三戶；煩三十八獨盛，元戶二十餘字', 11, INK)
    caption(d, 692, 48, '廣韻卷一　元第二十二')
    seal(d, 690, 330)


def sc_hun(d):
    """030 魂第二十三：可核十九户，屯二十二、昆二十为大。"""
    txt(d, 300, 26, '廣韻卷一　魂第二十三　痕同用　可核十九小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(22, '魂'), (20, '昆'), (13, '昷'), (13, '門'), (6, '孫'), (5, '尊'),
            (3, '存'), (7, '敦'), (7, '暾'), (22, '屯'), (1, '村'), (2, '㑮'),
            (4, '盆'), (4, '奔'), (3, '論'), (7, '坤'), (6, '昏'), (3, '濆'), (1, '黁')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 132 + col * 72, 108 + row * 42
        r = 3 + math.sqrt(c) * 2.7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('魂', '昆', '屯') else FADE, width=1)
        if lab and i in (0, 1, 9):
            txt(d, cx, cy, lab, 9, ZHE, True)
    txt(d, 572, 110, '屯 22、昆 20', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '昷 13、門 13', 9, FADE, anchor='lm')
    txt(d, 572, 162, '敦 7、暾 7、坤 7', 9, FADE, anchor='lm')
    txt(d, 572, 188, '孫 6、昏 6、尊 5', 9, FADE, anchor='lm')
    txt(d, 572, 218, '合口一等', 9, INK, anchor='lm')
    txt(d, 572, 244, '字多天地、人倫、', 8, FADE, anchor='lm')
    txt(d, 572, 266, '器用之名', 8, FADE, anchor='lm')
    txt(d, 300, 326, '魂、昆、昷、門、孫、尊、存、敦、暾、屯、村、㑮、盆、奔、論、坤、昏、濆、黁', 8, FADE)
    txt(d, 300, 354, '可核十九戶；屯二十二、昆二十並盛', 11, INK)
    caption(d, 692, 48, '廣韻卷一　魂第二十三')
    seal(d, 690, 330)


def sc_hen(d):
    """031 痕第二十四：五户，全书最小韵。"""
    txt(d, 300, 26, '廣韻卷一　痕第二十四　魂同用　一韻五小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(2, '痕'), (4, '根'), (3, '恩'), (1, '吞'), (3, '垠')]
    for i, (c, lab) in enumerate(data):
        cx, cy = 160 + i * 66, 172
        r = 8 + math.sqrt(c) * 7.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK, width=1)
        txt(d, cx, cy, lab, 11, ZHE)
    txt(d, 572, 120, '根 4、恩 3、垠 3', 10, ZHE, anchor='lm')
    txt(d, 572, 148, '痕 2、吞 1', 9, FADE, anchor='lm')
    txt(d, 572, 176, '全韻僅五戶', 10, INK, anchor='lm')
    txt(d, 572, 202, '字不滿二十', 9, FADE, anchor='lm')
    txt(d, 572, 230, '與魂同用', 9, FADE, anchor='lm')
    txt(d, 572, 258, '附於魂而後足', 9, FADE, anchor='lm')
    txt(d, 300, 316, '五個圓，即一韻之全', 10, FADE)
    txt(d, 300, 344, '痕、根、恩、吞、垠；痕戶二字，根四為最大', 12, INK)
    caption(d, 692, 48, '廣韻卷一　痕第二十四')
    seal(d, 690, 330)


def sc_han(d):
    """032 寒第二十五：十二户，干十六、坛十五为大。"""
    txt(d, 300, 26, '廣韻卷一　寒第二十五　桓同用　一韻十四小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(3, '寒'), (6, '單'), (5, '安'), (3, '難'), (3, '餐'), (10, '灘'),
            (15, '壇'), (7, '殘'), (16, '干'), (12, '蘭'), (7, '看'), (2, '頇')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 148 + col * 96, 120 + row * 58
        r = 4 + math.sqrt(c) * 3.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('干', '壇') else FADE, width=1)
        if lab:
            txt(d, cx, cy, lab, 9, ZHE, True)
    txt(d, 572, 110, '干 16、壇 15', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '蘭 12、灘 10', 9, FADE, anchor='lm')
    txt(d, 572, 162, '殘 7、看 7、單 6', 9, FADE, anchor='lm')
    txt(d, 572, 192, '開口一等', 9, INK, anchor='lm')
    txt(d, 572, 220, '字多水、土、草、', 9, FADE, anchor='lm')
    txt(d, 572, 242, '視聽之屬', 9, FADE, anchor='lm')
    txt(d, 300, 326, '寒、單、安、難、餐、灘、壇、殘、干、蘭、看、頇', 9, FADE)
    txt(d, 300, 354, '十二戶；干十六最大，寒戶僅三字', 11, INK)
    caption(d, 692, 48, '廣韻卷一　寒第二十五')
    seal(d, 690, 330)


def sc_huan(d):
    """033 桓第二十六：十五户，瞒二十四、槃二十二为大。"""
    txt(d, 300, 26, '廣韻卷一　桓第二十六　寒同用　一韻十五小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(3, '桓'), (14, '鸞'), (13, '歡'), (22, '槃'), (24, '瞞'), (6, '潘'),
            (9, '欑'), (10, '岏'), (11, '端'), (6, '剜'), (6, '湍'), (5, '酸'),
            (12, '團'), (10, '官'), (2, '寬')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 132 + col * 72, 112 + row * 44
        r = 3 + math.sqrt(c) * 2.7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('瞞', '槃') else FADE, width=1)
        if lab:
            txt(d, cx, cy, lab, 9, ZHE, True)
    txt(d, 572, 110, '瞞 24、槃 22', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '鸞 14、歡 13、團 12', 9, FADE, anchor='lm')
    txt(d, 572, 162, '端 11、岏 10、官 10', 9, FADE, anchor='lm')
    txt(d, 572, 192, '合口一等', 9, INK, anchor='lm')
    txt(d, 572, 220, '字多器、水、官、', 9, FADE, anchor='lm')
    txt(d, 572, 242, '樂之屬', 9, FADE, anchor='lm')
    txt(d, 300, 326, '桓、鸞、歡、槃、瞞、潘、欑、岏、端、剜、湍、酸、團、官、寬', 9, FADE)
    txt(d, 300, 354, '十五戶；瞞二十四、槃二十二並盛，桓戶僅三字', 11, INK)
    caption(d, 692, 48, '廣韻卷一　桓第二十六')
    seal(d, 690, 330)


def sc_shan27(d):
    """034 删第二十七：十一户，班十三为最大。"""
    txt(d, 300, 26, '廣韻卷一　刪第二十七　山同用　一韻十一小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(2, '刪'), (6, '關'), (5, '彎'), (3, '還'), (13, '班'), (7, '蠻'),
            (2, '顔'), (4, '姦'), (3, '攀'), (1, '奻'), (1, '豻')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 148 + col * 96, 122 + row * 60
        r = 5 + math.sqrt(c) * 4.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab == '班' else FADE, width=1)
        if lab:
            txt(d, cx, cy, lab, 9, ZHE, True)
    txt(d, 572, 112, '班 13、蠻 7', 10, ZHE, anchor='lm')
    txt(d, 572, 138, '關 6、彎 5', 9, FADE, anchor='lm')
    txt(d, 572, 164, '姦 4、還 3、攀 3', 9, FADE, anchor='lm')
    txt(d, 572, 194, '二等開口為主', 9, INK, anchor='lm')
    txt(d, 572, 222, '合口（關、彎、還）', 9, FADE, anchor='lm')
    txt(d, 572, 244, '僅數戶', 9, FADE, anchor='lm')
    txt(d, 300, 326, '刪、關、彎、還、班、蠻、顔、姦、攀、奻、豻', 9, FADE)
    txt(d, 300, 354, '十一戶；班十三為最大，刪戶僅二字', 11, INK)
    caption(d, 692, 48, '廣韻卷一　刪第二十七')
    seal(d, 690, 330)


def sc_shan28(d):
    """035 山第二十八：七户。"""
    txt(d, 300, 26, '廣韻卷一　山第二十八　刪同用　一韻七小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(2, '山'), (3, '鰥'), (4, '閒'), (9, '閑'), (8, '慳'), (2, '虥'), (1, '')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 148 + col * 96, 128 + row * 76
        r = 7 + math.sqrt(c) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('山', '閑') else FADE, width=1)
        if lab:
            txt(d, cx, cy, lab, 10, ZHE)
    txt(d, 572, 120, '閑 9、慳 8', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '閒 4、鰥 3', 9, FADE, anchor='lm')
    txt(d, 572, 172, '山 2、虥 2', 9, FADE, anchor='lm')
    txt(d, 572, 202, '七戶即一韻之全', 9, INK, anchor='lm')
    txt(d, 572, 228, '開口二等', 9, FADE, anchor='lm')
    txt(d, 300, 326, '山、鰥、閒、閑、慳、虥，餘一戶一字', 9, FADE)
    txt(d, 300, 354, '七戶；閑九為最大，山戶僅二字', 11, INK)
    caption(d, 692, 48, '廣韻卷一　山第二十八')
    seal(d, 690, 330)


def sc_xian2(d):
    """036 先第一（下平）：二十二户，颠十五为最大。"""
    txt(d, 300, 26, '廣韻卷二　先第一（下平）　仙同用　一韻二十二小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '先'), (6, '前'), (9, '千'), (3, '箋'), (4, '天'), (5, '堅'), (6, '賢'),
            (5, '煙'), (3, '蓮'), (6, '田'), (3, '秊'), (15, '顛'), (4, '牽'), (2, '姸'),
            (7, '眠'), (2, '蹁'), (3, '淵'), (3, '涓'), (2, '鋗'), (8, '邊'), (6, '玄'), (1, '')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 132 + col * 72, 108 + row * 44
        r = 3 + math.sqrt(c) * 2.7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('顛', '先') else FADE, width=1)
        if lab and i in (0, 11, 4):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '顛 15、千 9', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '邊 8、眠 7', 9, FADE, anchor='lm')
    txt(d, 572, 162, '前 6、賢 6、田 6、玄 6', 9, FADE, anchor='lm')
    txt(d, 572, 192, '開口四等為主', 9, INK, anchor='lm')
    txt(d, 572, 220, '合口（淵、涓、玄）', 9, FADE, anchor='lm')
    txt(d, 572, 242, '附之', 9, FADE, anchor='lm')
    txt(d, 300, 326, '先、前、千、箋、天、堅、賢、煙、蓮、田、秊、顛、牽、眠、淵、邊、玄', 8, FADE)
    txt(d, 300, 354, '二十二戶；顛十五為最大，先戶僅四字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　先第一')
    seal(d, 690, 330)


def sc_xian1(d):
    """037 仙第二（下平）：四十九户巨阵，緜十七为最大。"""
    txt(d, 300, 26, '廣韻卷二　仙第二（下平）　先同用　一韻四十九小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    big = {0: 12, 1: 2, 2: 8, 3: 4, 4: 9, 13: 3, 18: 17, 19: 7, 20: 9, 22: 9, 23: 6, 24: 3}
    labs = {0: '仙', 18: '緜', 4: '然'}
    for i in range(49):
        col, row = i % 7, i // 7
        cx, cy = 122 + col * 52, 102 + row * 26
        c = big.get(i, 2)
        r = 2.5 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '緜 17', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '仙 12、然 9、宣 9', 9, FADE, anchor='lm')
    txt(d, 572, 160, '翾 9、遷 8、全 7', 9, FADE, anchor='lm')
    txt(d, 572, 186, '瑌 6、煎 4', 9, FADE, anchor='lm')
    txt(d, 572, 216, '四十九戶', 9, INK, anchor='lm')
    txt(d, 572, 242, '平聲第一巨韻', 9, ZHE, anchor='lm')
    txt(d, 572, 268, '三等為主', 9, FADE, anchor='lm')
    txt(d, 300, 322, '仙、錢、遷、煎、然、延、甄、連、篇、便、緜、全、宣、翾、瑌、穿、沿 ……', 8, FADE)
    txt(d, 300, 352, '四十九戶；緜十七為最大，一韻幾占一頁', 11, INK)
    caption(d, 692, 48, '廣韻卷二　仙第二')
    seal(d, 690, 330)


def sc_xiao3(d):
    """038 蕭第三（下平）：八户，堯・鄡各五。"""
    txt(d, 300, 26, '廣韻卷二　蕭第三（下平）　宵同用　一韻八小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(1, '蕭'), (2, '貂'), (2, '迢'), (2, '驍'), (3, '聊'), (5, '堯'), (2, '膮'), (1, '幺'), (5, '鄡')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 158 + col * 96, 140 + row * 106
        r = 30 + c * 12
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('堯', '鄡') else FADE, width=1)
        txt(d, cx, cy, lab, 11, ZHE)
    txt(d, 572, 120, '堯 5、鄡 5', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '聊 3', 9, FADE, anchor='lm')
    txt(d, 572, 172, '餘戶皆二字', 9, FADE, anchor='lm')
    txt(d, 572, 202, '八戶，收字極少', 9, INK, anchor='lm')
    txt(d, 572, 228, '四等韻', 9, FADE, anchor='lm')
    txt(d, 300, 326, '蕭（蘇彫切）、貂、迢、驍、聊、堯、膮、幺、鄡', 9, FADE)
    txt(d, 300, 354, '八戶；堯、鄡各五字並列為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷二　蕭第三')
    seal(d, 690, 330)


def sc_xiao4(d):
    """039 宵第四（下平）：二十八户，焦十七最大。"""
    txt(d, 300, 26, '廣韻卷二　宵第四（下平）　蕭同用　一韻二十八小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(1, '宵'), (6, '超'), (2, '朝'), (5, '嚻'), (15, '樵'), (9, '驕'), (17, '焦'),
            (4, '饒'), (2, '燒'), (3, '遙'), (2, '韶'), (3, '昭'), (2, '飊'), (7, '鑣'),
            (3, '瓢'), (5, '蜱'), (2, '苗'), (2, '要'), (2, '鴞'), (2, '喬'), (7, '鍫'),
            (3, '妖'), (2, '蹻'), (2, '怊'), (1, ''), (1, ''), (1, ''), (1, '')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 128 + col * 62, 106 + row * 40
        r = 3 + math.sqrt(c) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('焦', '樵', '宵') else FADE, width=1)
        if lab and i in (0, 4, 6):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '焦 17、樵 15', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '驕 9、鑣 7、鍫 7', 9, FADE, anchor='lm')
    txt(d, 572, 162, '超 6、嚻 5、蜱 5', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十八戶', 9, INK, anchor='lm')
    txt(d, 572, 216, '三等', 9, FADE, anchor='lm')
    txt(d, 300, 326, '宵、超、朝、嚻、樵、驕、焦、饒、燒、遙、韶、昭、鑣、瓢、蜱、苗、要、喬、鍫、妖', 8, FADE)
    txt(d, 300, 352, '二十八戶；焦十七為最大，宵戶僅一字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　宵第四')
    seal(d, 690, 330)


def sc_yao5(d):
    """040 肴第五（下平）：十八户，梢・虓各十六十七。"""
    txt(d, 300, 26, '廣韻卷二　肴第五（下平）　獨用　一韻十八小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(1, '肴'), (3, '交'), (3, '巢'), (2, '鐃'), (17, '梢'), (2, '茅'), (16, '虓'),
            (2, '包'), (2, '胞'), (11, '敲'), (2, '聱'), (5, '齖'), (2, '嘲'), (2, '䜈'),
            (3, '庖'), (2, '䫜'), (2, '䫸'), (1, '')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 92, 112 + row * 54
        r = 4 + math.sqrt(c) * 3.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('梢', '虓', '肴') else FADE, width=1)
        if lab and i in (0, 4, 6):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '梢 17、虓 16', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '敲 11、齖 5', 9, FADE, anchor='lm')
    txt(d, 572, 162, '肴 1、交 3、巢 3', 9, FADE, anchor='lm')
    txt(d, 572, 190, '十八戶，獨用', 9, INK, anchor='lm')
    txt(d, 572, 216, '二等', 9, FADE, anchor='lm')
    txt(d, 300, 326, '肴、交、巢、鐃、梢、茅、虓、包、胞、敲、聱、齖、嘲、庖 ……', 8, FADE)
    txt(d, 300, 352, '十八戶；梢十七、虓十六並盛，肴戶僅一字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　肴第五')
    seal(d, 690, 330)


def sc_hao6(d):
    """041 豪第六（下平）：十八户，豪十三。"""
    txt(d, 300, 26, '廣韻卷二　豪第六（下平）　獨用　一韻十八小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(13, '豪'), (4, '髙'), (3, '勞'), (3, '蒿'), (10, '毛'), (4, '饕'), (3, '刀'),
            (10, '騷'), (3, '袍'), (2, '桃'), (3, '陶'), (3, '糟'), (3, '敖'), (4, '曹'),
            (3, '襖'), (8, '猱'), (2, '尻'), (3, '操')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 92, 112 + row * 54
        r = 4 + math.sqrt(c) * 3.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('豪', '毛', '騷') else FADE, width=1)
        if lab and i in (0, 4, 7):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '豪 13', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '毛 10、騷 10', 9, FADE, anchor='lm')
    txt(d, 572, 162, '猱 8', 9, FADE, anchor='lm')
    txt(d, 572, 188, '十八戶，獨用', 9, INK, anchor='lm')
    txt(d, 572, 214, '一等', 9, FADE, anchor='lm')
    txt(d, 300, 326, '豪、髙、勞、蒿、毛、饕、刀、騷、袍、桃、陶、糟、敖、曹、猱、尻、操', 8, FADE)
    txt(d, 300, 352, '十八戶；豪十三為最大，毛、騷各十', 11, INK)
    caption(d, 692, 48, '廣韻卷二　豪第六')
    seal(d, 690, 330)


def sc_ge7(d):
    """042 歌第七（下平）：十一户，歌・莪・羅并盛。"""
    txt(d, 300, 26, '廣韻卷二　歌第七（下平）　戈同用　一韻十一小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(11, '歌'), (2, '蹉'), (3, '多'), (2, '娑'), (2, '駝'), (2, '醝'),
            (13, '莪'), (2, '佗'), (10, '羅'), (9, '那'), (3, '何')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 94, 126 + row * 68
        r = 8 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('歌', '莪', '羅') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 118, '莪 13、歌 11', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '羅 10、那 9', 9, FADE, anchor='lm')
    txt(d, 572, 170, '多 3、何 3', 9, FADE, anchor='lm')
    txt(d, 572, 200, '十一戶，多為大戶', 9, INK, anchor='lm')
    txt(d, 572, 226, '一等，開合兼具', 9, FADE, anchor='lm')
    txt(d, 300, 326, '歌、蹉、多、娑、駝、醝、莪、佗、羅、那、何', 9, FADE)
    txt(d, 300, 354, '十一戶；戶數少而戶字多，與蕭韻恰反', 11, INK)
    caption(d, 692, 48, '廣韻卷二　歌第七')
    seal(d, 690, 330)


def sc_ge8(d):
    """043 戈第八（下平）：二十六户，戈十五・莎十二。"""
    txt(d, 300, 26, '廣韻卷二　戈第八（下平）　歌同用　一韻二十六小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(15, '戈'), (1, '遳'), (2, '莎'), (12, '莎'), (9, '婆'), (3, '㸰'), (1, '摩'),
            (5, '矬'), (5, '訛'), (5, '詑'), (16, '過'), (2, '捼'), (6, '波'), (4, '頗'),
            (9, '和'), (1, '科'), (7, '倭'), (4, '鞾'), (2, '茄'), (2, '瘸'), (3, '伽'),
            (4, '佉'), (1, '迦'), (2, '脞'), (2, '侳'), (1, '')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 128 + col * 74, 106 + row * 42
        r = 3 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('戈', '過') else FADE, width=1)
        if lab and i in (0, 3, 10):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '過 16、戈 15', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '莎 12、婆 9、和 9', 9, FADE, anchor='lm')
    txt(d, 572, 162, '倭 7、波 6', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十六戶', 9, INK, anchor='lm')
    txt(d, 572, 216, '合口為主', 9, FADE, anchor='lm')
    txt(d, 300, 326, '戈、過、莎、婆、矬、訛、詑、波、頗、和、科、倭、鞾、伽、佉、迦 ……', 8, FADE)
    txt(d, 300, 352, '二十六戶；過十六、戈十五，二大戶並立', 11, INK)
    caption(d, 692, 48, '廣韻卷二　戈第八')
    seal(d, 690, 330)


def sc_ma9(d):
    """044 麻第九（下平）：三十六户，遐十四・鯊十一。"""
    txt(d, 300, 26, '廣韻卷二　麻第九（下平）　獨用　一韻三十六小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    big = {0: 8, 2: 3, 12: 14, 13: 7, 15: 3, 16: 9, 17: 11, 18: 7, 20: 15, 21: 4, 22: 5,
           24: 1, 25: 4, 27: 6, 28: 4, 29: 8, 30: 6}
    labs = {0: '麻', 12: '遐', 17: '鯊'}
    for i in range(36):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 110 + row * 44
        r = 3 + math.sqrt(big.get(i, 2)) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy, labs[i], 7, ZHE, True)
    txt(d, 572, 110, '遐 14、鯊 11', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '叉 9、華 8、奓 8', 9, FADE, anchor='lm')
    txt(d, 572, 162, '葩 7、牙 7', 9, FADE, anchor='lm')
    txt(d, 572, 188, '三十六戶，獨用', 9, INK, anchor='lm')
    txt(d, 572, 214, '二等，開合兼具', 9, FADE, anchor='lm')
    txt(d, 300, 326, '麻、車、奢、邪、遮、嗟、蛇、華、瓜、拏、嘉、遐、葩、鴉、巴、叉、鯊、牙、樝、闍、窊', 7, FADE)
    txt(d, 300, 352, '三十六戶；遐十四為最大，麻戶僅八字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　麻第九')
    seal(d, 690, 330)


def sc_yang10(d):
    """045 陽第十（下平）：三十户，薑十五・匡十三。"""
    txt(d, 300, 26, '廣韻卷二　陽第十（下平）　唐同用　一韻三十小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(8, '陽'), (8, '詳'), (3, '良'), (5, '香'), (3, '商'), (3, '房'), (4, '章'), (8, '昌'),
            (4, '羌'), (15, '薑'), (3, '長'), (4, '張'), (3, '穰'), (3, '方'), (3, '將'), (3, '創'),
            (3, '亡'), (4, '孃'), (3, '牀'), (3, '荘'), (4, '常'), (7, '霜'), (3, '牆'), (3, '鏘'),
            (13, '匡'), (4, '王'), (3, '央'), (3, '強'), (2, '芳'), (2, '狂')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 128 + col * 62, 108 + row * 52
        r = 3.5 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('薑', '匡', '陽') else FADE, width=1)
        if lab and i in (0, 9, 24):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '薑 15、匡 13', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '陽 8、詳 8、昌 8', 9, FADE, anchor='lm')
    txt(d, 572, 162, '霜 7、香 5', 9, FADE, anchor='lm')
    txt(d, 572, 190, '三十戶', 9, INK, anchor='lm')
    txt(d, 572, 216, '三等，開合兼具', 9, FADE, anchor='lm')
    txt(d, 300, 326, '陽、詳、良、香、商、房、章、昌、羌、薑、長、張、方、將、亡、牀、常、霜、匡、王、央、強、狂', 8, FADE)
    txt(d, 300, 352, '三十戶；薑十五、匡十三並盛，陽戶僅八字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　陽第十')
    seal(d, 690, 330)


def sc_tang11(d):
    """046 唐第十一（下平）：二十二户，黄三十二为全书平声最大户之一。"""
    txt(d, 300, 26, '廣韻卷二　唐第十一（下平）　陽同用　一韻二十二小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '唐'), (3, '郎'), (3, '當'), (7, '倉'), (16, '岡'), (3, '桑'), (14, '康'),
            (14, '荒'), (32, '黄'), (3, '光'), (3, '湯'), (7, '滂'), (5, '汪'), (3, '鴦'),
            (3, '炕'), (3, '茫'), (6, '臧'), (2, '囊'), (3, '傍'), (2, '卬'), (1, '蔵'), (5, '幫')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 76, 112 + row * 52
        r = 4 + math.sqrt(c) * 3.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('黄', '岡') else FADE, width=1)
        if lab and i in (0, 8, 4):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '黄 32', 11, ZHE, anchor='lm')
    txt(d, 572, 136, '岡 16、康 14、荒 14', 9, FADE, anchor='lm')
    txt(d, 572, 162, '倉 7、滂 7、臧 6', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十二戶，一等', 9, INK, anchor='lm')
    txt(d, 572, 216, '黃戶三十二字', 9, ZHE, anchor='lm')
    txt(d, 572, 242, '平聲少見之巨戶', 9, FADE, anchor='lm')
    txt(d, 300, 326, '唐、郎、當、倉、岡、桑、康、荒、黄、光、湯、滂、汪、鴦、茫、臧、囊、傍、幫', 8, FADE)
    txt(d, 300, 352, '二十二戶；黄三十二字為最大，唐戶僅四字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　唐第十一')
    seal(d, 690, 330)


def sc_geng12(d):
    """047 庚第十二（下平）：四十三户，鏗十五・横十六。"""
    txt(d, 300, 26, '廣韻卷二　庚第十二（下平）　耕同用　一韻四十三小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    big = {0: 8, 1: 2, 2: 16, 3: 6, 4: 5, 5: 6, 6: 3, 7: 3, 8: 5, 9: 4, 10: 5, 11: 10,
           12: 3, 13: 8, 14: 7, 15: 5, 16: 7, 17: 2, 18: 3, 19: 1, 20: 1, 21: 1, 22: 10,
           23: 11, 24: 1, 25: 10, 26: 3, 27: 15, 28: 3, 29: 2}
    labs = {2: '横', 27: '鏗', 0: '庚'}
    for i in range(43):
        col, row = i % 7, i // 7
        cx, cy = 118 + col * 54, 100 + row * 30
        r = 2.5 + math.sqrt(big.get(i, 2)) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 110, '横 16、鏗 15', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '擎 11、生 10、行 10', 9, FADE, anchor='lm')
    txt(d, 572, 162, '霙 10、平 8、阬 8', 9, FADE, anchor='lm')
    txt(d, 572, 188, '四十三戶', 9, INK, anchor='lm')
    txt(d, 572, 214, '二等，開合兼具', 9, FADE, anchor='lm')
    txt(d, 572, 240, '戶數多而戶字少', 9, ZHE, anchor='lm')
    txt(d, 300, 326, '庚、阬、横、閍、觵、彭、瞠、鎗、傖、霙、平、驚、明、棖、榮、兵、兄、卿、生、擎、迎、行、鏗、甍 ……', 7, FADE)
    txt(d, 300, 352, '四十三戶；横十六、鏗十五為大，戶字多不過三數', 11, INK)
    caption(d, 692, 48, '廣韻卷二　庚第十二')
    seal(d, 690, 330)


def sc_qing13(d):
    """048 清第十三（下平）：二十二户，瓊十七・盈十二。"""
    txt(d, 300, 26, '廣韻卷二　清第十三（下平）　青同用　一韻二十二小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(7, '清'), (3, '情'), (3, '精'), (12, '盈'), (4, '營'), (3, '嬰'), (3, '貞'),
            (3, '檉'), (3, '成'), (3, '呈'), (3, '聲'), (3, '征'), (3, '輕'), (2, '名'),
            (3, '跉'), (4, '幷'), (3, '傾'), (1, '餳'), (3, '縈'), (17, '瓊'), (4, '騂'), (4, '頸')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 92, 112 + row * 50
        r = 6 + math.sqrt(c) * 4.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('瓊', '盈', '清') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 110, '瓊 17、盈 12', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '清 7、營 4、幷 4', 9, FADE, anchor='lm')
    txt(d, 572, 162, '餘戶多三字', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十二戶', 9, INK, anchor='lm')
    txt(d, 572, 216, '三等，開合兼具', 9, FADE, anchor='lm')
    txt(d, 300, 326, '清、情、精、盈、營、嬰、貞、檉、成、呈、聲、征、輕、名、幷、傾、縈、瓊、騂、頸', 8, FADE)
    txt(d, 300, 352, '二十二戶；瓊十七為最大，清戶僅七字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　清第十三')
    seal(d, 690, 330)


def sc_qing15(d):
    """049 青第十五（下平）：十一户，扃八。"""
    txt(d, 300, 26, '廣韻卷二　青第十五（下平）　獨用　一韻十一小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '青'), (3, '經'), (3, '㓝'), (4, '庭'), (3, '丁'), (3, '馨'), (3, '星'),
            (3, '靈'), (3, '㝠'), (2, '瓶'), (2, '熒'), (8, '扃')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 92, 120 + row * 62
        r = 10 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('扃', '青') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 118, '扃 8、青 4、庭 4', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '餘戶皆二至三字', 9, FADE, anchor='lm')
    txt(d, 572, 170, '十一戶，收字極少', 9, INK, anchor='lm')
    txt(d, 572, 196, '四等，合口唯扃・熒', 9, FADE, anchor='lm')
    txt(d, 300, 326, '青、經、㓝、庭、丁、馨、星、靈、㝠、瓶、熒、扃', 9, FADE)
    txt(d, 300, 354, '十一戶；扃八為最大，全韻不足五十字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　青第十五')
    seal(d, 690, 330)


def sc_zheng16(d):
    """050 蒸第十六（下平）：二十二户，繩十二。"""
    txt(d, 300, 26, '廣韻卷二　蒸第十六（下平）　登同用　一韻二十二小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(7, '蒸'), (3, '承'), (3, '陵'), (4, '膺'), (3, '凭'), (3, '冫'), (1, '蠅'),
            (12, '繩'), (3, '升'), (7, '仍'), (3, '兢'), (3, '徴'), (6, '繒'), (1, '凝'),
            (3, '興'), (3, '稱'), (2, '殑'), (1, '㱡'), (1, '硱'), (3, '僜'), (1, '磳'), (1, '砅')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 132 + col * 76, 108 + row * 46
        r = 4 + math.sqrt(c) * 2.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('繩', '蒸') else FADE, width=1)
        if lab and i in (0, 7):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '繩 12、蒸 7、仍 7', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '繒 6、膺 4', 9, FADE, anchor='lm')
    txt(d, 572, 162, '二十二戶，三等', 9, INK, anchor='lm')
    txt(d, 572, 188, '字多絲、草、水', 9, FADE, anchor='lm')
    txt(d, 300, 326, '蒸、承、陵、膺、凭、蠅、繩、升、仍、兢、繒、凝、興、稱、僜 ……', 8, FADE)
    txt(d, 300, 352, '二十二戶；繩十二為最大，蒸戶七字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　蒸第十六')
    seal(d, 690, 330)


def sc_deng17(d):
    """051 登第十七（下平）：十六户，騰十二・登八。"""
    txt(d, 300, 26, '廣韻卷二　登第十七（下平）　蒸同用　一韻十六小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(8, '登'), (6, '楞'), (3, '僧'), (1, '崩'), (3, '増'), (4, '瞢'), (3, '層'),
            (3, '朋'), (3, '弘'), (2, '肱'), (5, '薨'), (1, '能'), (12, '騰'), (3, '恒'),
            (3, '搄'), (4, '鼟')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 94, 116 + row * 62
        r = 5 + math.sqrt(c) * 4.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('騰', '登') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 116, '騰 12、登 8', 10, ZHE, anchor='lm')
    txt(d, 572, 142, '楞 6、薨 5', 9, FADE, anchor='lm')
    txt(d, 572, 168, '瞢 4、鼟 4', 9, FADE, anchor='lm')
    txt(d, 572, 196, '十六戶，一等', 9, INK, anchor='lm')
    txt(d, 572, 222, '開合兼具', 9, FADE, anchor='lm')
    txt(d, 300, 326, '登、楞、僧、崩、増、瞢、層、朋、弘、肱、薨、能、騰、恒、鼟', 9, FADE)
    txt(d, 300, 352, '十六戶；騰十二、登八，二戶為盛', 11, INK)
    caption(d, 692, 48, '廣韻卷二　登第十七')
    seal(d, 690, 330)


def sc_you18(d):
    """052 尤第十八（下平）：三十户，憂十七・秋十七・休十三。"""
    txt(d, 300, 26, '廣韻卷二　尤第十八（下平）　侯幽同用　一韻三十小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(9, '尤'), (17, '憂'), (3, '劉'), (17, '秋'), (3, '猷'), (1, '牛'), (3, '遒'),
            (3, '酋'), (7, '脩'), (8, '抽'), (3, '恘'), (2, '犫'), (10, '周'), (3, '讎'),
            (3, '柔'), (1, '收'), (6, '丘'), (3, '䬌'), (3, '鳩'), (5, '不'), (4, '休'),
            (7, '搊'), (3, '鄒'), (2, '愁'), (13, '休'), (3, '囚'), (3, '儔'), (3, '輈'), (2, '浮'), (3, '謀')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 128 + col * 62, 108 + row * 52
        r = 3.5 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('憂', '秋', '休') else FADE, width=1)
        if lab and i in (0, 1, 3):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '憂 17、秋 17', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '休 13、周 10', 9, FADE, anchor='lm')
    txt(d, 572, 162, '抽 8、脩 7、搊 7', 9, FADE, anchor='lm')
    txt(d, 572, 190, '三十戶', 9, INK, anchor='lm')
    txt(d, 572, 216, '三等，開合兼具', 9, FADE, anchor='lm')
    txt(d, 300, 326, '尤、憂、劉、秋、猷、牛、遒、酋、脩、抽、周、讎、柔、丘、鳩、休、愁、囚、浮、謀', 8, FADE)
    txt(d, 300, 352, '三十戶；憂、秋各十七並盛，尤戶九字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　尤第十八')
    seal(d, 690, 330)


def sc_hou19(d):
    """053 侯第十九（下平）：十五户，裒九・侯七。"""
    txt(d, 300, 26, '廣韻卷二　侯第十九（下平）　尤同用　一韻十五小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(7, '侯'), (3, '謳'), (4, '羺'), (4, '樓'), (3, '涑'), (2, '齁'), (5, '婁'),
            (4, '偷'), (3, '頭'), (1, '齵'), (2, '鉤'), (3, '兜'), (3, '㔌'), (9, '裒'), (1, '呣')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 94, 116 + row * 62
        r = 6 + math.sqrt(c) * 4.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('侯', '裒') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 116, '裒 9、侯 7', 10, ZHE, anchor='lm')
    txt(d, 572, 142, '婁 5、羺 4、樓 4、偷 4', 9, FADE, anchor='lm')
    txt(d, 572, 168, '餘戶一至三字', 9, FADE, anchor='lm')
    txt(d, 572, 196, '十五戶，一等', 9, INK, anchor='lm')
    txt(d, 572, 222, '開口為主', 9, FADE, anchor='lm')
    txt(d, 300, 326, '侯、謳、羺、樓、涑、齁、婁、偷、頭、鉤、兜、裒', 9, FADE)
    txt(d, 300, 352, '十五戶；裒九、侯七為盛，全韻不足六十字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　侯第十九')
    seal(d, 690, 330)


def sc_you20(d):
    """054 幽第二十（下平）：十二户，虯七・樛五。"""
    txt(d, 300, 26, '廣韻卷二　幽第二十（下平）　尤同用　一韻十四小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(3, '幽'), (7, '虯'), (3, '彪'), (3, '鏐'), (5, '樛'), (3, '淲'),
            (1, '稵'), (1, '犙'), (1, '聱'), (2, '飍'), (2, '繆'), (2, '幼')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 94, 124 + row * 68
        r = 8 + math.sqrt(c) * 4.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('虯', '樛', '幽') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 122, '虯 7、樛 5', 10, ZHE, anchor='lm')
    txt(d, 572, 148, '幽 3、彪 3、鏐 3', 9, FADE, anchor='lm')
    txt(d, 572, 174, '淲 3', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十二戶，四等', 9, INK, anchor='lm')
    txt(d, 572, 228, '全韻不足五十字', 9, ZHE, anchor='lm')
    txt(d, 300, 326, '幽、虯、彪、鏐、樛、淲、飍、繆、幼', 9, FADE)
    txt(d, 300, 352, '十二戶；虯七為最大，幽戶僅三字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　幽第二十')
    seal(d, 690, 330)


def sc_qin21(d):
    """055 侵第二十一（下平）：二十六户，斟九・林八。"""
    txt(d, 300, 26, '廣韻卷二　侵第二十一（下平）　獨用　一韻二十六小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(6, '侵'), (4, '尋'), (8, '林'), (3, '琛'), (9, '斟'), (3, '沈'), (5, '碪'), (3, '諶'),
            (4, '任'), (2, '深'), (3, '滛'), (4, '心'), (1, '愔'), (3, '祲'), (2, '䛘'), (3, '琴'),
            (3, '欽'), (3, '吟'), (3, '歆'), (4, '金'), (3, '音'), (3, '森'), (3, '岑'), (4, '兂'),
            (6, '嵾'), (3, '南')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 132 + col * 74, 104 + row * 42
        r = 3.5 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('斟', '林', '侵') else FADE, width=1)
        if lab and i in (2, 4, 0):
            txt(d, cx, cy, lab, 8, ZHE, True)
    txt(d, 572, 110, '斟 9、林 8', 10, ZHE, anchor='lm')
    txt(d, 572, 136, '侵 6、嵾 6', 9, FADE, anchor='lm')
    txt(d, 572, 162, '碪 5', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十六戶', 9, INK, anchor='lm')
    txt(d, 572, 216, '三等，閉口 -m', 9, ZHE, anchor='lm')
    txt(d, 300, 326, '侵、尋、林、琛、斟、沈、碪、諶、任、深、心、愔、祲、琴、欽、吟、歆、金、音、森、岑、嵾', 8, FADE)
    txt(d, 300, 352, '二十六戶；斟九、林八為盛，侵戶六字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　侵第二十一')
    seal(d, 690, 330)


def sc_tan22(d):
    """056 覃第二十二（下平）：十四户，婪六・參五。"""
    txt(d, 300, 26, '廣韻卷二　覃第二十二（下平）　談同用　一韻十四小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '覃'), (5, '參'), (4, '南'), (3, '諳'), (4, '含'), (6, '婪'), (3, '簮'),
            (3, '探'), (3, '耽'), (3, '龕'), (3, '毿'), (3, '弇'), (2, '䜙'), (3, '潭')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 94, 122 + row * 64
        r = 8 + math.sqrt(c) * 4.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('婪', '參', '覃') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 122, '婪 6、參 5', 10, ZHE, anchor='lm')
    txt(d, 572, 148, '覃 4、南 4、含 4', 9, FADE, anchor='lm')
    txt(d, 572, 174, '餘戶多三字', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十四戶，一等，閉口', 9, INK, anchor='lm')
    txt(d, 300, 326, '覃、參、南、諳、含、婪、簮、探、耽、龕、毿、弇、潭', 9, FADE)
    txt(d, 300, 352, '十四戶；婪六、參五，戶字皆少', 11, INK)
    caption(d, 692, 48, '廣韻卷二　覃第二十二')
    seal(d, 690, 330)


def sc_tan23(d):
    """057 談第二十三（下平）：十一户，藍十一・舑九。"""
    txt(d, 300, 26, '廣韻卷二　談第二十三（下平）　覃同用　一韻十一小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '談'), (7, '甘'), (5, '擔'), (4, '三'), (11, '藍'), (1, '坩'),
            (9, '舑'), (5, '慙'), (1, '酣'), (1, '蚶'), (3, '譫')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 152 + col * 94, 122 + row * 68
        r = 9 + math.sqrt(c) * 5.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('藍', '舑', '談') else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 122, '藍 11、舑 9', 10, ZHE, anchor='lm')
    txt(d, 572, 148, '甘 7、擔 5、慙 5', 9, FADE, anchor='lm')
    txt(d, 572, 174, '談 4、三 4', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十一戶，一等，閉口', 9, INK, anchor='lm')
    txt(d, 300, 326, '談、甘、擔、三、藍、舑、慙、酣、蚶、譫', 9, FADE)
    txt(d, 300, 352, '十一戶；藍十一、舑九為盛，談戶四字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　談第二十三')
    seal(d, 690, 330)


def sc_yan24(d):
    """058 鹽第二十四（下平）：二十三户，廉・鹽・詹・淹等。"""
    txt(d, 300, 26, '廣韻卷二　鹽第二十四（下平）　添同用　一韻二十三小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(6, '鹽'), (3, '廉'), (2, '砭'), (3, '銛'), (3, '籤'), (4, '詹'), (3, '棎'), (3, '苫'),
            (3, '䪜'), (3, '黏'), (3, '炎'), (4, '霑'), (2, '覘'), (3, '淹'), (3, '尖'), (3, '箝'),
            (3, '懕'), (1, '燅'), (1, '㶣'), (3, '鍼'), (3, '襜'), (3, '陝'), (2, '猒')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 132 + col * 74, 106 + row * 46
        r = 4 + math.sqrt(c) * 2.7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('鹽',) else FADE, width=1)
        if lab == '鹽':
            txt(d, cx, cy, lab, 7, ZHE, True)
    txt(d, 572, 110, '鹽 6、詹 4、霑 4', 9, ZHE, anchor='lm')
    txt(d, 572, 136, '餘戶多三字', 9, FADE, anchor='lm')
    txt(d, 572, 164, '二十三戶，三等', 9, INK, anchor='lm')
    txt(d, 572, 190, '閉口 -m，開合兼具', 9, FADE, anchor='lm')
    txt(d, 572, 216, '戶多而字極少', 9, ZHE, anchor='lm')
    txt(d, 300, 326, '鹽、廉、砭、銛、籤、詹、苫、黏、炎、霑、淹、尖、箝、鍼、襜、陝', 8, FADE)
    txt(d, 300, 352, '二十三戶；鹽六字為最大，全韻不足七十字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　鹽第二十四')
    seal(d, 690, 330)


def sc_tian25(d):
    """059 添第二十五（下平）：八户，兼七・鬑六。"""
    txt(d, 300, 26, '廣韻卷二　添第二十五（下平）　鹽同用　一韻八小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '添'), (5, '甜'), (6, '鬑'), (3, '謙'), (7, '兼'), (3, '嫌'), (3, '鮎'), (2, '馦')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 138 + col * 86, 128 + row * 82
        r = 14 + math.sqrt(c) * 6.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('兼', '鬑') else FADE, width=1)
        txt(d, cx, cy, lab, 10, ZHE)
    txt(d, 572, 130, '兼 7、鬑 6', 10, ZHE, anchor='lm')
    txt(d, 572, 156, '甜 5、添 4', 9, FADE, anchor='lm')
    txt(d, 572, 182, '謙 3、嫌 3、鮎 3', 9, FADE, anchor='lm')
    txt(d, 572, 210, '八戶，四等，閉口', 9, INK, anchor='lm')
    txt(d, 300, 326, '添、甜、鬑、謙、兼、嫌、鮎、馦', 9, FADE)
    txt(d, 300, 352, '八戶；兼七、鬑六，全韻不足三十字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　添第二十五')
    seal(d, 690, 330)


def sc_xian26(d):
    """060 咸第二十六（下平）：九户，咸十・緘七。"""
    txt(d, 300, 26, '廣韻卷二　咸第二十六（下平）　銜同用　一韻九小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(10, '咸'), (7, '緘'), (3, '攕'), (3, '嵒'), (2, '㰹'), (3, '詀'), (2, '諵'), (3, '䜛'), (5, '鵮')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 3, i // 3
        cx, cy = 152 + col * 100, 112 + row * 70
        r = 8 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('咸', '緘') else FADE, width=1)
        txt(d, cx, cy, lab, 10, ZHE)
    txt(d, 572, 130, '咸 10、緘 7', 10, ZHE, anchor='lm')
    txt(d, 572, 156, '鵮 5', 9, FADE, anchor='lm')
    txt(d, 572, 182, '餘戶二至三字', 9, FADE, anchor='lm')
    txt(d, 572, 210, '九戶，二等，閉口', 9, INK, anchor='lm')
    txt(d, 300, 326, '咸、緘、攕、嵒、詀、諵、䜛、鵮', 9, FADE)
    txt(d, 300, 352, '九戶；咸十、緘七為盛', 11, INK)
    caption(d, 692, 48, '廣韻卷二　咸第二十六')
    seal(d, 690, 330)


def sc_xian27(d):
    """061 銜第二十七（下平）：七户。"""
    txt(d, 300, 26, '廣韻卷二　銜第二十七（下平）　咸同用　一韻七小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '銜'), (3, '巉'), (3, '巖'), (2, '攙'), (3, '衫'), (3, '監'), (2, '嵌')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 146 + col * 88, 122 + row * 80
        r = 10 + math.sqrt(c) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('銜',) else FADE, width=1)
        txt(d, cx, cy, lab, 10, ZHE)
    txt(d, 572, 132, '銜 4、巉 3、巖 3', 10, ZHE, anchor='lm')
    txt(d, 572, 158, '衫 3、監 3', 9, FADE, anchor='lm')
    txt(d, 572, 184, '攙 2、嵌 2', 9, FADE, anchor='lm')
    txt(d, 572, 212, '七戶，二等，閉口', 9, INK, anchor='lm')
    txt(d, 300, 326, '銜、巉、巖、攙、衫、監、嵌', 9, FADE)
    txt(d, 300, 352, '七戶；全韻不足二十五字，閉口諸韻之最簡', 11, INK)
    caption(d, 692, 48, '廣韻卷二　銜第二十七')
    seal(d, 690, 330)


def sc_yan28(d):
    """062 嚴第二十八（下平）：四户、十二字。"""
    txt(d, 300, 26, '廣韻卷二　嚴第二十八（下平）　凡同用　一韻四小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(3, '嚴'), (5, '杴'), (2, '醃'), (2, '㪁')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 2, i // 2
        cx, cy = 190 + col * 156, 150 + row * 100
        r = 26 + math.sqrt(c) * 6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('嚴',) else FADE, width=1)
        txt(d, cx, cy, lab, 12, ZHE)
    txt(d, 572, 132, '嚴 3、杴 5', 10, ZHE, anchor='lm')
    txt(d, 572, 158, '醃 2、㪁 2', 9, FADE, anchor='lm')
    txt(d, 572, 184, '四戶，十二字', 9, INK, anchor='lm')
    txt(d, 572, 212, '三等，閉口', 9, FADE, anchor='lm')
    txt(d, 300, 326, '嚴、杴、醃、㪁', 9, FADE)
    txt(d, 300, 352, '凡同用；嚴戶只三字，本韻亦不足十五字', 11, INK)
    caption(d, 692, 48, '廣韻卷二　嚴第二十八')
    seal(d, 690, 330)


def sc_fan29(d):
    """063 凡第二十九（下平）：二户、九字。"""
    txt(d, 300, 26, '廣韻卷二　凡第二十九（下平）　獨用　一韻二小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(7, '凡'), (2, '䒦')]
    for i, (c, lab) in enumerate(data):
        cx, cy = 176 + i * 172, 180
        r = 40 + math.sqrt(c) * 7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab == '凡' else FADE, width=1)
        txt(d, cx, cy, lab, 13, ZHE)
    txt(d, 572, 140, '凡 7、䒦 2', 10, ZHE, anchor='lm')
    txt(d, 572, 168, '二戶，九字', 9, INK, anchor='lm')
    txt(d, 572, 196, '下平最末一韻', 9, FADE, anchor='lm')
    txt(d, 300, 326, '凡、帆、颿、汜、柉、䒦', 9, FADE)
    txt(d, 300, 352, '下平二十九韻至此收束；全韻九字，為二百六韻之最小', 11, INK)
    caption(d, 692, 48, '廣韻卷二　凡第二十九')
    seal(d, 690, 330)


def sc_dong1(d):
    """064 董第一（上聲）：十四户。"""
    txt(d, 300, 26, '廣韻卷三　董第一（上聲）　獨用　一韻十四小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(7, '董'), (7, '蠓'), (2, '孔'), (3, '檧'), (4, '侗'), (15, '緫'), (5, '澒'),
            (9, '蓊'), (1, '○'), (4, '琫'), (9, '曨'), (2, '嗊'), (9, '動'), (3, '菶')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 138 + col * 86, 118 + row * 46
        r = 8 + math.sqrt(c) * 4.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('董',) else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 130, '董 7、蠓 7、緫 15', 10, ZHE, anchor='lm')
    txt(d, 572, 156, '澒 5、蓊 9、動 9', 9, FADE, anchor='lm')
    txt(d, 572, 180, '曨 9、琫 4、侗 4', 9, FADE, anchor='lm')
    txt(d, 572, 208, '十四戶，約八十餘字', 9, INK, anchor='lm')
    txt(d, 572, 234, '上聲第一韻', 9, FADE, anchor='lm')
    txt(d, 300, 326, '董、蠓、孔、檧、侗、緫、澒、蓊、琫、曨、嗊、動、菶', 9, FADE)
    txt(d, 300, 352, '十四戶；緫戶十五字為最大，戶多而字疏', 11, INK)
    caption(d, 692, 48, '廣韻卷三　董第一')
    seal(d, 690, 330)


def sc_zhong2(d):
    """065 腫第二（上聲）：二十二户。"""
    txt(d, 300, 26, '廣韻卷三　腫第二（上聲）　獨用　一韻二十二小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(6, '腫'), (3, '寵'), (3, '隴'), (3, '擁'), (12, '宂'), (4, '重'), (2, '冢'),
            (2, '奉'), (1, '捧'), (15, '勇'), (3, '恐'), (3, '尰'), (18, '拱'), (10, '悚'),
            (3, '洶'), (2, '覂'), (1, '湩'), (2, '㲊'), (1, '䅃'), (2, '喠'), (2, '幒'), (1, '䙕')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 70, 112 + row * 38
        r = 6 + math.sqrt(c) * 3.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('腫',) else FADE, width=1)
        txt(d, cx, cy, lab, 8, ZHE)
    txt(d, 572, 130, '拱 18、勇 15、宂 12', 10, ZHE, anchor='lm')
    txt(d, 572, 156, '悚 10、腫 6、重 4', 9, FADE, anchor='lm')
    txt(d, 572, 182, '二十二戶，百餘字', 9, INK, anchor='lm')
    txt(d, 572, 208, '獨用，不與他韻通', 9, FADE, anchor='lm')
    txt(d, 300, 326, '腫、寵、隴、擁、宂、重、冢、奉、捧、勇、恐、尰、拱、悚', 9, FADE)
    txt(d, 300, 352, '二十二戶；拱戶十八字為最大，宂、勇次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　腫第二')
    seal(d, 690, 330)


def sc_jiang3(d):
    """066 講第三（上聲）：七户。"""
    txt(d, 300, 26, '廣韻卷三　講第三（上聲）　獨用　一韻七小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(4, '講'), (8, '㭋'), (1, '慃'), (2, '缺'), (2, '項'), (1, '菶'), (2, '傋')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 146 + col * 88, 150 + row * 100
        r = 12 + math.sqrt(c) * 6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('講',) else FADE, width=1)
        txt(d, cx, cy, lab, 10, ZHE)
    txt(d, 572, 140, '㭋 8、講 4', 10, ZHE, anchor='lm')
    txt(d, 572, 166, '項 2、傋 2', 9, FADE, anchor='lm')
    txt(d, 572, 192, '七戶，二十字', 9, INK, anchor='lm')
    txt(d, 572, 218, '二等，江之上聲', 9, FADE, anchor='lm')
    txt(d, 300, 326, '講、港、傋、耩、㭋、棒、棓、蚌、項、缿', 9, FADE)
    txt(d, 300, 352, '七戶；全韻二十字，與江韻同其窄', 11, INK)
    caption(d, 692, 48, '廣韻卷三　講第三')
    seal(d, 690, 330)


def sc_zhi4(d):
    """067 紙第四（上聲）：五十一户、二百七十五字。"""
    txt(d, 300, 26, '廣韻卷三　紙第四（上聲）　旨止同用　一韻五十一小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    big = {6: 19, 0: 16, 29: 15, 15: 12, 20: 12, 1: 10, 5: 10, 24: 10, 27: 11}
    labs = {0: '紙', 6: '詭', 29: '侈'}
    for i in range(51):
        col, row = i % 7, i // 7
        cx, cy = 122 + col * 52, 100 + row * 25
        c = big.get(i, 3)
        r = 2.5 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '詭 19、紙 16', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '侈 15、螘 12、豸 12', 9, FADE, anchor='lm')
    txt(d, 572, 160, '是 10、毁 10、躧 10', 9, FADE, anchor='lm')
    txt(d, 572, 190, '五十一戶，二百七十五字', 9, INK, anchor='lm')
    txt(d, 572, 220, '上聲最大之韻', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '三等，支之上聲', 9, FADE, anchor='lm')
    txt(d, 300, 322, '紙、是、靡、彼、被、毁、委、詭、髓、技、倚、掎、綺、螘、蒍、觜、此、豸、徙、酏 ……', 8, FADE)
    txt(d, 300, 352, '五十一戶；詭十九為最大，一韻幾占八頁', 11, INK)
    caption(d, 692, 48, '廣韻卷三　紙第四')
    seal(d, 690, 330)

def sc_ji12(d):
    """130 霽第十二（去聲）與祭同用：廿三户、二百五十三字。雨止。"""
    txt(d, 300, 26, '廣韻卷四　霽第十二（去聲）　祭同用　一韻廿三小韻', 13, FADE)
    data = [8,23,10,20,29,8,6,10,12,14,10,17,2,5,13,9,3,7,5,33,1,5,3]
    labs = {0: '霽', 1: '帝', 4: '第', 19: '麗'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 112 + row * 48
        r = 3.2 + math.sqrt(c) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '帝廿三、第廿九、麗三十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿三戶，二百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '雨止也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '濟：渡也、定也、止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '帝：諦也，王天下之號', 9, FADE, anchor='lm')
    txt(d, 572, 234, '麗：美也、著也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '霽、帝、嚌、替、第、砌、細、詣、計、蒵、契、翳、謎、閉、慧、桂、嘒、媲、薜、麗、□、泥、㰥', 6, FADE)
    txt(d, 300, 352, '廿三戶二百五十三字；麗三十三為最大　祭同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　霽第十二')
    seal(d, 690, 330)




def sc_mu11(d):
    """129 暮第十一（去聲）與遇同用：十九户、百五十三字。日晚而冥。"""
    txt(d, 300, 26, '廣韻卷四　暮第十一（去聲）　與遇同用　一韻十九小韻', 13, FADE)
    data = [6,5,13,12,4,15,14,17,15,7,2,6,4,5,5,7,13,2,1]
    labs = {0: '暮', 2: '路', 5: '顧', 7: '護'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 3.2 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '路十三、護十七、顧十五', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '十九戶，百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '日晚也，冥也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '慕：思慕；墓：墳墓', 9, FADE, anchor='lm')
    txt(d, 572, 208, '露者，陰之液也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '顧：迴視也；雇：本音户', 9, FADE, anchor='lm')
    txt(d, 300, 322, '暮、渡、路、妒、菟、顧、誤、護、訴、祚、笯、布、汙、怖、厝、絝、捕、謼、作', 7, FADE)
    txt(d, 300, 352, '十九戶百五十三字；護十七為最大　與遇同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　暮第十一')
    seal(d, 690, 330)




def sc_yu10(d):
    """128 遇第十（去聲）與暮同用：廿六户、百四十九字。不期而会。"""
    txt(d, 300, 26, '廣韻卷四　遇第十（去聲）　暮同用　一韻廿六小韻', 13, FADE)
    data = [7,3,5,3,11,16,10,6,8,7,4,11,14,2,4,5,2,3,6,2,9,2,3,2,2,2]
    labs = {0: '遇', 4: '附', 5: '注', 12: '務'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 104 + row * 37
        r = 3.0 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '注十六、務十四、附十一', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿六戶，百四十九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '不期而會', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '寓：寄也；住：止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '鑄：鎔鑄；霧：地氣發', 9, FADE, anchor='lm')
    txt(d, 572, 234, '付：與也；賦：斂也量也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '遇、嫗、樹、住、附、注、屨、昫、戍、裕、孺、赴、務、緅', 7, FADE)
    txt(d, 300, 332, '懼、芋、埾、捒、付、娶、註、驅、菆、䦌、尠、屢', 7, FADE)
    txt(d, 300, 360, '廿六戶百四十九字；注十六為最大　暮同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　遇第十')
    seal(d, 690, 330)




def sc_yu9(d):
    """127 御第九（去聲）獨用：廿五户、百廿字。近而使之。"""
    txt(d, 300, 26, '廣韻卷四　御第九（去聲）　獨用　一韻廿五小韻', 13, FADE)
    data = [3,9,10,6,9,4,4,2,9,3,10,4,5,1,3,2,2,3,20,1,2,2,2,3,1]
    labs = {0: '御', 2: '據', 11: '箸', 18: '豫'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 68, 106 + row * 43
        r = 3.0 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '御三、據十、豫二十', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿五戶，百廿字', 9, INK, anchor='lm')
    txt(d, 572, 154, '理也、侍也、進也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '馭：使馬也；語：説也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '豫：安也、備先也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '箸：匙箸；除：去也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '御、慮、據、覰、㰦、署、恕、著、䬡、疏、飫、箸、遽', 7, FADE)
    txt(d, 300, 330, '絮、助、怚、詛、洳、豫、噓、女、楚、處、絮、屐', 7, FADE)
    txt(d, 300, 358, '廿五戶百廿字；豫二十為最大　去聲第九韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　御第九')
    seal(d, 690, 330)




def sc_wei8(d):
    """126 未第八（去聲）獨用：十六户、百卅字。辰之未，口之味。"""
    txt(d, 300, 26, '廣韻卷四　未第八（去聲）　獨用　一韻十六小韻', 13, FADE)
    data = [8,3,17,2,11,6,3,12,4,24,7,7,5,18,2,1]
    labs = {0: '未', 2: '胃', 4: '沸', 9: '狒'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 108 + row * 54
        r = 3.2 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '未八、胃十七、狒廿四', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '十六戶，百卅字', 9, INK, anchor='lm')
    txt(d, 572, 154, '辰名，太歲在未', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '味：酸鹹甘苦辛', 9, FADE, anchor='lm')
    txt(d, 572, 208, '五味飬骨筋脈氣肉竅', 9, FADE, anchor='lm')
    txt(d, 572, 234, '尉：持火熨繒，俗作熨', 9, FADE, anchor='lm')
    txt(d, 300, 322, '未、貴、胃、魏、沸、費、□、尉、諱、□、既、毅、氣、欷、䤒、衣', 7, FADE)
    txt(d, 300, 352, '十六戶百卅字；狒廿四為最大　去聲第八韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　未第八')
    seal(d, 690, 330)




def sc_zhi7(d):
    """125 志第七（去聲）與至同用：廿四户、百廿三字。心之所之，亦矢之所之。"""
    txt(d, 300, 26, '廣韻卷四　志第七（去聲）　與至同用　一韻廿四小韻', 13, FADE)
    data = [7,5,5,4,4,4,6,2,6,5,16,7,1,7,2,3,2,13,8,4,1,2,6,3]
    labs = {0: '志', 2: '寺', 10: '餌', 17: '忌'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 114 + row * 50
        r = 3.2 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '志七、餌十六、忌十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿四戶，百廿三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '意慕也，在心為志', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '骨鏃不翦羽謂之志', 9, FADE, anchor='lm')
    txt(d, 572, 208, '寺：官之所止，九寺', 9, FADE, anchor='lm')
    txt(d, 572, 234, '字：乳也，又愛也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '志、值、寺、蛓、笥、試、胾、吏、字、眙、餌、駛、厠、異、置、侍、事、忌、熾、意、記、憙、䰯、亟', 7, FADE)
    txt(d, 300, 352, '廿四戶百廿三字；餌十六為最大　與至同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　志第七')
    seal(d, 690, 330)




def sc_zhi6(d):
    """124 至第六（去聲）志同用：五十四户、三百廿九字。鸟飞从高下至地。"""
    txt(d, 300, 26, '廣韻卷四　至第六（去聲）　志同用　一韻五十四小韻', 13, FADE)
    data = [13,1,10,24,2,9,9,15,11,6,17,6,2,9,2,6,8,4,2,1,15,5,12,2,8,8,7,5,3,5,2,9,7,14,1,2,10,3,6,6,2,6,8,5,2,3,1,7,1,1,1,2,1,2]
    labs = {0: '至', 3: '遂', 20: '致', 33: '四'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 8, i // 8
        cx, cy = 110 + col * 47, 100 + row * 29
        r = 2.2 + math.sqrt(c) * 1.15
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 6, ZHE, True)
    txt(d, 572, 104, '至十三、遂廿四', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '五十四戶，三百廿九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '到也，鳥飛從高下', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '地：重濁為地', 9, FADE, anchor='lm')
    txt(d, 572, 208, '二與四，皆數之始', 9, FADE, anchor='lm')
    txt(d, 572, 234, '墜，落也；萃，聚也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '至、位、郿、遂、醉、邃、類、祕、匱、濞、備、媿、帥、喟、豷、嗜、利、膩、屁、劓、致、棄、緻、寐、杘、冀、臮', 6, FADE)
    txt(d, 300, 332, '悸、翠、二、恣、次、懿、四、器、季、鼻、䁤、痺、萃、地、齂、肄、示、自、墜、出、遺、侐、轛、痓、屍、㿷、㽷', 6, FADE)
    txt(d, 300, 366, '五十四戶三百廿九字；遂廿四為最大　去聲第六韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　至第六')
    seal(d, 690, 330)




def sc_zhi5(d):
    """068 旨第五（上聲）：三十四户、一百三十三字。"""
    txt(d, 300, 26, '廣韻卷三　旨第五（上聲）　紙止同用　一韻三十四小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    big = {0: 8, 15: 14, 8: 12, 7: 10, 5: 9, 20: 8, 13: 4, 16: 5, 22: 5}
    labs = {0: '旨', 15: '壘', 8: '軌'}
    for i in range(34):
        col, row = i % 7, i // 7
        cx, cy = 122 + col * 52, 116 + row * 34
        c = big.get(i, 3)
        r = 3.5 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 120, '壘 14、軌 12', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '匕 10、几 9', 9, FADE, anchor='lm')
    txt(d, 572, 172, '旨 8、否 8', 9, FADE, anchor='lm')
    txt(d, 572, 202, '三十四戶，一百三十三字', 9, INK, anchor='lm')
    txt(d, 572, 232, '三等，旨止同用', 9, FADE, anchor='lm')
    txt(d, 300, 322, '旨、視、美、鄙、兕、几、姊、匕、軌、洧、矢、雉、死、牝、水、壘、揆', 8, FADE)
    txt(d, 300, 352, '三十四戶；壘十四為最大，匕、几次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　旨第五')
    seal(d, 690, 330)


def sc_ji12(d):
    """130 霽第十二（去聲）與祭同用：廿三户、二百五十三字。雨止。"""
    txt(d, 300, 26, '廣韻卷四　霽第十二（去聲）　祭同用　一韻廿三小韻', 13, FADE)
    data = [8,23,10,20,29,8,6,10,12,14,10,17,2,5,13,9,3,7,5,33,1,5,3]
    labs = {0: '霽', 1: '帝', 4: '第', 19: '麗'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 112 + row * 48
        r = 3.2 + math.sqrt(c) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '帝廿三、第廿九、麗三十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿三戶，二百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '雨止也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '濟：渡也、定也、止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '帝：諦也，王天下之號', 9, FADE, anchor='lm')
    txt(d, 572, 234, '麗：美也、著也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '霽、帝、嚌、替、第、砌、細、詣、計、蒵、契、翳、謎、閉、慧、桂、嘒、媲、薜、麗、□、泥、㰥', 6, FADE)
    txt(d, 300, 352, '廿三戶二百五十三字；麗三十三為最大　祭同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　霽第十二')
    seal(d, 690, 330)




def sc_mu11(d):
    """129 暮第十一（去聲）與遇同用：十九户、百五十三字。日晚而冥。"""
    txt(d, 300, 26, '廣韻卷四　暮第十一（去聲）　與遇同用　一韻十九小韻', 13, FADE)
    data = [6,5,13,12,4,15,14,17,15,7,2,6,4,5,5,7,13,2,1]
    labs = {0: '暮', 2: '路', 5: '顧', 7: '護'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 3.2 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '路十三、護十七、顧十五', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '十九戶，百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '日晚也，冥也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '慕：思慕；墓：墳墓', 9, FADE, anchor='lm')
    txt(d, 572, 208, '露者，陰之液也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '顧：迴視也；雇：本音户', 9, FADE, anchor='lm')
    txt(d, 300, 322, '暮、渡、路、妒、菟、顧、誤、護、訴、祚、笯、布、汙、怖、厝、絝、捕、謼、作', 7, FADE)
    txt(d, 300, 352, '十九戶百五十三字；護十七為最大　與遇同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　暮第十一')
    seal(d, 690, 330)




def sc_yu10(d):
    """128 遇第十（去聲）與暮同用：廿六户、百四十九字。不期而会。"""
    txt(d, 300, 26, '廣韻卷四　遇第十（去聲）　暮同用　一韻廿六小韻', 13, FADE)
    data = [7,3,5,3,11,16,10,6,8,7,4,11,14,2,4,5,2,3,6,2,9,2,3,2,2,2]
    labs = {0: '遇', 4: '附', 5: '注', 12: '務'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 104 + row * 37
        r = 3.0 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '注十六、務十四、附十一', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿六戶，百四十九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '不期而會', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '寓：寄也；住：止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '鑄：鎔鑄；霧：地氣發', 9, FADE, anchor='lm')
    txt(d, 572, 234, '付：與也；賦：斂也量也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '遇、嫗、樹、住、附、注、屨、昫、戍、裕、孺、赴、務、緅', 7, FADE)
    txt(d, 300, 332, '懼、芋、埾、捒、付、娶、註、驅、菆、䦌、尠、屢', 7, FADE)
    txt(d, 300, 360, '廿六戶百四十九字；注十六為最大　暮同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　遇第十')
    seal(d, 690, 330)




def sc_yu9(d):
    """127 御第九（去聲）獨用：廿五户、百廿字。近而使之。"""
    txt(d, 300, 26, '廣韻卷四　御第九（去聲）　獨用　一韻廿五小韻', 13, FADE)
    data = [3,9,10,6,9,4,4,2,9,3,10,4,5,1,3,2,2,3,20,1,2,2,2,3,1]
    labs = {0: '御', 2: '據', 11: '箸', 18: '豫'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 68, 106 + row * 43
        r = 3.0 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '御三、據十、豫二十', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿五戶，百廿字', 9, INK, anchor='lm')
    txt(d, 572, 154, '理也、侍也、進也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '馭：使馬也；語：説也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '豫：安也、備先也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '箸：匙箸；除：去也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '御、慮、據、覰、㰦、署、恕、著、䬡、疏、飫、箸、遽', 7, FADE)
    txt(d, 300, 330, '絮、助、怚、詛、洳、豫、噓、女、楚、處、絮、屐', 7, FADE)
    txt(d, 300, 358, '廿五戶百廿字；豫二十為最大　去聲第九韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　御第九')
    seal(d, 690, 330)




def sc_wei8(d):
    """126 未第八（去聲）獨用：十六户、百卅字。辰之未，口之味。"""
    txt(d, 300, 26, '廣韻卷四　未第八（去聲）　獨用　一韻十六小韻', 13, FADE)
    data = [8,3,17,2,11,6,3,12,4,24,7,7,5,18,2,1]
    labs = {0: '未', 2: '胃', 4: '沸', 9: '狒'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 108 + row * 54
        r = 3.2 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '未八、胃十七、狒廿四', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '十六戶，百卅字', 9, INK, anchor='lm')
    txt(d, 572, 154, '辰名，太歲在未', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '味：酸鹹甘苦辛', 9, FADE, anchor='lm')
    txt(d, 572, 208, '五味飬骨筋脈氣肉竅', 9, FADE, anchor='lm')
    txt(d, 572, 234, '尉：持火熨繒，俗作熨', 9, FADE, anchor='lm')
    txt(d, 300, 322, '未、貴、胃、魏、沸、費、□、尉、諱、□、既、毅、氣、欷、䤒、衣', 7, FADE)
    txt(d, 300, 352, '十六戶百卅字；狒廿四為最大　去聲第八韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　未第八')
    seal(d, 690, 330)




def sc_zhi7(d):
    """125 志第七（去聲）與至同用：廿四户、百廿三字。心之所之，亦矢之所之。"""
    txt(d, 300, 26, '廣韻卷四　志第七（去聲）　與至同用　一韻廿四小韻', 13, FADE)
    data = [7,5,5,4,4,4,6,2,6,5,16,7,1,7,2,3,2,13,8,4,1,2,6,3]
    labs = {0: '志', 2: '寺', 10: '餌', 17: '忌'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 114 + row * 50
        r = 3.2 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '志七、餌十六、忌十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿四戶，百廿三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '意慕也，在心為志', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '骨鏃不翦羽謂之志', 9, FADE, anchor='lm')
    txt(d, 572, 208, '寺：官之所止，九寺', 9, FADE, anchor='lm')
    txt(d, 572, 234, '字：乳也，又愛也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '志、值、寺、蛓、笥、試、胾、吏、字、眙、餌、駛、厠、異、置、侍、事、忌、熾、意、記、憙、䰯、亟', 7, FADE)
    txt(d, 300, 352, '廿四戶百廿三字；餌十六為最大　與至同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　志第七')
    seal(d, 690, 330)




def sc_zhi6(d):
    """069 止第六（上聲）：二十五户、一百二十六字。"""
    txt(d, 300, 26, '廣韻卷三　止第六（上聲）　紙旨同用　一韻二十五小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(10, '止'), (3, '市'), (3, '徵'), (3, '喜'), (4, '紀'), (7, '以'), (15, '似'),
            (4, '史'), (5, '耳'), (10, '里'), (7, '枲'), (1, '始'), (9, '歭'), (6, '起'),
            (5, '士'), (3, '俟'), (8, '子'), (2, '矣'), (6, '擬'), (2, '齒'), (3, '恥'),
            (3, '㓼'), (5, '滓'), (2, '譩'), (2, '伱')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 138 + col * 70, 112 + row * 38
        r = 6 + math.sqrt(c) * 3.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('止',) else FADE, width=1)
        txt(d, cx, cy, lab, 8, ZHE)
    txt(d, 572, 120, '似 15、止 10、里 10', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '歭 9、子 8、以 7', 9, FADE, anchor='lm')
    txt(d, 572, 172, '枲 7、起 6、擬 6', 9, FADE, anchor='lm')
    txt(d, 572, 202, '二十五戶，一百二十六字', 9, INK, anchor='lm')
    txt(d, 572, 232, '三等，之之上聲', 9, FADE, anchor='lm')
    txt(d, 300, 322, '止、市、徵、喜、紀、以、似、史、耳、里、枲、始、歭、起、士、子、齒、恥', 9, FADE)
    txt(d, 300, 352, '二十五戶；似十五為最大，止、里各十', 11, INK)
    caption(d, 692, 48, '廣韻卷三　止第六')
    seal(d, 690, 330)


def sc_wei7(d):
    """070 尾第七（上聲）：十三户、六十九字。"""
    txt(d, 300, 26, '廣韻卷三　尾第七（上聲）　獨用　一韻十三小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(8, '尾'), (6, '扆'), (2, '豈'), (4, '蟣'), (7, '斐'), (8, '匪'), (13, '韙'),
            (1, '鬼'), (5, '虺'), (2, '顗'), (5, '豨'), (2, '磈'), (6, '膹')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 138 + col * 86, 118 + row * 46
        r = 8 + math.sqrt(c) * 4.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('尾',) else FADE, width=1)
        txt(d, cx, cy, lab, 9, ZHE)
    txt(d, 572, 130, '韙 13、尾 8、匪 8', 10, ZHE, anchor='lm')
    txt(d, 572, 156, '斐 7、扆 6、膹 6', 9, FADE, anchor='lm')
    txt(d, 572, 182, '虺 5、豨 5', 9, FADE, anchor='lm')
    txt(d, 572, 210, '十三戶，六十九字', 9, INK, anchor='lm')
    txt(d, 572, 236, '八微之上聲', 9, FADE, anchor='lm')
    txt(d, 300, 326, '尾、扆、豈、蟣、斐、匪、韙、鬼、虺、顗、豨、磈、膹', 9, FADE)
    txt(d, 300, 352, '十三戶；韙十三為最大，鬼戶只一字', 11, INK)
    caption(d, 692, 48, '廣韻卷三　尾第七')
    seal(d, 690, 330)


def sc_yu8(d):
    """071 語第八（上聲）：二十五户、一百四十四字。"""
    txt(d, 300, 26, '廣韻卷三　語第八（上聲）　獨用　一韻二十五小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(12, '語'), (13, '吕'), (9, '佇'), (1, '與'), (4, '䰞'), (6, '汝'), (5, '暑'),
            (2, '杵'), (9, '貯'), (9, '諝'), (3, '楮'), (2, '許'), (10, '巨'), (7, '所'),
            (8, '楚'), (2, '阻'), (2, '齟'), (6, '咀'), (2, '缺'), (10, '舉'), (11, '叙'),
            (5, '去'), (2, '野'), (1, '苴'), (3, '苴')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 72, 112 + row * 38
        r = 6 + math.sqrt(c) * 3.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('語',) else FADE, width=1)
        txt(d, cx, cy, lab, 8, ZHE)
    txt(d, 572, 120, '吕 13、語 12', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '叙 11、巨 10、舉 10', 9, FADE, anchor='lm')
    txt(d, 572, 172, '佇 9、貯 9、諝 9', 9, FADE, anchor='lm')
    txt(d, 572, 202, '二十五戶，一百五十字', 9, INK, anchor='lm')
    txt(d, 572, 232, '三等，魚之上聲', 9, FADE, anchor='lm')
    txt(d, 300, 322, '語、吕、佇、與、汝、暑、杵、貯、諝、楮、許、巨、所、楚、阻、咀、舉、叙、去、野', 8, FADE)
    txt(d, 300, 352, '二十五戶；吕十三為最大，語十二次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　語第八')
    seal(d, 690, 330)


def sc_ji12(d):
    """130 霽第十二（去聲）與祭同用：廿三户、二百五十三字。雨止。"""
    txt(d, 300, 26, '廣韻卷四　霽第十二（去聲）　祭同用　一韻廿三小韻', 13, FADE)
    data = [8,23,10,20,29,8,6,10,12,14,10,17,2,5,13,9,3,7,5,33,1,5,3]
    labs = {0: '霽', 1: '帝', 4: '第', 19: '麗'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 112 + row * 48
        r = 3.2 + math.sqrt(c) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '帝廿三、第廿九、麗三十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿三戶，二百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '雨止也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '濟：渡也、定也、止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '帝：諦也，王天下之號', 9, FADE, anchor='lm')
    txt(d, 572, 234, '麗：美也、著也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '霽、帝、嚌、替、第、砌、細、詣、計、蒵、契、翳、謎、閉、慧、桂、嘒、媲、薜、麗、□、泥、㰥', 6, FADE)
    txt(d, 300, 352, '廿三戶二百五十三字；麗三十三為最大　祭同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　霽第十二')
    seal(d, 690, 330)




def sc_mu11(d):
    """129 暮第十一（去聲）與遇同用：十九户、百五十三字。日晚而冥。"""
    txt(d, 300, 26, '廣韻卷四　暮第十一（去聲）　與遇同用　一韻十九小韻', 13, FADE)
    data = [6,5,13,12,4,15,14,17,15,7,2,6,4,5,5,7,13,2,1]
    labs = {0: '暮', 2: '路', 5: '顧', 7: '護'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 3.2 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '路十三、護十七、顧十五', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '十九戶，百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '日晚也，冥也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '慕：思慕；墓：墳墓', 9, FADE, anchor='lm')
    txt(d, 572, 208, '露者，陰之液也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '顧：迴視也；雇：本音户', 9, FADE, anchor='lm')
    txt(d, 300, 322, '暮、渡、路、妒、菟、顧、誤、護、訴、祚、笯、布、汙、怖、厝、絝、捕、謼、作', 7, FADE)
    txt(d, 300, 352, '十九戶百五十三字；護十七為最大　與遇同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　暮第十一')
    seal(d, 690, 330)




def sc_yu10(d):
    """128 遇第十（去聲）與暮同用：廿六户、百四十九字。不期而会。"""
    txt(d, 300, 26, '廣韻卷四　遇第十（去聲）　暮同用　一韻廿六小韻', 13, FADE)
    data = [7,3,5,3,11,16,10,6,8,7,4,11,14,2,4,5,2,3,6,2,9,2,3,2,2,2]
    labs = {0: '遇', 4: '附', 5: '注', 12: '務'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 104 + row * 37
        r = 3.0 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '注十六、務十四、附十一', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿六戶，百四十九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '不期而會', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '寓：寄也；住：止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '鑄：鎔鑄；霧：地氣發', 9, FADE, anchor='lm')
    txt(d, 572, 234, '付：與也；賦：斂也量也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '遇、嫗、樹、住、附、注、屨、昫、戍、裕、孺、赴、務、緅', 7, FADE)
    txt(d, 300, 332, '懼、芋、埾、捒、付、娶、註、驅、菆、䦌、尠、屢', 7, FADE)
    txt(d, 300, 360, '廿六戶百四十九字；注十六為最大　暮同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　遇第十')
    seal(d, 690, 330)




def sc_yu9(d):
    """072 麌第九（上聲）：二十一户、一百三十七字。"""
    txt(d, 300, 26, '廣韻卷三　麌第九（上聲）　姥同用　一韻二十一小韻', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(3, '麌'), (15, '羽'), (10, '甫'), (2, '武'), (15, '父'), (13, '撫'), (3, '柱'),
            (12, '詡'), (4, '豎'), (12, '庾'), (5, '主'), (3, '傴'), (4, '拄'), (3, '乳'),
            (2, '窶'), (2, '數'), (11, '矩'), (1, '取'), (13, '縷'), (2, '缺'), (2, '䝒')]
    for i, (c, lab) in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 72, 112 + row * 38
        r = 6 + math.sqrt(c) * 3.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('麌',) else FADE, width=1)
        txt(d, cx, cy, lab, 8, ZHE)
    txt(d, 572, 120, '武 24、甫 19', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '羽 15、父 15、撫 13', 9, FADE, anchor='lm')
    txt(d, 572, 172, '縷 13、詡 12、庾 12', 9, FADE, anchor='lm')
    txt(d, 572, 202, '二十一戶，一百六十六字', 9, INK, anchor='lm')
    txt(d, 572, 232, '三等，虞之上聲', 9, FADE, anchor='lm')
    txt(d, 300, 322, '麌、羽、甫、武、父、撫、柱、詡、豎、庾、主、傴、拄、乳、窶、數、矩、取、縷', 8, FADE)
    txt(d, 300, 352, '二十一戶；武二十四為最大，甫十九次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　麌第九')
    seal(d, 690, 330)



def sc_lao10(d):
    """073 姥第十（上聲）：十八户、一百三十八字。"""
    txt(d, 300, 26, '廣韻卷三　姥第十（上聲）　獨用　一韻十八小韻', 13, FADE)
    data = [(6, '姥'), (4, '土'), (9, '杜'), (10, '魯'), (2, '蔖'), (11, '覩'), (21, '古'),
            (5, '五'), (2, '簿'), (5, '粗'), (6, '祖'), (7, '虎'), (10, '隖'), (2, '苦'),
            (5, '怒'), (23, '户'), (5, '普'), (5, '補')]
    x0, y0, dx, dy = 128, 98, 70, 42
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('姥', '户') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('姥', '户') else FADE)
    box(d, 96, 62, 452, 290)
    txt(d, 572, 120, '户 23、古 21', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '覩 11、魯 10、隖 10', 9, FADE, anchor='lm')
    txt(d, 572, 172, '杜 9、虎 7、姥 6、祖 6', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十八戶，一百三十八字', 9, INK, anchor='lm')
    txt(d, 572, 228, '獨用，模之上聲', 9, INK, anchor='lm')
    txt(d, 300, 322, '姥、土、杜、魯、蔖、覩、古、五、簿、粗、祖、虎、隖、苦、怒、户、普、補', 8, FADE)
    txt(d, 300, 352, '十八戶；户二十三為最大，古二十一次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　姥第十')


def sc_ji11(d):
    """074 薺第十一（上聲）：十三户、八十九字。"""
    txt(d, 300, 26, '廣韻卷三　薺第十一（上聲）　獨用　一韻十三小韻', 13, FADE)
    data = [(5, '濟'), (13, '邸'), (7, '弟'), (13, '禰'), (2, '洗'), (4, '泚'), (12, '啓'),
            (8, '徯'), (7, '米'), (8, '陛'), (2, '缺'), (6, '堄'), (2, '㪏')]
    x0, y0, dx, dy = 134, 104, 68, 56
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('濟', '邸', '禰') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('濟', '邸', '禰') else FADE)
    box(d, 96, 66, 452, 290)
    txt(d, 572, 120, '邸 13、禰 13、啓 12', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '徯 8、陛 8、弟 7、米 7', 9, FADE, anchor='lm')
    txt(d, 572, 172, '堄 6、濟 5、泚 4', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十三戶，八十九字', 9, INK, anchor='lm')
    txt(d, 572, 228, '獨用，齊之上聲', 9, INK, anchor='lm')
    txt(d, 300, 322, '濟、邸、弟、禰、洗、泚、啓、徯、米、陛、一、堄、㪏', 8, FADE)
    txt(d, 300, 352, '十三戶；邸、禰各十三為最大，啓十二次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　薺第十一')


def sc_xie12(d):
    """075 蟹第十二（上聲）：十五户、四十五字，骇同用。"""
    txt(d, 300, 26, '廣韻卷三　蟹第十二（上聲）　駭同用　一韻十五小韻', 13, FADE)
    data = [(7, '蟹'), (5, '買'), (3, '缺'), (3, '廌'), (2, '嬭'), (6, '罷'), (3, '矮'),
            (2, '擺'), (3, '解'), (3, '灑'), (3, '缺'), (1, '缺'), (1, '夥'), (1, '扮'), (2, '箉')]
    x0, y0, dx, dy = 132, 104, 66, 54
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 8 + (c ** 0.5) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('蟹', '解') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('蟹', '解') else FADE)
    box(d, 96, 66, 452, 290)
    txt(d, 572, 120, '蟹 7、罷 6、買 5', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '解 3、廌 3、矮 3、灑 3', 9, FADE, anchor='lm')
    txt(d, 572, 172, '底本殘字三户，標缺', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十五戶，四十五字', 9, INK, anchor='lm')
    txt(d, 572, 228, '駭同用，佳之上聲', 9, INK, anchor='lm')
    txt(d, 300, 322, '蟹、買、缺、廌、嬭、罷、矮、擺、解、灑、缺、缺、夥、扮、箉', 8, FADE)
    txt(d, 300, 352, '十五戶；蟹七為最大，罷六次之，全韻只四十五字', 11, INK)
    caption(d, 692, 46, '廣韻卷三　蟹第十二')


def sc_hai13(d):
    """076 駭第十三（上聲）：四户、十四字，独用。"""
    txt(d, 300, 26, '廣韻卷三　駭第十三（上聲）　獨用　一韻四小韻', 13, FADE)
    data = [(4, '駭'), (4, '楷'), (4, '騃'), (2, '挨')]
    for i, (c, lab) in enumerate(data):
        cx = 196 + i * 72
        cy = 172
        r = 12 + (c ** 0.5) * 7.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('駭', '楷') else FADE, width=1)
        txt(d, cx, cy, lab, 10, INK if lab in ('駭', '楷') else FADE)
    box(d, 120, 96, 448, 290)
    txt(d, 572, 120, '四户：駭 4、楷 4', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '騃 4、挨 2', 9, FADE, anchor='lm')
    txt(d, 572, 202, '四戶，十四字', 9, INK, anchor='lm')
    txt(d, 572, 228, '獨用，上聲最小之韻', 9, INK, anchor='lm')
    txt(d, 300, 258, '駭、絯、侅、駴 ／ 楷、鍇 ／ 騃、娾 ／ 挨、唉', 9, FADE)
    txt(d, 300, 274, '四户，户各四字上下，韵内无大户', 9, FADE)
    txt(d, 300, 352, '四戶十四字，二百六韻中最簡者之一', 11, INK)
    caption(d, 692, 46, '廣韻卷三　駭第十三')


def sc_hui14(d):
    """077 賄第十四（上聲）：十七户、一百字，海同用。"""
    txt(d, 300, 26, '廣韻卷三　賄第十四（上聲）　海同用　一韻十七小韻', 13, FADE)
    data = [(7, '賄'), (10, '猥'), (16, '磥'), (5, '錞'), (3, '辠'), (6, '浼'), (8, '骽'),
            (9, '瘣'), (5, '䫥'), (5, '䏨'), (8, '餧'), (1, '缺'), (7, '頠'), (8, '皠'),
            (3, '琲'), (2, '嶊'), (1, '倄')]
    x0, y0, dx, dy = 132, 100, 66, 54
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('賄', '磥', '琲') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('賄', '磥', '琲') else FADE)
    box(d, 96, 64, 448, 290)
    txt(d, 572, 120, '磥 16、猥 10、瘣 9', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '骽 8、餧 8、皠 8、賄 7', 9, FADE, anchor='lm')
    txt(d, 572, 172, '底本殘字一户，標缺', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十七戶，一百字', 9, INK, anchor='lm')
    txt(d, 572, 228, '海同用，灰之上聲', 9, INK, anchor='lm')
    txt(d, 300, 322, '賄、猥、磥、錞、辠、浼、骽、瘣、䫥、䏨、餧、缺、頠、皠、琲、嶊、倄', 8, FADE)
    txt(d, 300, 352, '十七戶；磥十六為最大，猥十次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　賄第十四')


def sc_hai15(d):
    """078 海第十五（上聲）：二十一户、六十六字，海同用。"""
    txt(d, 300, 26, '廣韻卷三　海第十五（上聲）　海同用　二十一戶　六十六字', 13, FADE)
    data = [(3, '海'), (9, '愷'), (4, '宰'), (11, '駘'), (3, '乃'), (4, '亥'), (3, '改'),
            (1, '啡'), (7, '采'), (1, '茝'), (1, '等'), (2, '䆀'), (1, '在'), (2, '俖'),
            (4, '欸'), (1, '佁'), (1, '㘆'), (1, '疓'), (2, '唻'), (2, '䑂'), (3, '倍')]
    x0, y0, dx, dy = 132, 92, 66, 42
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.6
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=INK if lab in ('海', '駘', '愷') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('海', '駘', '愷') else FADE)
    box(d, 96, 62, 448, 282)
    txt(d, 572, 120, '駘 11、愷 9、采 7', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '宰 4、亥 4、欸 4', 9, FADE, anchor='lm')
    txt(d, 572, 172, '倍戶之後即接', 9, FADE, anchor='lm')
    txt(d, 572, 196, '軫第十六', 9, FADE, anchor='lm')
    txt(d, 572, 226, '二十一戶，六十六字', 9, INK, anchor='lm')
    txt(d, 572, 252, '海同用，咍之上聲', 9, INK, anchor='lm')
    txt(d, 300, 306, '海、愷、宰、駘、乃、亥、改、啡、采、茝、等、䆀、在、俖、欸、佁、㘆、疓、唻、䑂、倍', 8, FADE)
    txt(d, 300, 340, '二十一戶；駘十一為最大，愷九次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　海第十五')


def sc_zhen16(d):
    """079 軫第十六（上聲）：十八户、一百一十五字，凖同用。"""
    txt(d, 300, 26, '廣韻卷三　軫第十六（上聲）　凖同用　一韻十八小韻', 13, FADE)
    data = [(23, '軫'), (1, '辴'), (6, '腎'), (3, '忍'), (6, '矤'), (5, '嶙'), (4, '紖'),
            (4, '緊'), (2, '盡'), (2, '㯸'), (4, '牝'), (5, '釿'), (1, '笉'), (10, '窘'),
            (14, '引'), (14, '愍'), (10, '泯'), (7, '殞')]
    x0, y0, dx, dy = 130, 96, 66, 46
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('軫', '引', '愍') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('軫', '引', '愍') else FADE)
    box(d, 96, 62, 448, 280)
    txt(d, 572, 120, '軫 23、引 14、愍 14', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '窘 10、泯 10、殞 7', 9, FADE, anchor='lm')
    txt(d, 572, 172, '軫户二十三，全韻最大', 9, FADE, anchor='lm')
    txt(d, 572, 202, '十八戶，一百二十一字', 9, INK, anchor='lm')
    txt(d, 572, 228, '凖同用，真之上聲', 9, INK, anchor='lm')
    txt(d, 300, 310, '軫、辴、腎、忍、矤、嶙、紖、緊、盡、㯸、牝、釿、笉、窘、引、愍、泯、殞', 8, FADE)
    txt(d, 300, 342, '十八戶；軫二十三為最大，引、愍各十四次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　軫第十六')


def sc_zhun17(d):
    """080 凖第十七（上聲）：十五户、四十八字。"""
    txt(d, 300, 26, '廣韻卷三　凖第十七（上聲）　一韻十五小韻', 13, FADE)
    data = [(4, '凖'), (8, '尹'), (9, '筍'), (1, '蝡'), (9, '蠢'), (4, '盾'), (1, '偆'),
            (2, '耣'), (1, '□'), (1, '□'), (3, '螼'), (1, '賰'), (2, '脪'), (1, '濜'), (1, '屒')]
    x0, y0, dx, dy = 138, 104, 66, 56
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 8 + (c ** 0.5) * 5.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('凖', '筍', '蠢') else FADE, width=1)
        txt(d, cx, cy, lab, 10, INK if lab in ('凖', '筍', '蠢') else FADE)
    box(d, 104, 70, 444, 268)
    txt(d, 572, 120, '筍 9、蠢 9、尹 8', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '凖 4、盾 4、螼 3', 9, FADE, anchor='lm')
    txt(d, 572, 174, '十五戶，四十八字', 9, INK, anchor='lm')
    txt(d, 572, 202, '全韻不足五十字', 9, INK, anchor='lm')
    txt(d, 572, 228, '七戶一字（蝡、偆、賰、濜、屒等）', 9, FADE, anchor='lm')
    txt(d, 300, 306, '凖、尹、筍、蝡、蠢、盾、偆、耣、□、□、螼、賰、脪、濜、屒', 8, FADE)
    txt(d, 300, 340, '十五戶；筍、蠢各九為最大，尹八次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　凖第十七')


def sc_wen18(d):
    """081 吻第十八（上聲）：八户、四十七字，隱同用。"""
    txt(d, 300, 26, '廣韻卷三　吻第十八（上聲）　隱同用　一韻八小韻', 13, FADE)
    data = [(7, '吻'), (3, '粉'), (14, '憤'), (2, '忿'), (10, '惲'), (5, '齳'), (4, '抎'), (2, '□')]
    x0, y0, dx, dy = 150, 110, 78, 62
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 4) * dx
        cy = y0 + (i // 4) * dy
        r = 10 + (c ** 0.5) * 6.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('吻', '憤') else FADE, width=1)
        txt(d, cx, cy, lab, 11, INK if lab in ('吻', '憤') else FADE)
    box(d, 110, 74, 440, 270)
    txt(d, 572, 120, '憤 14、惲 10、吻 7', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '齳 5、抎 4、粉 3', 9, FADE, anchor='lm')
    txt(d, 572, 174, '八戶，四十七字', 9, INK, anchor='lm')
    txt(d, 572, 202, '全韻不足五十字', 9, INK, anchor='lm')
    txt(d, 572, 228, '隱同用，真之上聲', 9, FADE, anchor='lm')
    txt(d, 300, 306, '吻、粉、憤、忿、惲、齳、抎、□', 8, FADE)
    txt(d, 300, 340, '八戶；憤十四最大，惲十次之，吻戶僅七字', 11, INK)
    caption(d, 692, 46, '廣韻卷三　吻第十八')


def sc_yin19(d):
    """082 隱第十九（上聲）：八户、三十字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　隱第十九（上聲）　獨用　一韻八小韻', 13, FADE)
    data = [(11, '隱'), (11, '謹'), (2, '□'), (1, '赾'), (2, '近'), (1, '齔'), (1, '听'), (1, '䘆')]
    x0, y0, dx, dy = 150, 110, 78, 62
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 4) * dx
        cy = y0 + (i // 4) * dy
        r = 10 + (c ** 0.5) * 7.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('隱', '謹') else FADE, width=1)
        txt(d, cx, cy, lab, 11, INK if lab in ('隱', '謹') else FADE)
    box(d, 110, 74, 440, 270)
    txt(d, 572, 120, '隱 11、謹 11 並列', 10, ZHE, anchor='lm')
    txt(d, 572, 146, '近 2、□ 2，餘四戶各一字', 9, FADE, anchor='lm')
    txt(d, 572, 174, '八戶，三十字', 9, INK, anchor='lm')
    txt(d, 572, 202, '全韻最弱之一', 9, INK, anchor='lm')
    txt(d, 572, 228, '隱訓七義：藏、痛、私、安、定、微', 9, FADE, anchor='lm')
    txt(d, 300, 306, '隱、謹、□、赾、近、齔、听、䘆', 8, FADE)
    txt(d, 300, 340, '八戶；隱、謹各十一並為最大，四戶一字', 11, INK)
    caption(d, 692, 46, '廣韻卷三　隱第十九')


def sc_ruan20(d):
    """083 阮第二十（上聲）：十五户、八十五字，混很同用。"""
    txt(d, 300, 26, '廣韻卷三　阮第二十（上聲）　混很同用　一韻十五小韻', 13, FADE)
    data = [(3, '阮'), (2, '遠'), (12, '偃'), (5, '湕'), (4, '寋'), (1, '言'),
            (4, '言'), (4, '幰'), (7, '晚'), (6, '反'), (4, '圈'), (20, '婉'),
            (6, '䅚'), (7, '暅'), (4, '飯')]
    x0, y0, dx, dy = 132, 98, 62, 50
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('阮', '遠', '婉') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('阮', '遠', '婉') else FADE)
    box(d, 96, 62, 448, 262)
    txt(d, 572, 118, '婉 20、偃 12', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '晚 7、暅 7、反 6、䅚 6', 9, FADE, anchor='lm')
    txt(d, 572, 172, '十五戶，八十五字', 9, INK, anchor='lm')
    txt(d, 572, 200, '阮戶僅三字，遠戶二字', 9, INK, anchor='lm')
    txt(d, 572, 226, '混、很同用', 9, FADE, anchor='lm')
    txt(d, 572, 252, '阮無義訓，唯記其為姓', 9, ZHE, anchor='lm')
    txt(d, 300, 300, '阮、遠、偃、湕、寋、言、言、幰、晚、反、圈、婉、䅚、暅、飯', 8, FADE)
    txt(d, 300, 338, '十五戶；婉二十為最大，偃十二次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　阮第二十')


def sc_hun21(d):
    """084 混第二十一（上聲）：十七户、九十七字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　混第二十一（上聲）　獨用　一韻十七小韻', 13, FADE)
    data = [(16, '混'), (1, '翉'), (3, '忖'), (6, '本'), (4, '損'), (6, '□'), (3, '穏'),
            (9, '囤'), (1, '鱒'), (12, '鯀'), (4, '畽'), (10, '閫'), (4, '□'), (4, '獖'),
            (1, '懣'), (1, '㶧'), (2, '□')]
    x0, y0, dx, dy = 130, 96, 66, 46
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('混', '鯀', '閫') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('混', '鯀', '閫') else FADE)
    box(d, 96, 62, 448, 280)
    txt(d, 572, 118, '混 16、鯀 12、閫 10', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '囤 9、本 6、□ 6', 9, FADE, anchor='lm')
    txt(d, 572, 172, '十七戶，九十七字', 9, INK, anchor='lm')
    txt(d, 572, 200, '混沌者，陰陽未分', 9, INK, anchor='lm')
    txt(d, 572, 226, '四戶一字（翉、鱒、懣、㶧）', 9, FADE, anchor='lm')
    txt(d, 300, 306, '混、翉、忖、本、損、□、穏、囤、鱒、鯀、畽、閫、□、獖、懣、㶧、□', 8, FADE)
    txt(d, 300, 340, '十七戶；混十六最大，鯀十二、閫十次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　混第二十一')


def sc_hen22(d):
    """085 很第二十二（上聲）：三户、八字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　很第二十二（上聲）　獨用　一韻三小韻', 13, FADE)
    data = [(2, '很'), (4, '墾'), (2, '䫀')]
    x0, y0, dx = 200, 130, 96
    for i, (c, lab) in enumerate(data):
        cx = x0 + i * dx
        cy = y0
        r = 14 + (c ** 0.5) * 10
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK, width=1)
        txt(d, cx, cy, lab, 13, INK)
    box(d, 120, 80, 420, 240)
    txt(d, 572, 120, '墾 4、很 2、䫀 2', 10, ZHE, anchor='lm')
    txt(d, 572, 148, '三戶，八字', 9, INK, anchor='lm')
    txt(d, 572, 176, '全韻最短之一', 9, INK, anchor='lm')
    txt(d, 572, 202, '很訓「很戻」，俗作狠', 9, FADE, anchor='lm')
    txt(d, 572, 228, '墾者耕也，齦者齧也', 9, FADE, anchor='lm')
    txt(d, 300, 292, '很、墾、䫀', 8, FADE)
    txt(d, 300, 330, '三戶；墾四為最大，很、䫀各二', 11, INK)
    caption(d, 692, 46, '廣韻卷三　很第二十二')


def sc_han23(d):
    """086 旱第二十三（上聲）：十一户、六十七字，緩同用。"""
    txt(d, 300, 26, '廣韻卷三　旱第二十三（上聲）　緩同用　一韻十一小韻', 13, FADE)
    data = [(5, '旱'), (8, '亶'), (2, '坦'), (11, '散'), (11, '但'), (3, '瓉'),
            (12, '笴'), (5, '嬾'), (2, '侃'), (7, '䍐'), (1, '䰖')]
    x0, y0, dx, dy = 148, 108, 76, 58
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 4) * dx
        cy = y0 + (i // 4) * dy
        r = 9 + (c ** 0.5) * 5.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('旱', '笴', '散', '但') else FADE, width=1)
        txt(d, cx, cy, lab, 11, INK if lab in ('旱', '笴', '散', '但') else FADE)
    box(d, 110, 74, 440, 268)
    txt(d, 572, 118, '笴 12、散 11、但 11', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '亶 8、䍐 7、旱 5', 9, FADE, anchor='lm')
    txt(d, 572, 172, '十一戶，六十七字', 9, INK, anchor='lm')
    txt(d, 572, 200, '旱訓「不雨」，戶僅五字', 9, INK, anchor='lm')
    txt(d, 572, 226, '緩同用', 9, FADE, anchor='lm')
    txt(d, 300, 300, '旱、亶、坦、散、但、瓉、笴、嬾、侃、䍐、䰖', 8, FADE)
    txt(d, 300, 338, '十一戶；笴十二最大，散、但各十一', 11, INK)
    caption(d, 692, 46, '廣韻卷三　旱第二十三')


def sc_huan24(d):
    """087 緩第二十四（上聲）：十七户、八十字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　緩第二十四（上聲）　獨用　一韻十七小韻', 13, FADE)
    data = [(14, '緩'), (4, '短'), (3, '椀'), (4, '疃'), (3, '算'), (12, '管'), (1, '卵'),
            (8, '款'), (7, '煗'), (8, '纂'), (3, '伴'), (5, '滿'), (5, '粄'), (1, '鄹'),
            (3, '斷'), (1, '攤'), (2, '坢')]
    x0, y0, dx, dy = 132, 96, 63, 48
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('緩', '管') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('緩', '管') else FADE)
    box(d, 96, 62, 448, 284)
    txt(d, 572, 118, '緩 14、管 12', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '款 8、纂 8、煗 7', 9, FADE, anchor='lm')
    txt(d, 572, 172, '十七戶，八十字', 9, INK, anchor='lm')
    txt(d, 572, 200, '緩訓「舒也」，不訓慢', 9, INK, anchor='lm')
    txt(d, 572, 226, '三戶一字（卵、鄹、攤）', 9, FADE, anchor='lm')
    txt(d, 300, 306, '緩、短、椀、疃、算、管、卵、款、煗、纂、伴、滿、粄、鄹、斷、攤、坢', 8, FADE)
    txt(d, 300, 340, '十七戶；緩十四最大，管十二次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　緩第二十四')


def sc_shan25(d):
    """088 潸第二十五（上聲）：十四户、三十九字，產同用。"""
    txt(d, 300, 26, '廣韻卷三　潸第二十五（上聲）　產同用　一韻十四小韻', 13, FADE)
    data = [(1, '潸'), (1, '綰'), (6, '版'), (3, '䩆'), (4, '赧'), (5, '僴'),
            (7, '睆'), (3, '阪'), (2, '矕'), (2, '□'), (1, '□'), (1, '㹽'), (1, '眅'), (2, '撰')]
    x0, y0, dx, dy = 140, 104, 68, 54
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 8 + (c ** 0.5) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('潸', '睆') else FADE, width=1)
        txt(d, cx, cy, lab, 10, INK if lab in ('潸', '睆') else FADE)
    box(d, 100, 72, 440, 264)
    txt(d, 572, 118, '睆 7、版 6、僴 5', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '赧 4、䩆 3、阪 3', 9, FADE, anchor='lm')
    txt(d, 572, 172, '十四戶，三十九字', 9, INK, anchor='lm')
    txt(d, 572, 200, '潸戶一字，訓淚下皃', 9, INK, anchor='lm')
    txt(d, 572, 226, '產同用', 9, FADE, anchor='lm')
    txt(d, 300, 300, '潸、綰、版、䩆、赧、僴、睆、阪、矕、□、□、㹽、眅、撰', 8, FADE)
    txt(d, 300, 338, '十四戶；睆七最大，版六次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　潸第二十五')


def sc_chan26(d):
    """089 產第二十六（上聲）：十户、四十五字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　產第二十六（上聲）　獨用　一韻十小韻', 13, FADE)
    data = [(10, '產'), (5, '限'), (1, '□'), (7, '簡'), (6, '剗'),
            (8, '棧'), (1, '眼'), (4, '醆'), (2, '㦃'), (1, '齦')]
    x0, y0, dx, dy = 148, 120, 80, 56
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 4) * dx
        cy = y0 + (i // 4) * dy
        r = 11 + (c ** 0.5) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('產', '棧', '簡') else FADE, width=1)
        txt(d, cx, cy, lab, 11, INK if lab in ('產', '棧', '簡') else FADE)
    box(d, 116, 78, 436, 272)
    txt(d, 572, 118, '產 10、棧 8、簡 7', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '剗 6、限 5、醆 4', 9, FADE, anchor='lm')
    txt(d, 572, 172, '十戶，四十五字', 9, INK, anchor='lm')
    txt(d, 572, 200, '產訓生也，兼大籥之器', 9, INK, anchor='lm')
    txt(d, 572, 226, '三戶一字（□、眼、齦）', 9, FADE, anchor='lm')
    txt(d, 300, 306, '產、限、□、簡、剗、棧、眼、醆、㦃、齦', 8, FADE)
    txt(d, 300, 340, '十戶；產十為最大，棧八、簡七次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　產第二十六')


def sc_xian27(d):
    """090 銑第二十七（上聲）：十七户、一百二十四字，獮同用。"""
    txt(d, 300, 26, '廣韻卷三　銑第二十七（上聲）　獮同用　一韻十七小韻', 13, FADE)
    data = [(11, '銑'), (15, '腆'), (5, '典'), (5, '蝘'), (3, '殄'), (13, '繭'),
            (13, '峴'), (5, '顯'), (4, '㨠'), (4, '撚'), (11, '編'), (14, '泫'),
            (8, '畎'), (7, '辮'), (1, '犬'), (4, '□'), (1, '齞')]
    x0, y0, dx, dy = 132, 96, 63, 47
    for i, (c, lab) in enumerate(data):
        cx = x0 + (i % 5) * dx
        cy = y0 + (i // 5) * dy
        r = 7 + (c ** 0.5) * 4.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if lab in ('銑', '泫', '腆') else FADE, width=1)
        txt(d, cx, cy, lab, 9, INK if lab in ('銑', '泫', '腆') else FADE)
    box(d, 96, 62, 448, 270)
    txt(d, 572, 118, '腆 15、泫 14、繭 13', 10, ZHE, anchor='lm')
    txt(d, 572, 144, '峴 13、銑 11、編 11', 9, FADE, anchor='lm')
    txt(d, 572, 172, '十七戶，一百二十四字', 9, INK, anchor='lm')
    txt(d, 572, 200, '銑戶十一，非最大', 9, INK, anchor='lm')
    txt(d, 572, 226, '二戶一字（犬、齞）', 9, FADE, anchor='lm')
    txt(d, 300, 300, '銑、腆、典、蝘、殄、繭、峴、顯、㨠、撚、編、泫、畎、辮、犬、□、齞', 8, FADE)
    txt(d, 300, 338, '十七戶；腆十五最大，泫十四次之', 11, INK)
    caption(d, 692, 46, '廣韻卷三　銑第二十七')


def sc_mian28(d):
    """091 獮第二十八（上聲）：四十五户、二百七十五字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　獮第二十八（上聲）　獨用　一韻四十五小韻', 13, FADE)
    data = [13, 8, 7, 10, 17, 3, 1, 9, 8, 11, 11, 14, 5, 1, 9, 7, 4, 5, 10, 2, 3, 5, 4, 10,
            4, 2, 6, 3, 17, 4, 7, 7, 9, 3, 5, 1, 2, 4, 8, 7, 1, 3, 3, 1, 1]
    labs = {0: '獮', 4: '□', 11: '翦', 10: '善', 9: '蹇', 28: '輭'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 7, i // 7
        cx, cy = 122 + col * 50, 100 + row * 23
        r = 3.4 + math.sqrt(c) * 1.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '□ 17、輭 17 並列', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '翦 14、獮 13', 9, FADE, anchor='lm')
    txt(d, 572, 160, '善 11、蹇 11、展 10', 9, FADE, anchor='lm')
    txt(d, 572, 190, '四十五戶，二百七十五字', 9, INK, anchor='lm')
    txt(d, 572, 220, '上聲第二大韻', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '獮戶十三，非最大', 9, FADE, anchor='lm')
    txt(d, 300, 322, '獮、演、踐、展、□、趁、淺、闡、遣、蹇、善、翦、蹨、□、輦、齴、件、辯、緬、褊 ……', 8, FADE)
    txt(d, 300, 352, '四十五戶；□、輭各十七並為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　獮第二十八')
    seal(d, 690, 330)


def sc_xiao29(d):
    """092 篠第二十九（上聲）：十二户、九十三字，小同用。"""
    txt(d, 300, 26, '廣韻卷三　篠第二十九（上聲）　小同用　一韻十二小韻', 13, FADE)
    data = [7, 12, 9, 14, 3, 4, 15, 9, 5, 8, 2, 5]
    labs = {0: '篠', 1: '皎', 3: '了', 6: '杳', 7: '嬲'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 132 + col * 78, 126 + row * 66
        r = 7.0 + math.sqrt(c) * 4.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 11, ZHE, True)
    txt(d, 572, 108, '杳 15、了 14', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '皎 12、鳥 9', 9, FADE, anchor='lm')
    txt(d, 572, 160, '嬲 9、窕 8', 9, FADE, anchor='lm')
    txt(d, 572, 190, '十二戶，九十三字', 9, INK, anchor='lm')
    txt(d, 572, 220, '篠戶七，居第六', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '與小韵同用', 9, FADE, anchor='lm')
    txt(d, 300, 322, '篠、皎、鳥、了、朓、䥵、杳、嬲、皛、窕、磽、湫', 8, FADE)
    txt(d, 300, 352, '十二戶；杳十五為最大，了十四次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　篠第二十九')
    seal(d, 690, 330)


def sc_xiao30(d):
    """093 小第三十（上聲）：二十三户、一百二十五字，篠同用。"""
    txt(d, 300, 26, '廣韻卷三　小第三十（上聲）　篠同用　一韻二十三小韻', 13, FADE)
    data = [2, 11, 3, 4, 1, 3, 7, 8, 5, 8, 10, 5, 12, 4, 4, 8, 7, 3, 8, 1, 9, 1, 1]
    labs = {0: '小', 1: '肇', 10: '眇', 12: '矯', 13: '表'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 124 + col * 62, 104 + row * 42
        r = 4.6 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 108, '矯 12、肇 11', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '眇 10、繚 9', 9, FADE, anchor='lm')
    txt(d, 572, 160, '縹 8、摽 8、藨 8、剿 8', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十三戶，一百二十五字', 9, INK, anchor='lm')
    txt(d, 572, 220, '小戶二，最小', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '與篠韵同用', 9, FADE, anchor='lm')
    txt(d, 300, 322, '小、肇、沼、夭、巐、少、擾、摽、□、縹、眇、紹、矯、表、褾、藨、鷕、悄、剿、镽、繚、麃、闄', 8, FADE)
    txt(d, 300, 352, '二十三戶；矯十二為最大，小戶止二字', 11, INK)
    caption(d, 692, 48, '廣韻卷三　小第三十')
    seal(d, 690, 330)


def sc_qiao31(d):
    """094 巧第三十一（上聲）：十四户、六十六字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　巧第三十一（上聲）　獨用　一韻十四小韻', 13, FADE)
    data = [2, 6, 3, 3, 7, 15, 8, 5, 4, 1, 2, 7, 2, 1]
    labs = {0: '巧', 5: '絞', 6: '爪', 4: '卯'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 132 + col * 76, 108 + row * 52
        r = 8.0 + math.sqrt(c) * 3.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 11, ZHE, True)
    txt(d, 572, 108, '絞 15，一韵之首', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '爪 8、卯 7、煼 7', 9, FADE, anchor='lm')
    txt(d, 572, 160, '澩 6、拗 5', 9, FADE, anchor='lm')
    txt(d, 572, 190, '十四戶，六十六字', 9, INK, anchor='lm')
    txt(d, 572, 220, '巧戶止二字', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '去聲另有巧偽一讀', 9, FADE, anchor='lm')
    txt(d, 300, 322, '巧、澩、飽、㺒、卯、絞、爪、拗、鮑、齩、䰫、煼、䝤、□', 8, FADE)
    txt(d, 300, 352, '十四戶；絞十五為最大，爪八次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　巧第三十一')
    seal(d, 690, 330)


def sc_hao32(d):
    """095 晧第三十二（上聲）：十八户、一百四十九字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　晧第三十二（上聲）　獨用　一韻十八小韻', 13, FADE)
    data = [16, 1, 14, 3, 7, 9, 7, 11, 7, 12, 4, 11, 2, 4, 15, 14, 10, 2]
    labs = {0: '晧', 2: '老', 14: '寶', 15: '襖', 16: '考'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 122 + col * 62, 112 + row * 50
        r = 4.6 + math.sqrt(c) * 3.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 108, '晧 16、寶 15', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '老 14、襖 14', 9, FADE, anchor='lm')
    txt(d, 572, 160, '早 12、倒 11、暠 11、考 10', 9, FADE, anchor='lm')
    txt(d, 572, 190, '十八戶，一百四十九字', 9, INK, anchor='lm')
    txt(d, 572, 220, '切語下字為「老」', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '與去聲号同用界外', 9, FADE, anchor='lm')
    txt(d, 300, 322, '晧、抱、老、討、道、堖、㛮、倒、草、早、皁、暠、好、蓩、寶、襖、考、□', 8, FADE)
    txt(d, 300, 352, '十八戶；晧十六為最大，與「老」同韵', 11, INK)
    caption(d, 692, 48, '廣韻卷三　晧第三十二')
    seal(d, 690, 330)


def sc_ge33(d):
    """096 哿第三十三（上聲）：十四户、六十六字，果同用。"""
    txt(d, 300, 26, '廣韻卷三　哿第三十三（上聲）　果同用　一韻十四小韻', 13, FADE)
    data = [4, 3, 5, 3, 9, 5, 1, 9, 6, 2, 5, 4, 7, 3]
    labs = {0: '哿', 4: '爹', 5: '我', 11: '可', 13: '左'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 132 + col * 76, 108 + row * 50
        r = 8.0 + math.sqrt(c) * 3.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 11, ZHE, True)
    txt(d, 572, 108, '㰁 9、爹 9', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '砢 7、橠 6', 9, FADE, anchor='lm')
    txt(d, 572, 160, '嚲 5、我 5、㰤 5', 9, FADE, anchor='lm')
    txt(d, 572, 190, '十四戶，六十六字', 9, INK, anchor='lm')
    txt(d, 572, 220, '哿戶止四字', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '多云口語之字', 9, FADE, anchor='lm')
    txt(d, 300, 322, '哿、瑳、嚲、縒、爹、我、袉、㰁、橠、荷、㰤、可、砢、左', 8, FADE)
    txt(d, 300, 352, '十四戶；㰁、爹各九字並列最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　哿第三十三')
    seal(d, 690, 330)


def sc_guo34(d):
    """097 果第三十四（上聲）：十九户、一百六十字，哿同用。"""
    txt(d, 300, 26, '廣韻卷三　果第三十四（上聲）　哿同用　一韻十九小韻', 13, FADE)
    data = [11, 15, 12, 14, 9, 3, 2, 2, 9, 3, 2, 4, 4, 7, 2, 3, 1, 2, 1]
    labs = {0: '果', 1: '埵', 3: '墮', 4: '妥', 13: '禍'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 128 + col * 80, 104 + row * 40
        r = 5.2 + math.sqrt(c) * 3.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 108, '埵 15、墮 14', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '鎖 12、果 11', 9, FADE, anchor='lm')
    txt(d, 572, 160, '妥 9、裸 9、禍 7', 9, FADE, anchor='lm')
    txt(d, 572, 190, '十九戶，一百六十字', 9, INK, anchor='lm')
    txt(d, 572, 220, '果戶十一，居第四', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '與哿韵同用', 9, FADE, anchor='lm')
    txt(d, 300, 322, '果、埵、鎖、墮、妥、麽、坐、㛂、裸、婐、㛂、跛、叵、禍、火、顆、爸、脞、硰', 8, FADE)
    txt(d, 300, 352, '十九戶；埵十五為最大，墮十四次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　果第三十四')
    seal(d, 690, 330)


def sc_ma35(d):
    """098 馬第三十五（上聲）：三十五户、一百一十九字，獨用。"""
    txt(d, 300, 26, '廣韻卷三　馬第三十五（上聲）　獨用　一韻三十五小韻', 13, FADE)
    data = [7, 3, 5, 5, 10, 3, 3, 4, 4, 1, 1, 1, 3, 3, 1, 3, 5, 3, 1, 11, 8, 2, 3, 5, 1, 2, 5, 1, 1, 7, 1, 1, 3, 1, 1]
    labs = {0: '馬', 19: '踝', 20: '寡', 1: '者', 2: '野'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 102 + row * 31
        r = 3.4 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '踝 11、寡 8、馬 7', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '髁 7、檟 10', 9, FADE, anchor='lm')
    txt(d, 572, 160, '野 5、雅 5、捨 5、鮓 5', 9, FADE, anchor='lm')
    txt(d, 572, 190, '三十五戶，一百一十九字', 9, INK, anchor='lm')
    txt(d, 572, 220, '戶最多而字不繁', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '虛字成群：者、也、且', 9, FADE, anchor='lm')
    txt(d, 300, 322, '馬、者、野、雅、檟、啞、灺、下、寫、□、乜、且、㗿、社、跒、跁、捨、姐、把、踝、寡 ……', 8, FADE)
    txt(d, 300, 352, '三十五戶；踝十一為最大，寡八次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　馬第三十五')
    seal(d, 690, 330)

def sc_yang36(d):
    """099 養第三十六（上聲）與蕩同用：三十二户、一百五十四字。"""
    txt(d, 300, 26, '廣韻卷三　養第三十六（上聲）　與蕩同用　一韻三十二小韻', 13, FADE)
    data = [7, 11, 6, 8, 11, 5, 3, 6, 2, 3, 9, 8, 7, 5, 4, 2, 1, 8, 5, 6, 12, 4, 4, 2, 2, 2, 1, 2, 1, 4, 1, 2]
    labs = {0: '養', 1: '像', 4: '鞅', 21: '网', 10: '爽'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 102 + row * 31
        r = 3.4 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '网 12、像 11、鞅 11', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '爽 9、㒳 8、響 8、壤 8', 9, FADE, anchor='lm')
    txt(d, 572, 160, '養 7、敞 7、髣 6、磢 6', 9, FADE, anchor='lm')
    txt(d, 572, 190, '三十二戶，一百五十四字', 9, INK, anchor='lm')
    txt(d, 572, 220, '量度與雙對：兩、丈、緉', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '方向之字：上、仰、往、長', 9, FADE, anchor='lm')
    txt(d, 300, 322, '養、像、㢡、㒳、鞅、勥、仰、磢、想、掌、爽、響、敞、繦、丈、昶、獷、壤、賞、髣、网 ……', 8, FADE)
    txt(d, 300, 352, '三十二戶；网十二為最大，像與鞅各十一', 11, INK)
    caption(d, 692, 48, '廣韻卷三　養第三十六')
    seal(d, 690, 330)


def sc_dang37(d):
    """100 蕩第三十七（上聲）獨用：二十三户、一百一十七字。"""
    txt(d, 300, 26, '廣韻卷三　蕩第三十七（上聲）　獨用　一韻二十三小韻', 13, FADE)
    data = [12, 4, 2, 6, 3, 2, 6, 12, 10, 5, 7, 11, 7, 2, 7, 2, 7, 3, 1, 1, 1, 3, 3]
    labs = {0: '蕩', 7: '曭', 8: '莽'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 108 + row * 42
        r = 3.4 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '蕩 12、曭 12、莽 10', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '朗 7、慷 7、晃 7、慌 7', 9, FADE, anchor='lm')
    txt(d, 572, 160, '榜 6、沆 6、黨 5', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十三戶，一百一十七字', 9, INK, anchor='lm')
    txt(d, 572, 220, '一韻多「不明」之字', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '日無光、月不明、目無睛', 9, FADE, anchor='lm')
    txt(d, 300, 322, '蕩、崵、婸、潒、惕、璗、盪、䑗、簜、嵣、顙、磉、廣、鄺、榜、牓、螃、蒡 ……', 8, FADE)
    txt(d, 300, 352, '二十三戶；蕩與曭各十二，莽十次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　蕩第三十七')
    seal(d, 690, 330)


def sc_geng38(d):
    """101 梗第三十八（上聲）與耿靜同用：二十二户、八十六字。"""
    txt(d, 300, 26, '廣韻卷三　梗第三十八（上聲）　與耿靜同用　一韻二十二小韻', 13, FADE)
    data = [9, 9, 8, 8, 9, 2, 1, 3, 6, 3, 6, 7, 3, 1, 1, 3, 1, 1, 2, 1, 1, 1]
    labs = {0: '梗', 1: '丙', 4: '省'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 108 + row * 42
        r = 3.4 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '梗 9、丙 9、省 9', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '警 8、影 8、礦 7', 9, FADE, anchor='lm')
    txt(d, 572, 160, '憬 6、猛 6', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十二戶，八十六字', 9, INK, anchor='lm')
    txt(d, 572, 220, '户首為天干：丙', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '口語字入韻：打、冷', 9, FADE, anchor='lm')
    txt(d, 300, 322, '梗、挭、哽、郠、綆、鯁、埂、骾、丙、昞、怲、邴、炳、秉、窉、警、儆、景、境 ……', 8, FADE)
    txt(d, 300, 352, '二十二戶；梗、丙、省各九，警與影各八', 11, INK)
    caption(d, 692, 48, '廣韻卷三　梗第三十八')
    seal(d, 690, 330)


def sc_geng39(d):
    """102 耿第三十九（上聲）與靜同用：五户、十五字。"""
    txt(d, 300, 26, '廣韻卷三　耿第三十九（上聲）　與靜同用　一韻五小韻', 13, FADE)
    data = [3, 3, 4, 4, 1]
    labs = {0: '耿', 2: '幸'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 146 + i * 72, 188
        r = 7.0 + math.sqrt(c) * 4.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 108, '幸 4、耿 3、䁅 3', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '蒲幸 4、皏 1', 9, FADE, anchor='lm')
    txt(d, 572, 160, '五戶，十五字', 9, INK, anchor='lm')
    txt(d, 572, 190, '上聲最小之韻之一', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '幸：从屰从夭，免死為幸', 9, FADE, anchor='lm')
    txt(d, 572, 242, '黽與鼆同居：蛙屬與邑名', 9, FADE, anchor='lm')
    txt(d, 300, 322, '耿、芋莖、猛視、䁅、鼆、黽、幸、倖、㼬、皏 ……', 8, FADE)
    txt(d, 300, 352, '五戶；幸四為最大，耿與䁅各三', 11, INK)
    caption(d, 692, 48, '廣韻卷三　耿第三十九')
    seal(d, 690, 330)


def sc_jing40(d):
    """103 靜第四十（上聲）獨用：十六户、六十二字。"""
    txt(d, 300, 26, '廣韻卷三　靜第四十（上聲）　獨用　一韻十六小韻', 13, FADE)
    data = [11, 2, 6, 3, 2, 2, 6, 1, 5, 6, 2, 4, 2, 6, 2, 2]
    labs = {0: '靜', 12: '請', 4: '郢'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 122 + row * 54
        r = 3.4 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '靜 11、領 6、逞 6、頃 6', 9, ZHE, anchor='lm')
    txt(d, 572, 134, '省 6、餅 5、廮 4、郢 3', 9, FADE, anchor='lm')
    txt(d, 572, 160, '十六戶，六十二字', 9, INK, anchor='lm')
    txt(d, 572, 190, '一韻藏坑、獸、瘤', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '穽阱、猙、癭、痙', 9, FADE, anchor='lm')
    txt(d, 300, 322, '靜、睜、視、靖、妌、婧、穽、阱、猙、竫、整、逞、騁、裎、郢、浧、梬、痙 ……', 8, FADE)
    txt(d, 300, 352, '十六戶；靜十一為最大，四戶各六', 11, INK)
    caption(d, 692, 48, '廣韻卷三　靜第四十')
    seal(d, 690, 330)


def sc_jiong41(d):
    """104 迥第四十一（上聲）獨用：二十一户、九十七字。"""
    txt(d, 300, 26, '廣韻卷三　迥第四十一（上聲）　獨用　一韻二十一小韻', 13, FADE)
    data = [5, 8, 7, 13, 12, 12, 1, 1, 1, 5, 7, 2, 1, 6, 2, 1, 3, 3, 4, 1, 2]
    labs = {3: '頂', 4: '挺', 0: '迥'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 108 + row * 42
        r = 3.4 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '頂 13、挺 12、珽 12', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '熲 8、茗 7、婞 7', 9, FADE, anchor='lm')
    txt(d, 572, 160, '褧 6、頂户含鼎、打', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十一戶，九十七字', 9, INK, anchor='lm')
    txt(d, 572, 220, '一韻多光：熲、炯、炅', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '打又在此韻：都挺切', 9, FADE, anchor='lm')
    txt(d, 300, 322, '迥、同、炯、泂、熲、炅、茗、嫇、酩、頂、鼎、薡、靪、打、挺、艇、鋌、梃 ……', 8, FADE)
    txt(d, 300, 352, '二十一戶；頂十三為最大，挺與珽各十二', 11, INK)
    caption(d, 692, 48, '廣韻卷三　迥第四十一')
    seal(d, 690, 330)


def sc_zheng42(d):
    """105 拯第四十二（上聲）與等同用：四户、八字。"""
    txt(d, 300, 26, '廣韻卷三　拯第四十二（上聲）　與等同用　一韻四小韻', 13, FADE)
    data = [5, 1, 1, 1]
    labs = {0: '拯'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 156 + i * 66, 190
        r = 9.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 108, '拯 5、庱 1、殑 1、㱡 1', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '四戶，八字', 9, INK, anchor='lm')
    txt(d, 572, 160, '二百六韻中字最少', 9, ZHE, anchor='lm')
    txt(d, 572, 190, '注曰「無韻切」', 9, FADE, anchor='lm')
    txt(d, 572, 216, '音蒸上聲——借平聲為注', 9, FADE, anchor='lm')
    txt(d, 300, 322, '拯、抍、撜、□、氶、庱、殑、㱡', 8, FADE)
    txt(d, 300, 352, '四戶八字；拯五為最大，餘三戶各一字', 11, INK)
    caption(d, 692, 48, '廣韻卷三　拯第四十二')
    seal(d, 690, 330)


def sc_deng43(d):
    """106 等第四十三（上聲）：四户、六字。"""
    txt(d, 300, 26, '廣韻卷三　等第四十三（上聲）　一韻四小韻', 13, FADE)
    data = [1, 2, 2, 1]
    labs = {0: '等', 1: '肯'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 156 + i * 66, 190
        r = 9.0 + math.sqrt(c) * 5.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 108, '倗 2、肯 2、等 1、能 1', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '四戶，六字', 9, INK, anchor='lm')
    txt(d, 572, 160, '全書字數最少之韻', 9, ZHE, anchor='lm')
    txt(d, 572, 190, '等：齊也、類也、比也', 9, FADE, anchor='lm')
    txt(d, 572, 212, '又：輩也　多肯切', 9, FADE, anchor='lm')
    txt(d, 572, 240, '肯：說文作肎，骨間肉', 9, FADE, anchor='lm')
    txt(d, 300, 322, '等、倗、䣙、肯、肎、能', 8, FADE)
    txt(d, 300, 352, '四戶六字；凡與拯之外，別無更少者', 11, INK)
    caption(d, 692, 48, '廣韻卷三　等第四十三')
    seal(d, 690, 330)


def sc_you44(d):
    """107 有第四十四（上聲）與厚黝同用：二十八户、一百六十三字。"""
    txt(d, 300, 26, '廣韻卷三　有第四十四（上聲）　與厚黝同用　一韻二十八小韻', 13, FADE)
    data = [9, 14, 11, 3, 4, 4, 7, 6, 3, 2, 15, 8, 1, 10, 11, 6, 20, 5, 4, 3, 1, 1, 5, 3, 3, 1, 2, 1]
    labs = {0: '有', 16: '酉', 10: '婦', 1: '栁'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 100 + row * 44
        r = 3.2 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '酉 20、婦 15、栁 14', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '狃 11、舅 11、蹂 10', 9, FADE, anchor='lm')
    txt(d, 572, 160, '有 9、缶 8、久 7', 9, FADE, anchor='lm')
    txt(d, 572, 190, '二十八戶，一百六十三字', 9, INK, anchor='lm')
    txt(d, 572, 220, '一韻收二辰名：丑、酉', 9, ZHE, anchor='lm')
    txt(d, 572, 246, '有、右、友同居韻首', 9, FADE, anchor='lm')
    txt(d, 300, 322, '有、右、䳑、友、㕛、䀁、栯、䒴、栁、罶、懰、珋、嬼、瀏、綹、狃、紐、鈕 ……', 8, FADE)
    txt(d, 300, 352, '二十八戶；酉二十為最大，婦十五、栁十四次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　有第四十四')
    seal(d, 690, 330)


def sc_hou45(d):
    """108 厚第四十五（上聲）與有黝同用：十九户、一百三十九字。"""
    txt(d, 300, 26, '廣韻卷三　厚第四十五（上聲）　與有黝同用　一韻十九小韻', 13, FADE)
    data = [7, 14, 10, 8, 9, 13, 6, 2, 6, 15, 7, 5, 7, 10, 1, 9, 6, 1, 3]
    labs = {1: '母', 9: '叜', 5: '苟'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 52, 110 + row * 52
        r = 3.2 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 108, '叜 15、母 14、苟 13', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '部 10、塿 10、斗 8', 9, FADE, anchor='lm')
    txt(d, 572, 160, '厚 7、吼 7、歐 7', 9, FADE, anchor='lm')
    txt(d, 572, 190, '十九戶，一百三十九字', 9, INK, anchor='lm')
    txt(d, 572, 220, '一韻多量器與身', 9, ZHE, anchor='lm')
    txt(d, 572, 244, '斗、畝、拇、口', 9, FADE, anchor='lm')
    txt(d, 572, 268, '母：兩點象人乳形', 9, FADE, anchor='lm')
    txt(d, 300, 322, '厚、垕、後、逡、后、郈、㖃、母、牡、某、拇、胟、畝、畮、畞、莽、踇、部、培 ……', 8, FADE)
    txt(d, 300, 352, '十九戶；叜十五為最大，母十四、苟十三次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　厚第四十五')
    seal(d, 690, 330)
def sc_ji12(d):
    """130 霽第十二（去聲）與祭同用：廿三户、二百五十三字。雨止。"""
    txt(d, 300, 26, '廣韻卷四　霽第十二（去聲）　祭同用　一韻廿三小韻', 13, FADE)
    data = [8,23,10,20,29,8,6,10,12,14,10,17,2,5,13,9,3,7,5,33,1,5,3]
    labs = {0: '霽', 1: '帝', 4: '第', 19: '麗'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 112 + row * 48
        r = 3.2 + math.sqrt(c) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '帝廿三、第廿九、麗三十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿三戶，二百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '雨止也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '濟：渡也、定也、止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '帝：諦也，王天下之號', 9, FADE, anchor='lm')
    txt(d, 572, 234, '麗：美也、著也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '霽、帝、嚌、替、第、砌、細、詣、計、蒵、契、翳、謎、閉、慧、桂、嘒、媲、薜、麗、□、泥、㰥', 6, FADE)
    txt(d, 300, 352, '廿三戶二百五十三字；麗三十三為最大　祭同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　霽第十二')
    seal(d, 690, 330)




def sc_mu11(d):
    """129 暮第十一（去聲）與遇同用：十九户、百五十三字。日晚而冥。"""
    txt(d, 300, 26, '廣韻卷四　暮第十一（去聲）　與遇同用　一韻十九小韻', 13, FADE)
    data = [6,5,13,12,4,15,14,17,15,7,2,6,4,5,5,7,13,2,1]
    labs = {0: '暮', 2: '路', 5: '顧', 7: '護'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 3.2 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '路十三、護十七、顧十五', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '十九戶，百五十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '日晚也，冥也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '慕：思慕；墓：墳墓', 9, FADE, anchor='lm')
    txt(d, 572, 208, '露者，陰之液也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '顧：迴視也；雇：本音户', 9, FADE, anchor='lm')
    txt(d, 300, 322, '暮、渡、路、妒、菟、顧、誤、護、訴、祚、笯、布、汙、怖、厝、絝、捕、謼、作', 7, FADE)
    txt(d, 300, 352, '十九戶百五十三字；護十七為最大　與遇同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　暮第十一')
    seal(d, 690, 330)




def sc_yu10(d):
    """128 遇第十（去聲）與暮同用：廿六户、百四十九字。不期而会。"""
    txt(d, 300, 26, '廣韻卷四　遇第十（去聲）　暮同用　一韻廿六小韻', 13, FADE)
    data = [7,3,5,3,11,16,10,6,8,7,4,11,14,2,4,5,2,3,6,2,9,2,3,2,2,2]
    labs = {0: '遇', 4: '附', 5: '注', 12: '務'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 104 + row * 37
        r = 3.0 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '注十六、務十四、附十一', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿六戶，百四十九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '不期而會', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '寓：寄也；住：止也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '鑄：鎔鑄；霧：地氣發', 9, FADE, anchor='lm')
    txt(d, 572, 234, '付：與也；賦：斂也量也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '遇、嫗、樹、住、附、注、屨、昫、戍、裕、孺、赴、務、緅', 7, FADE)
    txt(d, 300, 332, '懼、芋、埾、捒、付、娶、註、驅、菆、䦌、尠、屢', 7, FADE)
    txt(d, 300, 360, '廿六戶百四十九字；注十六為最大　暮同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　遇第十')
    seal(d, 690, 330)




def sc_yu9(d):
    """127 御第九（去聲）獨用：廿五户、百廿字。近而使之。"""
    txt(d, 300, 26, '廣韻卷四　御第九（去聲）　獨用　一韻廿五小韻', 13, FADE)
    data = [3,9,10,6,9,4,4,2,9,3,10,4,5,1,3,2,2,3,20,1,2,2,2,3,1]
    labs = {0: '御', 2: '據', 11: '箸', 18: '豫'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 68, 106 + row * 43
        r = 3.0 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 104, '御三、據十、豫二十', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿五戶，百廿字', 9, INK, anchor='lm')
    txt(d, 572, 154, '理也、侍也、進也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '馭：使馬也；語：説也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '豫：安也、備先也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '箸：匙箸；除：去也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '御、慮、據、覰、㰦、署、恕、著、䬡、疏、飫、箸、遽', 7, FADE)
    txt(d, 300, 330, '絮、助、怚、詛、洳、豫、噓、女、楚、處、絮、屐', 7, FADE)
    txt(d, 300, 358, '廿五戶百廿字；豫二十為最大　去聲第九韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　御第九')
    seal(d, 690, 330)




def sc_wei8(d):
    """126 未第八（去聲）獨用：十六户、百卅字。辰之未，口之味。"""
    txt(d, 300, 26, '廣韻卷四　未第八（去聲）　獨用　一韻十六小韻', 13, FADE)
    data = [8,3,17,2,11,6,3,12,4,24,7,7,5,18,2,1]
    labs = {0: '未', 2: '胃', 4: '沸', 9: '狒'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 108 + row * 54
        r = 3.2 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '未八、胃十七、狒廿四', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '十六戶，百卅字', 9, INK, anchor='lm')
    txt(d, 572, 154, '辰名，太歲在未', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '味：酸鹹甘苦辛', 9, FADE, anchor='lm')
    txt(d, 572, 208, '五味飬骨筋脈氣肉竅', 9, FADE, anchor='lm')
    txt(d, 572, 234, '尉：持火熨繒，俗作熨', 9, FADE, anchor='lm')
    txt(d, 300, 322, '未、貴、胃、魏、沸、費、□、尉、諱、□、既、毅、氣、欷、䤒、衣', 7, FADE)
    txt(d, 300, 352, '十六戶百卅字；狒廿四為最大　去聲第八韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　未第八')
    seal(d, 690, 330)




def sc_zhi7(d):
    """125 志第七（去聲）與至同用：廿四户、百廿三字。心之所之，亦矢之所之。"""
    txt(d, 300, 26, '廣韻卷四　志第七（去聲）　與至同用　一韻廿四小韻', 13, FADE)
    data = [7,5,5,4,4,4,6,2,6,5,16,7,1,7,2,3,2,13,8,4,1,2,6,3]
    labs = {0: '志', 2: '寺', 10: '餌', 17: '忌'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 114 + row * 50
        r = 3.2 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '志七、餌十六、忌十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '廿四戶，百廿三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '意慕也，在心為志', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '骨鏃不翦羽謂之志', 9, FADE, anchor='lm')
    txt(d, 572, 208, '寺：官之所止，九寺', 9, FADE, anchor='lm')
    txt(d, 572, 234, '字：乳也，又愛也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '志、值、寺、蛓、笥、試、胾、吏、字、眙、餌、駛、厠、異、置、侍、事、忌、熾、意、記、憙、䰯、亟', 7, FADE)
    txt(d, 300, 352, '廿四戶百廿三字；餌十六為最大　與至同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　志第七')
    seal(d, 690, 330)




def sc_zhi6(d):
    """124 至第六（去聲）志同用：五十四户、三百廿九字。鸟飞从高下至地。"""
    txt(d, 300, 26, '廣韻卷四　至第六（去聲）　志同用　一韻五十四小韻', 13, FADE)
    data = [13,1,10,24,2,9,9,15,11,6,17,6,2,9,2,6,8,4,2,1,15,5,12,2,8,8,7,5,3,5,2,9,7,14,1,2,10,3,6,6,2,6,8,5,2,3,1,7,1,1,1,2,1,2]
    labs = {0: '至', 3: '遂', 20: '致', 33: '四'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 8, i // 8
        cx, cy = 110 + col * 47, 100 + row * 29
        r = 2.2 + math.sqrt(c) * 1.15
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 6, ZHE, True)
    txt(d, 572, 104, '至十三、遂廿四', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '五十四戶，三百廿九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '到也，鳥飛從高下', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '地：重濁為地', 9, FADE, anchor='lm')
    txt(d, 572, 208, '二與四，皆數之始', 9, FADE, anchor='lm')
    txt(d, 572, 234, '墜，落也；萃，聚也', 9, FADE, anchor='lm')
    txt(d, 300, 316, '至、位、郿、遂、醉、邃、類、祕、匱、濞、備、媿、帥、喟、豷、嗜、利、膩、屁、劓、致、棄、緻、寐、杘、冀、臮', 6, FADE)
    txt(d, 300, 332, '悸、翠、二、恣、次、懿、四、器、季、鼻、䁤、痺、萃、地、齂、肄、示、自、墜、出、遺、侐、轛、痓、屍、㿷、㽷', 6, FADE)
    txt(d, 300, 366, '五十四戶三百廿九字；遂廿四為最大　去聲第六韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　至第六')
    seal(d, 690, 330)




def sc_zhi5(d):
    """123 寘第五（去聲）至志同用：四十七户、百八十字。置·止·廢一线。"""
    txt(d, 300, 26, '廣韻卷四　寘第五（去聲）　至志同用　一韻四十七小韻', 13, FADE)
    data = [8,1,3,6,6,4,6,1,5,3,7,6,1,3,1,8,10,6,6,2,8,3,3,7,3,2,6,3,13,5,1,4,1,1,2,4,2,1,1,2,2,4,3,1,2,1,2]
    labs = {0: '寘', 16: '刺', 18: '議', 28: '翅'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 7, i // 7
        cx, cy = 118 + col * 52, 100 + row * 30
        r = 2.4 + math.sqrt(c) * 1.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 104, '寘八、刺十、翅十三', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '四十七戶，百八字', 9, INK, anchor='lm')
    txt(d, 572, 154, '止也、置也、廢也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '至・志同用，一韻百八字', 9, FADE, anchor='lm')
    txt(d, 572, 208, '刺：針刺，亦刺史', 9, FADE, anchor='lm')
    txt(d, 572, 234, '翅十三：鳥翼、短矛', 9, FADE, anchor='lm')
    txt(d, 300, 316, '寘、避、惴、詈、豉、積、賜、為、䞈、帔、賁、髲、累、寄、臂、芰、刺、易、議、譬', 6, FADE)
    txt(d, 300, 330, '漬、智、倚、縋、吹、戲、企、縊、翅、屣、觖、餧、偽、毁、恚、睡、馶、䄲、卶、䅗', 6, FADE)
    txt(d, 300, 344, '娷、瓗、諉、瞡、□、孈、㞆', 6, FADE)
    txt(d, 300, 366, '四十七戶百八十字；翅十三為最大　至志同用', 11, INK)
    caption(d, 692, 48, '廣韻卷四　寘第五')
    seal(d, 690, 330)




def sc_jiang4(d):
    """122 絳第四（去聲）獨用：九户、廿二字。赤色与晋都。"""
    txt(d, 300, 26, '廣韻卷四　絳第四（去聲）　獨用　一韻九小韻', 13, FADE)
    data = [5, 3, 1, 6, 2, 1, 1, 1, 2]
    labs = {0: '絳', 1: '巷', 3: '䡴'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 148 + col * 66, 150 + row * 90
        r = 8.0 + math.sqrt(c) * 5.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '絳五、巷三、䡴六', 9, ZHE, anchor='lm')
    txt(d, 572, 130, '九戶，廿二字', 9, INK, anchor='lm')
    txt(d, 572, 154, '赤色，亦晉之舊都', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '降：下也、歸也、落也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '巷，街巷；閧，鬬也', 9, FADE, anchor='lm')
    txt(d, 572, 234, '戇，愚也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '絳、虹、降、□、洚、巷、衖、閧、戇、䡴、憧、幢、撞、艟、□、□、漴、肨、䎫、淙、□', 7, FADE)
    txt(d, 300, 352, '九戶廿二字；䡴六為最大　去聲第四韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　絳第四')
    seal(d, 690, 330)




def sc_yong3(d):
    """121 用第三（去聲）獨用：十七户、四十字。五训一义。"""
    txt(d, 300, 26, '廣韻卷四　用第三（去聲）　獨用　一韻十七小韻', 13, FADE)
    data = [1, 4, 4, 1, 2, 2, 3, 3, 2, 2, 3, 3, 3, 3, 2, 1, 1]
    labs = {0: '用', 1: '頌', 8: '縱', 11: '重'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 118 + row * 54
        r = 5.0 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '用一、頌四、俸四', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '十七戶，四十字', 9, INK, anchor='lm')
    txt(d, 572, 154, '使・貨・通・以・庸：五訓', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '頌誦訟吅，争財為訟', 9, FADE, anchor='lm')
    txt(d, 572, 208, '雍：四山所擁', 9, FADE, anchor='lm')
    txt(d, 572, 234, '湩，乳汁；縱，緩也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '用、頌、俸、共、葑、供、雍、湩、縱、蹱、䩸、種、重、贚、恐、從、□', 7, FADE)
    txt(d, 300, 352, '十七戶四十字；頌俸各四為最大　去聲第三韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　用第三')
    seal(d, 690, 330)




def sc_song2(d):
    """120 宋第二（去聲）與用同用：五户、九字。一封之谓。"""
    txt(d, 300, 26, '廣韻卷四　宋第二（去聲）　用同用　一韻五小韻', 13, FADE)
    data = [1, 3, 2, 1, 2]
    labs = {0: '宋', 1: '綜', 2: '統'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 140 + i * 70, 190
        r = 8.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '宋一、綜三、統二', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '五戶，九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '州也，閼伯之商丘', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '微子封宋，二十餘世', 9, FADE, anchor='lm')
    txt(d, 572, 208, '姓，取微子所封為氏', 9, FADE, anchor='lm')
    txt(d, 572, 234, '統：總也紀也；綜：織縷', 9, FADE, anchor='lm')
    txt(d, 300, 322, '宋、綜、䝋、錝、統、□、雺、䃔、㗢', 8, FADE)
    txt(d, 300, 352, '五戶九字；宋戶一字為最窄　去聲第二韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　宋第二')
    seal(d, 690, 330)




def sc_song1(d):
    """119 送第一（去聲）獨用：卷四首韵，二十七户、百三字。"""
    txt(d, 300, 26, '廣韻卷四　送第一（去聲）　獨用　一韻廿七小韻', 13, FADE)
    data = [3, 2, 10, 7, 7, 6, 7, 5, 2, 16, 1, 3, 2, 3, 5, 2, 3, 1, 2, 2, 2, 5, 2, 1, 1, 1, 2]
    labs = {0: '送', 2: '貢', 9: '洞', 14: '夢'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 108 + row * 42
        r = 3.2 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '送三、貢十、洞十六', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '廿七戶，百三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '遣也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '洞：空也；慟：哀過', 9, FADE, anchor='lm')
    txt(d, 572, 208, '㝱：寐中神遊，六夢', 9, FADE, anchor='lm')
    txt(d, 572, 234, '糉：蘆葉裹米', 9, FADE, anchor='lm')
    txt(d, 300, 322, '送、鳳、貢、弄、涷、控、糉、瓮、□、洞、痛、仲、諷、焪、夢、□、□、趥、賵、□、中、哄、齈、衆、銃、㓽、烘', 7, FADE)
    txt(d, 300, 352, '廿七戶百三字；洞十六為最大　卷四首韻', 11, INK)
    caption(d, 692, 48, '廣韻卷四　送第一')
    seal(d, 690, 330)



def sc_fan55(d):
    """118 范第五十五（上聲）與豏同用：六户、十五字。上聲收卷。"""
    txt(d, 300, 26, '廣韻卷三　范第五十五（上聲）　豏同用　一韻六小韻', 13, FADE)
    data = [6, 3, 1, 2, 1, 2]
    labs = {0: '范'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 3, i // 3
        cx, cy = 160 + col * 96, 152 + row * 92
        r = 8.0 + math.sqrt(c) * 5.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '范六、鋄三，餘各一二', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '六戶，十五字', 9, INK, anchor='lm')
    txt(d, 572, 154, '姓也，亦法也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '範、笵、范：一韻三法', 9, FADE, anchor='lm')
    txt(d, 572, 208, '犯：干侵僭勝', 9, FADE, anchor='lm')
    txt(d, 572, 234, '凵：張口皃', 9, FADE, anchor='lm')
    txt(d, 300, 322, '范、範、軓、笵、犯、蜂、鋄、凵、㧄、釩', 8, FADE)
    txt(d, 300, 352, '六戶十五字；范六為最大　上聲于是收卷', 11, INK)
    caption(d, 692, 48, '廣韻卷三　范第五十五')
    seal(d, 690, 330)



def sc_kan54(d):
    """117 檻第五十四（上聲）與豏同用：七户、十九字。"""
    txt(d, 300, 26, '廣韻卷三　檻第五十四（上聲）　豏同用　一韻七小韻', 13, FADE)
    data = [10, 1, 2, 2, 1, 2, 1]
    labs = {0: '檻'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 148 + col * 88, 152 + row * 92
        r = 8.0 + math.sqrt(c) * 5.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '檻十，餘各一二', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '七戶，十九字', 9, INK, anchor='lm')
    txt(d, 572, 154, '闌也，一曰圈', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '艦：如牢', 9, FADE, anchor='lm')
    txt(d, 572, 208, '三犬吠：㺝㺖㺑', 9, FADE, anchor='lm')
    txt(d, 572, 234, '濫，泉正出', 9, FADE, anchor='lm')
    txt(d, 300, 322, '檻、艦、壏、□、㔋、濫、□、轞、㺝、撖、䫡、㨻、㺑、黤、□、醶、㺖、豃、巉', 8, FADE)
    txt(d, 300, 352, '七戶十九字；檻十為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　檻第五十四')
    seal(d, 690, 330)



def sc_xian53(d):
    """116 豏第五十三（上聲）檻范同用：十四户、四十四字。"""
    txt(d, 300, 26, '廣韻卷三　豏第五十三（上聲）　檻范同用　一韻十四小韻', 13, FADE)
    data = [8, 3, 7, 4, 3, 2, 1, 2, 2, 4, 1, 1, 3, 3]
    labs = {0: '豏', 2: '㦿', 3: '鹼'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 152 + col * 66, 130 + row * 62
        r = 6.0 + math.sqrt(c) * 3.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '豏八、㦿七、鹼四', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '十四戶，四十四字', 9, INK, anchor='lm')
    txt(d, 572, 154, '豆半生也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '醶、䤘、醦皆醋味', 9, FADE, anchor='lm')
    txt(d, 572, 208, '牖、小戶、牖傍柱', 9, FADE, anchor='lm')
    txt(d, 572, 234, '闞虎聲，欦笑也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '豏、湛、㦿、鹼、瀺、臉、斬、䑎、闞、摻、黯、喊、□、□', 8, FADE)
    txt(d, 300, 352, '十四戶四十四字；豏八為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　豏第五十三')
    seal(d, 690, 330)



def sc_yan52(d):
    """115 儼第五十二（上聲）與琰同用：三户、十二字。"""
    txt(d, 300, 26, '廣韻卷三　儼第五十二（上聲）　琰同用　一韻三小韻', 13, FADE)
    data = [7, 3, 2]
    labs = {0: '儼', 1: '欦', 2: '埯'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 176 + i * 84, 190
        r = 9.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK, width=1)
        txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '儼七、欦三、埯二', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '三戶，十二字', 9, INK, anchor='lm')
    txt(d, 572, 154, '敬也，昂頭也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '广：因巖為屋', 9, FADE, anchor='lm')
    txt(d, 572, 208, '曮：日行', 9, FADE, anchor='lm')
    txt(d, 572, 234, '埯：敢韻為坑', 9, FADE, anchor='lm')
    txt(d, 300, 322, '儼、广、掩、癡、㢂、礹、齊、曮、欦、醜、䇜、埯、翳', 8, FADE)
    txt(d, 300, 352, '三戶十二字；與黝同數', 11, INK)
    caption(d, 692, 48, '廣韻卷三　儼第五十二')
    seal(d, 690, 330)



def sc_tian51(d):
    """114 忝第五十一（上聲）與琰同用：十户、三十三字。"""
    txt(d, 300, 26, '廣韻卷三　忝第五十一（上聲）　琰同用　一韻十小韻', 13, FADE)
    data = [5, 4, 5, 6, 4, 3, 2, 1, 1, 2]
    labs = {0: '忝', 2: '點', 3: '簟'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 148 + col * 66, 150 + row * 90
        r = 8.0 + math.sqrt(c) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '簟六、忝五、點五', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '十戶，三十三字', 9, INK, anchor='lm')
    txt(d, 572, 154, '辱也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '一點之謂：點、玷', 9, FADE, anchor='lm')
    txt(d, 572, 208, '黒子、缺、斫', 9, FADE, anchor='lm')
    txt(d, 572, 234, '嗛藏食，歉不飽', 9, FADE, anchor='lm')
    txt(d, 300, 322, '忝、淰、點、簟、嗛、稴、鼸、憯、孂、□', 8, FADE)
    txt(d, 300, 352, '十戶三十三字；簟六為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　忝第五十一')
    seal(d, 690, 330)



def sc_yan50(d):
    """113 琰第五十（上聲）忝儼同用：十九户、百八字。"""
    txt(d, 300, 26, '廣韻卷三　琰第五十（上聲）　忝儼同用　一韻十九小韻', 13, FADE)
    data = [11, 13, 8, 2, 1, 2, 7, 2, 2, 8, 10, 8, 2, 17, 10, 2, 1, 1, 1]
    labs = {0: '琰', 13: '奄', 14: '漸'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 150 + col * 72, 116 + row * 50
        r = 8.0 + math.sqrt(c) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '琰十一、奄十七', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '十九戶，百八字', 9, INK, anchor='lm')
    txt(d, 572, 154, '玉名，琰圭九寸', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '一韻皆覆：掩揜弇罨', 9, FADE, anchor='lm')
    txt(d, 572, 208, '晻、渰、日没處', 9, FADE, anchor='lm')
    txt(d, 572, 234, '漸：事之端先覩', 9, FADE, anchor='lm')
    txt(d, 300, 322, '琰、歛、險、貶、颭、□、顩、儉、檢、黶、冉、陜、謟、奄、漸、憸、□、脥、剡', 8, FADE)
    txt(d, 300, 352, '十九戶百八字；奄十七為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　琰第五十')
    seal(d, 690, 330)



def sc_gan49(d):
    """112 敢第四十九（上聲）與感同用：十三户、五十二字。"""
    txt(d, 300, 26, '廣韻卷三　敢第四十九（上聲）　感同用　一韻十三小韻', 13, FADE)
    data = [7, 1, 6, 8, 6, 8, 1, 2, 1, 4, 4, 2, 2]
    labs = {0: '敢', 2: '覽', 4: '膽', 5: '噉'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 150 + col * 72, 130 + row * 60
        r = 8.0 + math.sqrt(c) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '敢七、菼八、噉八', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '十三戶，五十二字', 9, INK, anchor='lm')
    txt(d, 572, 154, '勇也，犯也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '說文作「進取也」', 9, FADE, anchor='lm')
    txt(d, 572, 208, '覽視而擥取', 9, FADE, anchor='lm')
    txt(d, 572, 234, '淡、澹、憺在其内', 9, FADE, anchor='lm')
    txt(d, 300, 322, '敢、㶒、覽、菼、膽、噉、黲、㛧、䭕、槧、喊、埯、□', 8, FADE)
    txt(d, 300, 352, '十三戶五十二字；菼、噉各八為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　敢第四十九')
    seal(d, 690, 330)



def sc_gan48(d):
    """111 感第四十八（上聲）敢同用：十五户、百十八字。"""
    txt(d, 300, 26, '廣韻卷三　感第四十八（上聲）　敢同用　一韻十五小韻', 13, FADE)
    data = [11, 16, 9, 6, 5, 4, 8, 3, 3, 8, 10, 16, 8, 10, 1]
    labs = {0: '感', 1: '禫', 11: '頷'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 150 + col * 72, 130 + row * 60
        r = 8.0 + math.sqrt(c) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 104, '感十一、禫十六', 10, ZHE, anchor='lm')
    txt(d, 572, 130, '頷十六，十五戶', 9, INK, anchor='lm')
    txt(d, 572, 154, '動也', 9, ZHE, anchor='lm')
    txt(d, 572, 182, '撼、㧲、撍皆動也', 9, FADE, anchor='lm')
    txt(d, 572, 208, '坎、窞、埳、臽皆陷', 9, FADE, anchor='lm')
    txt(d, 572, 234, '一韻五黑：黮黭黤', 9, FADE, anchor='lm')
    txt(d, 572, 260, '黲、黕', 9, FADE, anchor='lm')
    txt(d, 300, 322, '感、禫、晻、腩、襑、歜、慘、顉、□、糂、坎、頷、壈、黕、䫲', 8, FADE)
    txt(d, 300, 352, '十五戶百十八字；禫、頷各十六，為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　感第四十八')
    seal(d, 690, 330)



def sc_you47(d):
    """110 寑第四十七（上聲）獨用：二十八户、九十六字。"""
    txt(d, 300, 26, '廣韻卷三　寑第四十七（上聲）　獨用　一韻廿八小韻', 13, FADE)
    data = [9, 6, 1, 8, 2, 3, 4, 14, 3, 14, 2, 2, 1, 3, 1, 4, 1, 1, 2, 3, 1, 3, 1, 2, 1, 2, 1, 1]
    labs = {0: '寑', 7: '荏', 9: '沈'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 108 + row * 42
        r = 8.0 + math.sqrt(c) * 5.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 106, '寑九、荏十四、沈十四', 10, ZHE, anchor='lm')
    txt(d, 572, 132, '二十八戶，九十六字', 9, INK, anchor='lm')
    txt(d, 572, 158, '室也，臥也', 9, ZHE, anchor='lm')
    txt(d, 572, 188, '枕、袵、䇮皆席也', 9, FADE, anchor='lm')
    txt(d, 572, 214, '飪、餁、䭃皆熟食', 9, FADE, anchor='lm')
    txt(d, 572, 240, '錦从金帛，其價如金', 9, FADE, anchor='lm')
    txt(d, 300, 322, '寑、朕、坅、廩、罧、踸、䤐、荏、枕、沈、葚、甚、瀋、墋、拰、噤、錦、蕈', 8, FADE)
    txt(d, 300, 352, '二十八戶九十六字；荏、沈各十四，為最大', 11, INK)
    caption(d, 692, 48, '廣韻卷三　寑第四十七')
    seal(d, 690, 330)



def sc_you46(d):
    """109 黝第四十六（上聲）獨用：三户、十二字。"""
    txt(d, 300, 26, '廣韻卷三　黝第四十六（上聲）　獨用　一韻三小韻', 13, FADE)
    data = [7, 4, 1]
    labs = {0: '黝', 1: '糾'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 176 + i * 84, 190
        r = 9.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 108, '黝 7、糾 4、蟉 1', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '三戶，十二字', 9, INK, anchor='lm')
    txt(d, 572, 160, '一韻皆暗處之物', 9, ZHE, anchor='lm')
    txt(d, 572, 190, '蚴蟉、泑、眑、怮', 9, FADE, anchor='lm')
    txt(d, 572, 216, '黝又音於夷切', 9, FADE, anchor='lm')
    txt(d, 300, 322, '黝、怮、䬀、蚴、泑、眑、愁、糾、赳、朻、□、蟉', 8, FADE)
    txt(d, 300, 352, '三戶十二字；黝七為最大，糾四次之', 11, INK)
    caption(d, 692, 48, '廣韻卷三　黝第四十六')
    seal(d, 690, 330)


def sc_ji13(d):
    """131 祭第十三（去聲）祭同用：三十七户、二百五十五字。"""
    txt(d, 300, 26, '廣韻卷四　祭第十三（去聲）　與霽同用　一韻三十七小韻', 13, FADE)
    data = [7,4,13,6,2,1,12,6,11,9,5,4,9,4,6,1,3,8,18,13,29,5,8,7,25,6,3,8,1,1,1,12,1,1,3,1,1]
    labs = {0: '祭', 2: '衛', 18: '制', 20: '曳', 24: '例', 22: '藝'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 96 + row * 30
        r = 2.4 + math.sqrt(c) * 1.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '祭七　曳廿九　例廿五', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '制十八　衛十三　逝十三', 9, INK, anchor='lm')
    txt(d, 572, 152, '三十七戶，二百五十五字', 9, INK, anchor='lm')
    txt(d, 572, 180, '享也　祀也　薦也', 9, FADE, anchor='lm')
    txt(d, 572, 204, '至也　察也', 9, ZHE, anchor='lm')
    txt(d, 572, 232, '際：邊也　畔也　會也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '祭、歲、衛、芮、贅、毳、鋭、綴、税、弊、篲、蔽、劌、袂、掣、制、逝、曳、藝、滯、例、憩、世、猘、跇、蕝', 8, FADE)
    txt(d, 300, 352, '三十七戶二百五十五字；曳廿九為最大，例廿五、制十八次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　祭第十三')
    seal(d, 690, 330)


def sc_tai14(d):
    """132 泰第十四（去聲）獨用：廿八户。"""
    txt(d, 300, 26, '廣韻卷四　泰第十四（去聲）　獨用　一韻三十一小韻', 13, FADE)
    data = [4,3,3,10,5,8,4,7,14,5,5,5,18,3,6,1,5,1,1,7,2,3,3,3,9,3,14,5,5,3,1]
    labs = {0: '泰', 1: '蓋', 5: '大', 8: '貝', 12: '儈', 25: '蔡', 26: '賴'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 126 + col * 60, 96 + row * 36
        r = 2.4 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '儈十八　貝十四　賴十四', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '藹十　磕九　大八　帶七', 9, INK, anchor='lm')
    txt(d, 572, 152, '三十一戶，一百六十六字', 9, INK, anchor='lm')
    txt(d, 572, 180, '大也　通也　古作太', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '天地交而萬物通', 9, FADE, anchor='lm')
    txt(d, 572, 232, '貝：古者貨貝而寳龜', 9, FADE, anchor='lm')
    txt(d, 300, 322, '泰、忲、太、蓋、匃、艾、藹、柰、大、害、帶、貝、霈、㑹、兌、儈、最、噦、酹、外、祋、懀、蕞、旆、磕、蔡、賴、餀、娧、眛', 8, FADE)
    txt(d, 300, 352, '三十一戶一百六十六字；儈十八為最大，貝十四、賴十四次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　泰第十四')
    seal(d, 690, 330)


def sc_gua15(d):
    """133 卦第十五（去聲）怪夬同用：十九户、六十六字。"""
    txt(d, 300, 26, '廣韻卷四　卦第十五（去聲）　怪夬同用　一韻十九小韻', 13, FADE)
    data = [6,6,7,2,1,9,7,1,1,1,4,2,7,1,2,5,1,1,2]
    labs = {0: '卦', 5: '畫', 2: '隘', 12: '派', 10: '粺'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 2.4 + math.sqrt(c) * 1.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '畫九　隘七　差七　派七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '卦六　懈六　曬五', 9, INK, anchor='lm')
    txt(d, 572, 152, '十九戶，六十六字', 9, INK, anchor='lm')
    txt(d, 572, 180, '易疏云：挂也', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '懸挂萬象於其上', 9, FADE, anchor='lm')
    txt(d, 572, 232, '釋名：畫，挂也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '卦、挂、詿、罣、懈、解、繲、廨、隘、阸、邂、賣、畫、絓、澅、繣、差、瘥、睚、眦、庍、粺、稗、派、債、曬、洒、諣、㠔', 8, FADE)
    txt(d, 300, 352, '十九戶六十六字；畫九為最大，隘七、差七、派七次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　卦第十五')
    seal(d, 690, 330)


def sc_guai16(d):
    """134 怪第十六（去聲）與卦同用：十九户、一百六字。"""
    txt(d, 300, 26, '廣韻卷四　怪第十六（去聲）　與卦同用　一韻十九小韻', 13, FADE)
    data = [8,2,3,23,1,9,11,4,9,3,2,3,3,8,3,5,4,4,1]
    labs = {0: '怪', 3: '誡', 6: '械', 8: '蒯', 9: '拜', 13: '憊'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 2.4 + math.sqrt(c) * 1.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '誡廿三　械十一', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '譮九　蒯九　怪八　憊八', 9, INK, anchor='lm')
    txt(d, 572, 152, '十九戶，一百六字', 9, INK, anchor='lm')
    txt(d, 572, 180, '怪異也　古壊切', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '界：境也　垂也', 9, FADE, anchor='lm')
    txt(d, 572, 232, '戒：防患曰戒', 9, FADE, anchor='lm')
    txt(d, 300, 322, '怪、恠、壊、噫、呃、瘵、祭、誡、戒、界、介、屆、疥、玠、芥、褹、譮、械、薤、齘、瀣、蒯、喟、簣、拜、湃、壞、聵、憊、䀛、鎩、殺、烗、劾', 8, FADE)
    txt(d, 300, 352, '十九戶一百六字；誡廿三為最大，械十一次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　怪第十六')
    seal(d, 690, 330)


def sc_kuai17(d):
    """135 夬第十七（去聲）與卦怪同用：十八户、四十三字。"""
    txt(d, 300, 26, '廣韻卷四　夬第十七（去聲）　與卦怪同用　一韻十八小韻', 13, FADE)
    data = [3,5,4,1,4,3,4,2,2,5,1,1,2,1,1,1,2,1]
    labs = {0: '夬', 1: '快', 2: '邁', 4: '敗', 9: '喝', 16: '寨'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 2.4 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '快五　喝五　邁四', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '敗四　嘬四　夬三', 9, INK, anchor='lm')
    txt(d, 572, 152, '十八戶，四十三字', 9, INK, anchor='lm')
    txt(d, 572, 180, '决也　亦卦名', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '自破曰敗', 9, FADE, anchor='lm')
    txt(d, 572, 228, '破他曰敗', 9, FADE, anchor='lm')
    txt(d, 300, 322, '夬、獪、䈛、快、噲、駃、璯、邁、勱、佅、話、敗、䢙、唄、䵳、嘬、犗、蠆、喝、餲、嗄、欬、咶、啐、寨、砦', 8, FADE)
    txt(d, 300, 352, '十八戶四十三字；快五、喝五為最大，邁四、敗四次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　夬第十七')
    seal(d, 690, 330)


def sc_dui18(d):
    """136 隊第十八（去聲）代同用：十九户、一百廿三字。"""
    txt(d, 300, 26, '廣韻卷四　隊第十八（去聲）　代同用　一韻十九小韻', 13, FADE)
    data = [12,12,10,4,11,6,5,7,3,5,10,10,3,5,1,14,3,1,1]
    labs = {0: '隊', 1: '佩', 2: '妹', 4: '誨', 11: '潰', 15: '纇'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 2.4 + math.sqrt(c) * 1.9
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '纇十四　隊十二　佩十二', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '誨十一　憒十　潰十　妹十', 9, INK, anchor='lm')
    txt(d, 572, 152, '十九戶，一百廿三字', 9, INK, anchor='lm')
    txt(d, 572, 180, '羣隊　徒對切', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '䃍：物墜也', 9, FADE, anchor='lm')
    txt(d, 572, 228, '背：脊背／弃背', 9, FADE, anchor='lm')
    txt(d, 300, 322, '隊、䨴、薱、憝、鐓、錞、䃍、佩、珮、鄁、偝、誖、背、妹、昧、每、瑁、黴、配、朏、妃、誨、悔、晦、靧、對、碓、倅、淬、焠、晬、祽、綷、憒、刏、潰、繢、闠、塊、凷、碎、誶、内、纇、耒、酹、礧、磑、蚚', 8, FADE)
    txt(d, 300, 352, '十九戶一百廿三字；纇十四為最大，隊十二、佩十二次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　隊第十八')
    seal(d, 690, 330)


def sc_dai19(d):
    """137 代第十九（去聲）與隊同用：十六户、九十字。"""
    txt(d, 300, 26, '廣韻卷四　代第十九（去聲）　與隊同用　一韻十六小韻', 13, FADE)
    data = [13,6,2,4,4,6,6,7,9,3,7,1,9,5,7,1]
    labs = {0: '代', 1: '載', 4: '貸', 6: '慨', 8: '愛', 12: '賚'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 4, i // 4
        cx, cy = 150 + col * 74, 104 + row * 42
        r = 2.4 + math.sqrt(c) * 2.1
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '代十三　愛九　賚九', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '礙七　耐七　載七', 9, INK, anchor='lm')
    txt(d, 572, 152, '十六戶，九十字', 9, INK, anchor='lm')
    txt(d, 572, 180, '更代　年代　徒耐切', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '賽：報也', 9, FADE, anchor='lm')
    txt(d, 572, 228, '載：年也／運也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '代、岱、黛、逮、埭、帒、袋、瑇、靆、載、再、縡、賽、簺、䆀、貸、儓、態、溉、㮣、慨、愾、鎧、礙、閡、愛、曖、僾、靉、璦、瀣、耐、鼐、能、戴、賚、萊、睞、菜、載、裁', 8, FADE)
    txt(d, 300, 352, '十六戶九十字；代十三為最大，愛九、賚九次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　代第十九')
    seal(d, 690, 330)


def sc_fei20(d):
    """138 廢第二十（去聲）獨用：七户、卅八字。"""
    txt(d, 300, 26, '廣韻卷四　廢第二十（去聲）　獨用　一韻七小韻', 13, FADE)
    data = [9,4,6,4,6,1,8]
    labs = {0: '廢', 2: '穢', 6: '刈'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 116 + i * 52, 190
        r = 4.0 + math.sqrt(c) * 3.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '廢九　刈八　穢六　喙六', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '肺四　吠四　牛觸人一', 9, INK, anchor='lm')
    txt(d, 572, 152, '七戶，卅八字', 9, INK, anchor='lm')
    txt(d, 572, 180, '止也　大也　方胏切', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '砩：以石遏水', 9, FADE, anchor='lm')
    txt(d, 572, 228, '祓：除惡祭也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '廢、癈、橃、祓、䉬、䚨、砩、肺、杮、㤄、穢、薉、濊、饖、䮹、吠、茷、鼣、喙、餯、顪、刈、乂、㲼、鴱、艾', 8, FADE)
    txt(d, 300, 352, '七戶卅八字；廢九為最大，刈八、穢六、喙六次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　廢第二十')
    seal(d, 690, 330)


def sc_zhen21(d):
    """139 震第二十一（去聲）稕同用：廿二户。"""
    txt(d, 300, 26, '廣韻卷四　震第二十一（去聲）　稕同用　一韻廿二小韻', 13, FADE)
    data = [11,11,11,11,28,7,5,3,3,3,6,3,10,3,3,11,7,4,2,3,4,1]
    labs = {0: '震', 4: '遴', 12: '晉', 15: '僅', 17: '印'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 100 + row * 40
        r = 2.2 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '遴廿八　震十一　信十一', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '刃十一　胤十一　僅十一', 9, INK, anchor='lm')
    txt(d, 572, 152, '廿二戶，百六十三字', 9, INK, anchor='lm')
    txt(d, 572, 180, '雷震也　又動也懼也', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '起也　威也', 9, FADE, anchor='lm')
    txt(d, 572, 228, '粦：鬼火', 9, FADE, anchor='lm')
    txt(d, 96, 312, '震、振、賑、娠、侲、信、訊、刃、認、仞、軔、胤、酳、遴、吝、磷、粦、儐、擯、殯', 8, FADE, anchor='lm')
    txt(d, 96, 330, '鬢、敶、陣、慎、蜃、晉、鎮、僅、覲、瑾、饉、櫬、襯、印、疢、親、螼', 8, FADE, anchor='lm')
    txt(d, 300, 352, '廿二戶百六十三字；遴廿八為最大，震·信·刃·胤·僅各十一', 11, INK)
    caption(d, 692, 48, '廣韻卷四　震第二十一')
    seal(d, 690, 330)


def sc_zhun22(d):
    """140 稕第二十二（去聲）震同用：七户。"""
    txt(d, 300, 26, '廣韻卷四　稕第二十二（去聲）　與震同用　一韻七小韻', 13, FADE)
    data = [6,13,4,12,8,3,2]
    labs = {0: '稕', 1: '峻', 3: '儁', 4: '舜'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 116 + i * 52, 190
        r = 3.6 + math.sqrt(c) * 3.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 10, ZHE, True)
    txt(d, 572, 100, '峻十三　儁十二　舜八', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '稕六　殉四　閏三　順二', 9, INK, anchor='lm')
    txt(d, 572, 152, '七戶，四十八字', 9, INK, anchor='lm')
    txt(d, 572, 180, '稕：束稗也', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '訰訰：亂也', 9, FADE, anchor='lm')
    txt(d, 572, 228, '舜：蔓地連華', 9, FADE, anchor='lm')
    txt(d, 300, 322, '稕、諄、訰、峻、濬、浚、陖、埈、迅、鵕、奞、晙、迿、殉、徇、侚、儁、俊、餕、畯、駿、寯、焌、舜、蕣、瞬、瞚、眴、鬊、閏、潤、順、揗', 8, FADE)
    txt(d, 300, 352, '七戶四十八字；峻十三為最大，儁十二次之', 11, INK)
    caption(d, 692, 48, '廣韻卷四　稕第二十二')
    seal(d, 690, 330)


def sc_wen23(d):
    """141 問第二十三（去聲）獨用：九户。"""
    txt(d, 300, 26, '廣韻卷四　問第二十三（去聲）　獨用　一韻九小韻', 13, FADE)
    data = [11,16,5,4,8,4,5,1,4]
    labs = {0: '問', 1: '運', 4: '糞', 7: '郡'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 140 + row * 60
        r = 2.4 + math.sqrt(c) * 2.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '運十六　問十一　糞八', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '訓五　捃五　湓四　醖四', 9, INK, anchor='lm')
    txt(d, 572, 148, '郡一　分四（底本五）', 9, INK, anchor='lm')
    txt(d, 572, 176, '九戶，七十六字', 9, INK, anchor='lm')
    txt(d, 572, 202, '璺：器破而未離', 9, ZHE, anchor='lm')
    txt(d, 572, 226, '東西為廣，南北為運', 9, FADE, anchor='lm')
    txt(d, 300, 322, '問、璺、絻、汶、紊、聞、莬、脕、抆、鼤、娩、運、暈、餫、䩵、韗、鄆、貟、䲰、忶、鶤、韻、䚋、緷、訓、爋、臐、薫、鐼、湓、忿、魵、瀵、糞、拚、僨、奮、㱵、醖、愠、緼、蕰、捃、皸、䝍、郡、分、㿎、秎、坋', 8, FADE)
    txt(d, 300, 352, '九戶七十六字；運十六為最大，問十一次之，郡戶一字而制度最長', 11, INK)
    caption(d, 692, 48, '廣韻卷四　問第二十三')
    seal(d, 690, 330)


def sc_xin24(d):
    """142 焮第二十四（去聲）獨用：五户。"""
    txt(d, 300, 26, '廣韻卷四　焮第二十四（去聲）　獨用　一韻五小韻', 13, FADE)
    data = [6,5,1,8,1]
    labs = {0: '焮', 1: '靳', 4: '垽'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 140 + i * 70, 190
        r = 4.0 + math.sqrt(c) * 3.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 10, ZHE, True)
    txt(d, 572, 100, '㒚八　焮六　靳五', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '近一　垽一', 9, INK, anchor='lm')
    txt(d, 572, 152, '五戶，廿一字', 9, INK, anchor='lm')
    txt(d, 572, 180, '焮：火氣', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '脪：瘡肉反出', 9, FADE, anchor='lm')
    txt(d, 572, 228, '垽：澱謂之垽', 9, FADE, anchor='lm')
    txt(d, 300, 322, '焮、炘、㾙、庍、脪、靳、斤、㧆、㨷、劤、近、㒚、懚、隱、檼、㥯、㶏、㡥、垽', 8, FADE)
    txt(d, 300, 352, '五戶廿一字；最少之一韻，而火氣与顗瘡同居', 11, INK)
    caption(d, 692, 48, '廣韻卷四　焮第二十四')
    seal(d, 690, 330)


def sc_yuan25(d):
    """143 願第二十五（去聲）慁恨同用：十七户。"""
    txt(d, 300, 26, '廣韻卷四　願第二十五（去聲）　慁恨同用　一韻十七小韻', 13, FADE)
    data = [4,2,2,6,18,6,10,2,10,4,4,2,1,1,2,1,2]
    labs = {0: '願', 1: '怨', 4: '万', 8: '堰', 11: '健'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 100 + row * 44
        r = 2.2 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 96, '万十八　堰十　嬔十', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '劵六　飯六　願四　獻四', 9, INK, anchor='lm')
    txt(d, 572, 144, '楥四　怨二　販二　建二', 9, INK, anchor='lm')
    txt(d, 572, 168, '健二　逺一　圈一', 9, INK, anchor='lm')
    txt(d, 572, 194, '十七戶，七十七字', 9, INK, anchor='lm')
    txt(d, 572, 220, '願：欲也念也思也', 9, ZHE, anchor='lm')
    txt(d, 572, 244, '説文云：大頭也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '願、怨、販、劵、万、飯、嬔、建、堰、獻、楥、健、逺、圈、㪻、鬳、韗、綣、蔓、曼、鰻、獌、建木、建公', 8, FADE)
    txt(d, 300, 352, '十七戶七十七字；万十八為最大，堰·嬔各十，而願与怨只隔一户', 11, INK)
    caption(d, 692, 46, '廣韻卷四　願第二十五')
    seal(d, 690, 330)


def sc_hun26(d):
    """144 慁第二十六（去聲）與願恨同用：十八户。"""
    txt(d, 300, 26, '廣韻卷四　慁第二十六（去聲）　與願恨同用　一韻十八小韻', 13, FADE)
    data = [4,3,6,4,4,2,2,5,7,3,5,2,2,2,3,1,1,3]
    labs = {0: '慁', 2: '巽', 11: '寸', 8: '睔'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 100 + row * 44
        r = 2.2 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 96, '睔七　巽六　鐏五　鈍五', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '慁四　困四　嫰四　噴三', 9, INK, anchor='lm')
    txt(d, 572, 144, '論三　焌三　頓三', 9, INK, anchor='lm')
    txt(d, 572, 168, '十八戶，五十九字', 9, INK, anchor='lm')
    txt(d, 572, 194, '慁：悶亂也，又辱也', 9, ZHE, anchor='lm')
    txt(d, 572, 218, '溷：濁也　圂：厠也', 9, FADE, anchor='lm')
    txt(d, 572, 242, '寸：十粟為分', 9, FADE, anchor='lm')
    txt(d, 300, 322, '慁、溷、俒、圂、頓、扽、敦、巽、顨、潠、遜、愻、困、涃、嫰、腝、抐、揾、䭡、悶、懣、鐏、臶、栫、鱒、睔、睴、琯、璭、㴫、謴、噴、歕、湓、鈍、遁、遯、鶨、寸、䍎、坌、顐、諢、論、溣、碖、奔、惛、焌、捘', 8, FADE)
    txt(d, 300, 352, '十八戶五十九字；睔七為最大，巽六次之，而寸戶講度量衡之源', 11, INK)
    caption(d, 692, 46, '廣韻卷四　慁第二十六')
    seal(d, 690, 330)


def sc_hen27(d):
    """145 恨第二十七（去聲）與願慁同用：四户七字。"""
    txt(d, 300, 26, '廣韻卷四　恨第二十七（去聲）　與願慁同用　一韻四小韻', 13, FADE)
    data = [1,4,1,1]
    labs = {0: '恨', 1: '艮', 2: '䭓', 3: '䭡'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 170 + i * 78, 190
        r = 5.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        txt(d, cx, cy + 1, labs[i], 10, ZHE, True)
    txt(d, 572, 100, '艮四　恨一　䭓一　䭡一', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '四戶，七字', 10, INK, anchor='lm')
    txt(d, 572, 154, '全書最小之韻', 9, FADE, anchor='lm')
    txt(d, 572, 180, '恨：怨也', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '艮：止也，説文限也', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '䭓·䭡：飽也（連語）', 9, FADE, anchor='lm')
    txt(d, 300, 322, '恨　艮　茛　珢　詪　䭓　䭡', 9, FADE)
    txt(d, 300, 352, '四戶七字：恨一字、艮四字（茛草名·珢石次玉·詪語也）、䭓·䭡各一字', 11, INK)
    caption(d, 692, 48, '廣韻卷四　恨第二十七')
    seal(d, 690, 330)


def sc_han28(d):
    """146 翰第二十八（去聲）換同用：十五户。"""
    txt(d, 300, 26, '廣韻卷四　翰第二十八（去聲）　換同用　一韻十五小韻', 13, FADE)
    data = [25,6,7,8,6,11,9,6,9,7,6,6,6,11,5]
    labs = {0: '翰', 5: '旰', 6: '岸', 8: '漢', 13: '賛'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 110 + row * 70
        r = 2.4 + math.sqrt(c) * 1.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 96, '翰廿五　旰十一　賛十一', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '岸九　漢九　旦八', 9, INK, anchor='lm')
    txt(d, 572, 144, '按七　爛七', 9, INK, anchor='lm')
    txt(d, 572, 168, '十五戶，百廿八字', 9, INK, anchor='lm')
    txt(d, 572, 194, '翰：鳥羽也　天雞赤羽', 9, ZHE, anchor='lm')
    txt(d, 572, 218, '倝：日始出，光倝倝', 9, ZHE, anchor='lm')
    txt(d, 572, 242, '凡从干者，皆支与擋', 9, FADE, anchor='lm')
    txt(d, 300, 322, '翰、捍、扞、鼾、螒、垾、豻、釬、汗、悍、瀚、閈、駻、雗、馯、䮧、䏷、忓、㢨、矸、㲦、㪋、炭、歎、湠、㛶、按、案、晏、荌、旦、疸、鴠、觛、狚、笪、憚、彈、但、旰、榦、倝、幹、盰、骭、岸、犴、頇、喭、侃、衎、漢、暵、熯、䍐、厂、爛、瀾、攤、難、粲、燦、璨、賛、饡、襸、散', 8, FADE)
    txt(d, 300, 352, '十五戶百廿八字；翰廿五為最大，旰·賛各十一，岸·漢各九', 11, INK)
    caption(d, 692, 46, '廣韻卷四　翰第二十八')
    seal(d, 690, 330)


def sc_huan29(d):
    """147 換第二十九（去聲）與翰同用：十九户。"""
    txt(d, 300, 26, '廣韻卷四　換第二十九（去聲）　與翰同用　一韻十九小韻', 13, FADE)
    data = [9,2,6,28,5,5,3,4,6,4,8,4,10,7,8,4,5,1,2]
    labs = {0: '換', 3: '貫', 7: '亂', 11: '算', 12: '縵'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 100 + row * 42
        r = 2.0 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 96, '貫廿八　縵十　換九', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '喚八　判八　半七', 9, INK, anchor='lm')
    txt(d, 572, 144, '惋六　鍛六　竄五　玩五', 9, INK, anchor='lm')
    txt(d, 572, 168, '偄五　亂四　彖四', 9, INK, anchor='lm')
    txt(d, 572, 192, '十九戶，百廿一字', 9, INK, anchor='lm')
    txt(d, 572, 218, '換：易也', 9, ZHE, anchor='lm')
    txt(d, 572, 242, '亂：理也——反訓', 9, ZHE, anchor='lm')
    txt(d, 300, 322, '換、逭、肒、垸、漶、䀓、䂎、鑚、惋、腕、捥、睕、琬、貫、矔、祼、館、瓘、鑵、痯、灌、雚、鸛、樌、鏆、㷄、懽、錧、爟、遦、冠、觀、涫、悹、悺、盥、棺、毌、婠、䘾、竄、鑹、爨、殩、玩、翫、妧、忨、段、毈、椴、亂、灓、鍛、腶、碫、斷、瑖、踹、彖、褖、貒、湪', 8, FADE)
    txt(d, 300, 352, '十九戶百廿一字；貫廿八為最大，縵十、換九，半·判·叛·畔四戶皆言分', 11, INK)
    caption(d, 692, 46, '廣韻卷四　換第二十九')
    seal(d, 690, 330)


def sc_jian30(d):
    """148 諫第三十（去聲）襇同用：十七户。"""
    txt(d, 300, 26, '廣韻卷四　諫第三十（去聲）　襇同用　一韻十七小韻', 13, FADE)
    data = [3,6,5,7,2,5,3,9,6,2,1,1,5,1,1,3,2]
    labs = {0: '諫', 1: '鴈', 7: '患', 4: '慢'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 100 + row * 44
        r = 2.2 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 96, '患九　訕七　鴈六　慣六', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '晏五　慢五　輚五　諫三', 9, INK, anchor='lm')
    txt(d, 572, 144, '綰三　鏟三', 9, INK, anchor='lm')
    txt(d, 572, 168, '十七戶，六十二字', 9, INK, anchor='lm')
    txt(d, 572, 194, '諫：直言以悟人', 9, ZHE, anchor='lm')
    txt(d, 572, 218, '鴈：贄用鴈，取其隨時', 9, ZHE, anchor='lm')
    txt(d, 572, 242, '奻：訟也——二女', 9, FADE, anchor='lm')
    txt(d, 300, 322, '諫、澗、鐧、鴈、雁、贗、晏、騴、鴳、訕、汕、疝、栅、骭、慢、嫚、謾、綰、患、擐、宦、轘、豢、䍺、慣、丱、串、倌、㝈、篡、薍、輚、棧、虥、襻、奻、鏟、羼', 8, FADE)
    txt(d, 300, 352, '十七戶六十二字；患九為最大，訕七、鴈六、慣六，而諫只三字', 11, INK)
    caption(d, 692, 46, '廣韻卷四　諫第三十')
    seal(d, 690, 330)


def sc_jian31(d):
    """149 襇第三十一（去聲）與諫同用：九户。"""
    txt(d, 300, 26, '廣韻卷四　襇第三十一（去聲）　與諫同用　一韻九小韻', 13, FADE)
    data = [6,3,5,2,1,1,3,1,1]
    labs = {0: '襇', 2: '瓣', 6: '袒'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 140 + row * 70
        r = 3.4 + math.sqrt(c) * 3.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '襇六　瓣五　莧三　袒三', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '盼二　幻一　蔄一　扮一', 9, INK, anchor='lm')
    txt(d, 572, 148, '九戶，廿三字', 9, INK, anchor='lm')
    txt(d, 572, 176, '襇：裙也', 9, ZHE, anchor='lm')
    txt(d, 572, 200, '袒：衣縫解', 9, ZHE, anchor='lm')
    txt(d, 572, 224, '釆：象獸指爪分別', 9, FADE, anchor='lm')
    txt(d, 300, 322, '襇、間、覸、莧、藖、粯、瓣、辨、辦、釆、盼、幻、蔄、袒、綻、䋎、扮、鰥', 8, FADE)
    txt(d, 300, 352, '九戶廿三字；襇六為最大，瓣五、莧三、袒三，另四戶各一字', 11, INK)
    caption(d, 692, 46, '廣韻卷四　襇第三十一')
    seal(d, 690, 330)


def sc_xian32(d):
    """150 霰第三十二（去聲）線同用：廿一户。"""
    txt(d, 300, 26, '廣韻卷四　霰第三十二（去聲）　線同用　一韻廿一小韻', 13, FADE)
    data = [9,13,8,15,11,18,4,15,2,4,8,4,6,13,2,8,3,7,4,3,1]
    labs = {0: '霰', 3: '縣', 5: '電', 7: '練', 13: '宴'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 130 + col * 66, 96 + row * 40
        r = 2.0 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 96, '電十八　縣十五　練十五', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '蒨十三　宴十三　睊十一', 9, INK, anchor='lm')
    txt(d, 572, 144, '霰九　絢八　俔八　麪八', 9, INK, anchor='lm')
    txt(d, 572, 168, '廿一戶，百五十八字', 9, INK, anchor='lm')
    txt(d, 572, 194, '霰：冰雪相搏如星而散', 9, ZHE, anchor='lm')
    txt(d, 572, 218, '縣：縣懸也，懸於郡也', 9, ZHE, anchor='lm')
    txt(d, 300, 322, '霰、䨘、㪇、先、汛、軐、蒨、茜、輤、綪、倩、芊、䛹、棈、䍎、䑶、篟、絢、夐、眴、駽、㧦、讂、縣、寰、袨、眩、炫、衒、贙、姰、玹、睊、瓹、罥、懁、獧、狷、電、殿、奠、澱、淀、甸、佃、鈿、闐、填、窴、壂、瑱、顛、滇、睼、練、浰、鍊、揀、楝、鰊、僆、萰、湅、㪝、見、鋻', 8, FADE)
    txt(d, 300, 352, '廿一戶百五十八字；電十八為最大，縣·練各十五，蒨·宴各十三', 11, INK)
    caption(d, 692, 46, '廣韻卷四　霰第三十二')
    seal(d, 690, 330)


def sc_xian33(d):
    """151 線第三十三（去聲）與霰同用：四十二户。"""
    txt(d, 300, 26, '廣韻卷四　線第三十三（去聲）　與霰同用　一韻四十二小韻', 13, FADE)
    data = [4,2,12,6,5,5,5,2,4,4,3,1,9,1,6,3,15,5,4,2,1,2,3,15,9,8,9,1,2,3,2,2,2,2,3,8,1,2,2,3,1,1]
    labs = {0: '線', 2: '繕', 16: '眷', 23: '卞', 34: '傳', 35: '衍'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 96 + row * 30
        r = 1.6 + math.sqrt(c) * 1.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 8, ZHE, True)
    txt(d, 572, 92, '眷十五　卞十五　繕十二', 9, ZHE, anchor='lm')
    txt(d, 572, 114, '箭九　㳬九　籑九　選八', 9, INK, anchor='lm')
    txt(d, 572, 136, '衍八　彦六　扇六', 9, INK, anchor='lm')
    txt(d, 572, 158, '四十二戶，百八十字', 9, INK, anchor='lm')
    txt(d, 572, 182, '線：線縷也', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '縫人掌王宫縫線之事', 8, FADE, anchor='lm')
    txt(d, 572, 226, '傳：轉轉相傳無常人', 8, FADE, anchor='lm')
    txt(d, 300, 322, '線、綫、惗、戰、顫、繕、鄯、擅、膳、禪、嬗、彦、唁、諺、譴、遣、絹、鄄、瑗、援、媛、院、靣、偭、釧、穿、掾、縁、箭、鬋、湔、籛、扇、煽、躽、眷、卷、帣、絭、觠、倦、襈、戀、孌、變、縓、卞、弁、汴、㳬、旋、選、繏、渲、籑、饌、僎、傳、賤、餞、羨、輾、囀、衍、延、涎、便、邅、纏、徧', 8, FADE)
    txt(d, 300, 352, '四十二戶百八十字；眷·卞各十五，繕十二，箭·㳬·籑各九', 11, INK)
    caption(d, 692, 44, '廣韻卷四　線第三十三')
    seal(d, 690, 330)


def sc_xiao34(d):
    """152 嘯第三十四（去聲）笑通用：十一户。"""
    txt(d, 300, 26, '廣韻卷四　嘯第三十四（去聲）　與笑通用　一韻十一小韻', 13, FADE)
    data = [5,10,7,12,2,7,2,9,5,2,3]
    labs = {0: '嘯', 3: '叫', 7: '料', 9: '窔'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 144 + row * 68
        r = 2.6 + math.sqrt(c) * 2.1
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '叫十二　糶十　料九', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '弔七　藋七　嘯五　顤五', 9, INK, anchor='lm')
    txt(d, 572, 148, '十一戶，六十四字', 9, INK, anchor='lm')
    txt(d, 572, 176, '嘯：説文曰吹聲也', 9, ZHE, anchor='lm')
    txt(d, 572, 200, '弔死曰弔，弔生曰唁', 9, ZHE, anchor='lm')
    txt(d, 572, 224, '窔：東南隅謂之窔', 9, FADE, anchor='lm')
    txt(d, 300, 322, '嘯、歗、㩋、䐹、熽、糶、眺、覜、趒、咷、頫、窱、鋽、絩、弔、釣、窵、蔦、叫、訆、徼、譥、激、噭、嘂、獥、敫、鸄、尿、藋、銚、掉、調、嬥、竅、料、嫽、鐐、璙、炓、顤、獟、窔、嬈、娎', 8, FADE)
    txt(d, 300, 352, '十一戶六十四字；叫十二為最大，糶十、料九、弔·藋各七', 11, INK)
    caption(d, 692, 46, '廣韻卷四　嘯第三十四')
    seal(d, 690, 330)


def sc_xiao35(d):
    """153 笑第三十五（去聲）：二十二户百二字。"""
    txt(d, 300, 26, '廣韻卷四　笑第三十五（去聲）　欣也喜也　一韻二十二小韻', 13, FADE)
    data = [5,5,17,3,1,7,2,11,4,3,8,8,5,1,11,2,1,2,1,2,1,2]
    labs = {0: '笑', 1: '照', 2: '燿', 9: '妙', 15: '廟'}
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 104 + row * 52
        r = 2.0 + math.sqrt(c) * 1.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '燿十七　剽十一　醮十一', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '陗八　燎八　邵七　笑五', 9, INK, anchor='lm')
    txt(d, 572, 152, '二十二戶，百二字', 9, INK, anchor='lm')
    txt(d, 572, 180, '笑：欣也，喜也', 9, ZHE, anchor='lm')
    txt(d, 572, 206, '詔：釋名曰詔，照也', 9, ZHE, anchor='lm')
    txt(d, 572, 232, '廟：周有守祧之官', 9, FADE, anchor='lm')
    txt(d, 300, 322, '笑、㗛、肖、韒、鞘、照、炤、詔、燿、鷂、摇、覞、耀、曜、筄、趭、鷣、䔄、艞、讑、要、葽、約、召、邵、劭、䬰、嶠、轎、剽、彯、㬓、漂、僄、翲、䏇、勡、摽、嫖、慓、噍、誚、劁、妙、玅、篎、陗、峭、篍、㴥、哨、俏、帩、燎、㙩、療、熮、膫、鷯、趬、㢗、譑、㚁、醮、釂、皭、潐、爝、䩌、僬、䂃、廟、庿、驃、少、燒、朓、裱、俵、翹、饒、繞', 8, FADE)
    txt(d, 300, 352, '二十二戶百二字；燿十七為最大，剽·醮各十一，陗·燎各八', 11, INK)
    caption(d, 692, 46, '廣韻卷四　笑第三十五')
    seal(d, 690, 330)


def sc_xiao36(d):
    """154 效第三十六（去聲）獨用：十八户九十三字。"""
    txt(d, 300, 26, '廣韻卷四　效第三十六（去聲）　獨用　一韻十八小韻', 13, FADE)
    data = [8,11,6,5,5,3,7,6,2,7,4,4,3,5,8,5,3,1]
    labs = {0: '效', 1: '教', 2: '孝', 4: '豹', 14: '抄'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 114 + row * 62
        r = 2.4 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '教十一　效八　抄八', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '皃七　稍七　孝六　奅六', 9, INK, anchor='lm')
    txt(d, 572, 152, '十八戶，九十三字', 9, INK, anchor='lm')
    txt(d, 572, 180, '效：學也，象也', 9, ZHE, anchor='lm')
    txt(d, 572, 206, '教之為言傚也', 9, ZHE, anchor='lm')
    txt(d, 572, 232, '豹死首山，狐死首丘', 9, FADE, anchor='lm')
    txt(d, 300, 322, '效、効、校、斆、㤊、傚、詨、教、窖、鉸、酵、覺、膠、較、珓、孝、哮、涍、嗃、罩、䈇、䍜、䞴、鵫、豹、儤、爆、䶂、敲、礉、巧、皃、䫉、貌、䡚、緢、奅、窌、炮、抛、皰、礮、趠、踔、稍、潲、揱、娋、棹、櫂、濯、橈、鬧、淖、抓、癄、笊、靤、鞄、鉋、骲、抄、鈔、縐、耖、仯、觘、罺、靿、袎、㑃、軪、樂、磽、巢', 8, FADE)
    txt(d, 300, 352, '十八戶九十三字；教十一為最大，效·抄各八，皃·稍各七', 11, INK)
    caption(d, 692, 46, '廣韻卷四　效第三十六')
    seal(d, 690, 330)


def sc_hao37(d):
    """155 号第三十七（去聲）獨用：十七户百二十三字。"""
    txt(d, 300, 26, '廣韻卷四　号第三十七（去聲）　獨用　一韻十七小韻', 13, FADE)
    data = [6,14,6,7,8,20,8,7,9,1,2,11,9,5,3,4,3]
    labs = {0: '号', 1: '導', 5: '冃', 11: '奥', 14: '竈'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 112 + row * 62
        r = 2.4 + math.sqrt(c) * 1.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '冃二十　導十四　奥十一', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '喿九　暴九　傲八　嫪八', 9, INK, anchor='lm')
    txt(d, 572, 152, '十七戶，百二十三字', 9, INK, anchor='lm')
    txt(d, 572, 180, '奥：西南隅謂之奥', 9, ZHE, anchor='lm')
    txt(d, 572, 206, '竈：炎帝作火死而為竈', 9, ZHE, anchor='lm')
    txt(d, 572, 232, '奡：陸地行舟人也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '号、號、㙱、導、翿、纛、悼、蹈、盜、燾、幬、䆃、儔、䊭、䌦、到、禱、倒、菿、誥、郜、告、縞、膏、烄、傲、嫯、䫨、鏊、驁、奡、謷、鷔、冃、帽、耄、芼、眊、瑁、㺺、冒、旄、毛、媢、覒、㲝、䋃、嫪、澇、潦、勞、僗、髝、癆、操、造、艁、慥、㿷、糙、鄵、暴、虣、曝、瀑、勽、菢、袌、報、漕、奥、懊、䐿、隩、燠、䜒、镺、墺、澳、喿、譟、噪、瘙、㿋、髞、埽、掃、犒、稾、靠、䯪、竈、躁、趮、秏、好、藃、腝、腦', 8, FADE)
    txt(d, 300, 352, '十七戶百二十三字；冃二十最多，導十四，奥十一', 11, INK)
    caption(d, 692, 46, '廣韻卷四　号第三十七')
    seal(d, 690, 330)


def sc_ge38(d):
    """156 箇第三十八（去聲）過同用：十二户三十三字。"""
    txt(d, 300, 26, '廣韻卷四　箇第三十八（去聲）　與過同用　一韻十二小韻', 13, FADE)
    data = [3,4,6,4,3,4,1,2,2,1,2,1]
    labs = {0: '箇', 1: '賀', 2: '佐', 5: '軻', 6: '餓'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 132 + row * 76
        r = 3.4 + math.sqrt(c) * 2.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '佐六　賀四　跢四　坷四', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '箇三　邏三', 9, INK, anchor='lm')
    txt(d, 572, 152, '十二戶，三十三字', 9, INK, anchor='lm')
    txt(d, 572, 180, '箇：箇數，又枚也，凡也', 9, ZHE, anchor='lm')
    txt(d, 572, 206, '个：明堂四靣偏室曰左个', 9, ZHE, anchor='lm')
    txt(d, 572, 232, '軻：孟子居貧轗軻故名軻', 9, FADE, anchor='lm')
    txt(d, 300, 322, '箇、个、個、賀、袔、㵑、佐、左、㝾、袏、作、跢、癉、痑、哆、邏、㿚、坷、軻、蚵、艐、餓、䭾、大、奈、那、些、呵、㰤、拖', 9, FADE)
    txt(d, 300, 352, '十二戶三十三字；佐六為最大，賀·跢·坷各四', 11, INK)
    caption(d, 692, 46, '廣韻卷四　箇第三十八')
    seal(d, 690, 330)


def sc_guo39(d):
    """157 過第三十九（去聲）與箇同用：二十二户七十一字。"""
    txt(d, 300, 26, '廣韻卷四　過第三十九（去聲）　與箇同用　一韻二十二小韻', 13, FADE)
    data = [7,3,3,7,7,5,3,4,4,2,2,1,2,1,4,1,7,4,1,1,1,1]
    labs = {0: '過', 3: '課', 4: '唾', 11: '臥', 13: '貨'}
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 104 + row * 52
        r = 2.0 + math.sqrt(c) * 1.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '過七　課七　唾七　䇔七', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '播五　磨四　愞四　惰四', 9, INK, anchor='lm')
    txt(d, 572, 152, '二十二戶，七十一字', 9, INK, anchor='lm')
    txt(d, 572, 180, '過：誤也、越也、責也、度也', 9, ZHE, anchor='lm')
    txt(d, 572, 206, '臥：釋名曰臥，化也', 9, ZHE, anchor='lm')
    txt(d, 572, 232, '貨者，化也，變化反易之物', 9, FADE, anchor='lm')
    txt(d, 300, 322, '過、裹、鐹、划、㳀、和、盉、俰、挫、夎、侳、課、堁、㪙、髁、㾧、科、唾、涶、毻、蛻、嫷、毤、播、簸、番、譒、剉、莝、銼、磨、䃺、塺、摩、愞、堧、稬、破、頗、座、坐、臥、諎、貨、惰、媠、䙃、縛、䇔、䌴、㱻、摞、桗、㛆、刴、挅、磋、䐝、侉、涴', 8, FADE)
    txt(d, 300, 352, '二十二戶七十一字；過·課·唾·䇔各七為最大，播五', 11, INK)
    caption(d, 692, 46, '廣韻卷四　過第三十九')
    seal(d, 690, 330)


def sc_ma40(d):
    """158 禡第四十（去聲）獨用：三十四户百六十四字。"""
    txt(d, 300, 26, '廣韻卷四　禡第四十（去聲）　獨用　一韻三十四小韻', 13, FADE)
    data = [9,12,10,8,6,3,12,6,5,3,6,4,5,3,2,4,7,2,5,4,7,2,7,6,3,2,6,2,2,3,2,2,1,3]
    labs = {0: '禡', 1: '駕', 6: '吒', 14: '夜', 20: '霸', 23: '化'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 98 + row * 32
        r = 1.5 + math.sqrt(c) * 1.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 100, '駕十二　吒十二', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '亞十　禡九', 9, ZHE, anchor='lm')
    txt(d, 572, 148, '嚇八　摦七', 9, INK, anchor='lm')
    txt(d, 572, 176, '三十四戶，百六十四字', 9, INK, anchor='lm')
    txt(d, 572, 202, '禡：師旅所止地祭名', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '霸：國語曰霸，把也', 9, ZHE, anchor='lm')
    txt(d, 572, 254, '化：變也，从到人', 9, FADE, anchor='lm')
    txt(d, 300, 322, '禡、榪、鬕、㾺、罵、䣕、䧞、傌、駕、稼、嫁、瘕、架、價、假、幏、䐒、賈、亞、俹、晋、㰳、稏、啞、婭、䢝、覀、嚇、罅、唬、㙤、謑、煆、㗿、迓、訝、犽、齖、枒、砑、詫、侘、吒、咤、奼、灹、哆、奓、膪、䒲、㓃、詐、溠、咋、笮、榨、乍、䄍、蜡、齰、謝、榭、㴬、髂、疴、㰤、暇、夏、下、芐、褯、藉、躤、䤳、䣠、夜、射、鵺、䞣、厈、蝑、卸、瀉、䉣、柘、樜、鷓、䗪、嗻、炙、蔗、唶、借、舎、赦、厙、射、䠶、麝、貰、霸、弝、欛、靶、灞、垻、帊、怕、摦、㕦、崋、華、樺、鱯、檴、化、匕、諣、杹、跨、胯、㐄、誜、傻、杷、跁、䏧、絮、笡、嗄、沙、坬、䖳、䅊、瓦、攨、窊、䠚', 7, FADE)
    txt(d, 300, 350, '三十四戶百六十四字；駕·吒各十二，亞十，禡九，嚇八', 11, INK)
    caption(d, 692, 46, '廣韻卷四　禡第四十')
    seal(d, 690, 330)


def sc_yang41(d):
    """159 漾第四十一（去聲）與宕同用：三十二户百四十字。"""
    txt(d, 300, 26, '廣韻卷四　漾第四十一（去聲）　與宕同用　一韻三十二小韻', 13, FADE)
    data = [12,15,1,4,10,5,10,8,3,3,3,5,4,3,4,1,4,4,4,2,3,6,4,4,5,4,1,1,3,1,2,1]
    labs = {0: '漾', 1: '亮', 7: '向', 11: '障', 21: '妄'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 98 + row * 32
        r = 1.5 + math.sqrt(c) * 1.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 100, '亮十五　漾十二', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '餉十　悵十', 9, ZHE, anchor='lm')
    txt(d, 572, 148, '向八　妄六', 9, INK, anchor='lm')
    txt(d, 572, 176, '三十二戶，百四十字', 9, INK, anchor='lm')
    txt(d, 572, 202, '讓：交讓木，一枮則一生', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '障：石崇作錦障五十里', 9, ZHE, anchor='lm')
    txt(d, 572, 254, '向：北出牖也，从宀口', 9, FADE, anchor='lm')
    txt(d, 300, 322, '漾、恙、羕、颺、煬、㨾、養、眻、諹、䭐、㺊、瀁、亮、諒、掠、悢、緉、㹁、兩、踉、量、䁁、䀶、哴、涼、状、讓、欀、攘、懹、餉、傷、向、蟓、曏、慯、饟、蠰、珦、帳、脹、痮、漲、張、悵、暢、鬯、韔、䩨、昶、畼、向、䦳、蠁、萫、嚮、仗、長、瓺、釀、䖆、匠、䞪、障、㢓、墇、嶂、瘴、尚、上、丄、償、壯、装、怏、䬬、詇、㿮、弶、唱、廠、倡、刱、創、愴、凔、醤、將、仰、訪、妨、邡、妄、望、朢、忘、汒、況、况、貺、誑、㤮、臦、迋、旺、暀、王、放、舫、趽、相、彊、唴、羻、蹡、狂、誆、防', 7, FADE)
    txt(d, 300, 350, '三十二戶百四十字；亮十五最多，漾十二，餉·悵各十', 11, INK)
    caption(d, 692, 46, '廣韻卷四　漾第四十一')
    seal(d, 690, 330)


def sc_dang42(d):
    """160 宕第四十二（去聲）與漾同用：二十一户七十八字。"""
    txt(d, 300, 26, '廣韻卷四　宕第四十二（去聲）　與漾同用　一韻二十一小韻', 13, FADE)
    data = [7,5,3,2,3,1,2,3,6,12,4,6,5,3,2,4,2,2,1,3,2]
    labs = {0: '宕', 1: '浪', 9: '抗', 12: '曠', 8: '譡'}
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 104 + row * 52
        r = 2.0 + math.sqrt(c) * 1.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '抗十二　宕七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '譡六　儻六', 9, ZHE, anchor='lm')
    txt(d, 572, 148, '浪·曠各五', 9, INK, anchor='lm')
    txt(d, 572, 176, '二十一戶，七十八字', 9, INK, anchor='lm')
    txt(d, 572, 202, '宕：洞屋，一曰過也', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '曠：空明也；壙：墓穴', 9, ZHE, anchor='lm')
    txt(d, 572, 254, '譡：言中理；儅：不中', 9, FADE, anchor='lm')
    txt(d, 300, 322, '宕、踼、碭、逿、嵣、浪、閬、埌、䕞、蒗、吭、行、笐、盎、醠、枊、䭹、葬、傍、徬、藏、奘、譡、儅、瓽、當、擋、闣、抗、閌、炕、犺、伉、亢、蚢、砊、邟、阬、頏、螃、搒、舫、謗、儻、摥、湯、蕩、盪、曠、爌、矌、壙、纊、儾、灢、㚂、喪、攩、擴、潢、暀、桄、光、鋼、掆、荒、漭、吂、㟐、汪、䤑', 8, FADE)
    txt(d, 300, 352, '二十一戶七十八字；抗十二最多，宕·浪各七·五', 11, INK)
    caption(d, 692, 46, '廣韻卷四　宕第四十二')
    seal(d, 690, 330)


def sc_ying43(d):
    """161 映第四十三（去聲）與諍勁同用：二十三户六十四字。"""
    txt(d, 300, 26, '廣韻卷四　映第四十三（去聲）　與諍勁同用　一韻二十三小韻', 13, FADE)
    data = [4,4,7,1,1,1,4,4,3,6,5,3,1,1,5,1,3,3,3,1,1,1,1]
    labs = {0: '映', 1: '敬', 2: '競', 6: '病', 7: '孟', 10: '詠'}
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 104 + row * 52
        r = 2.0 + math.sqrt(c) * 1.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '競七　柄六', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '詠五　倀五', 9, ZHE, anchor='lm')
    txt(d, 572, 148, '映·敬·病·孟各四', 9, INK, anchor='lm')
    txt(d, 572, 176, '二十三戶，六十四字', 9, INK, anchor='lm')
    txt(d, 572, 202, '映：明也，隐也', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '鏡：甘卓照鏡不覩其頭', 9, ZHE, anchor='lm')
    txt(d, 572, 254, '命：使·教·道·信·計·召', 9, FADE, anchor='lm')
    txt(d, 300, 322, '映、暎、賏、詇、敬、竟、鏡、獍、競、誩、倞、檠、儆、曔、慶、更、命、病、評、枰、孟、䁅、朚、盟、蝗、㶇、横、柄、棅、怲、邴、鈵、寎、詠、咏、泳、禜、醟、行、絎、胻、瀴、㵾、倀、趟、偵、㡧、牚、榜、跰、鋥、䂻、生、鼪、貹、迎、膨', 8, FADE)
    txt(d, 300, 352, '二十三戶六十四字；競七最多，柄·詠·倀各五六', 11, INK)
    caption(d, 692, 46, '廣韻卷四　映第四十三')
    seal(d, 690, 330)


def sc_zheng44(d):
    """162 諍第四十四（去聲）與映勁同用：六户十字。"""
    txt(d, 300, 26, '廣韻卷四　諍第四十四（去聲）　與映勁同用　一韻六小韻　全卷最小', 13, FADE)
    data = [1,1,2,2,2,2]
    labs = {0: '諍', 1: '迸', 3: '䙬', 5: '轟'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 140 + i * 68, 190
        r = 5.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '六戶，十字', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '諍一　迸一　䨻戸二', 9, INK, anchor='lm')
    txt(d, 572, 152, '鞕二　䙬二　轟二', 9, INK, anchor='lm')
    txt(d, 572, 180, '諍：諌諍也，止也', 9, ZHE, anchor='lm')
    txt(d, 572, 206, '迸：散也', 9, ZHE, anchor='lm')
    txt(d, 572, 232, '硬：堅牢也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '諍、迸、䨻、䙬、嫈、鞕、硬、轟、輷', 9, FADE)
    txt(d, 300, 352, '六戶十字，全卷最小之韻；底本䨻户作「一」、實見二字', 11, INK)
    caption(d, 692, 46, '廣韻卷四　諍第四十四')
    seal(d, 690, 330)


def sc_jing45(d):
    """163 勁第四十五（去聲）與映諍同用：十八户四十六字。"""
    txt(d, 300, 26, '廣韻卷四　勁第四十五（去聲）　與映諍同用　一韻十八小韻', 13, FADE)
    data = [1,2,4,1,3,3,2,2,3,4,3,2,8,3,1,1,2,1]
    labs = {0: '勁', 2: '政', 3: '聖', 6: '性', 12: '浄'}
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 112 + row * 58
        r = 2.4 + math.sqrt(c) * 1.7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '浄八　政四', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '夐四　鄭三　遉三', 9, INK, anchor='lm')
    txt(d, 572, 148, '十八戶，四十六字', 9, INK, anchor='lm')
    txt(d, 572, 176, '政：釋名曰政，正也', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '聖者聲也，聞聲知情', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '姓：从女生聲', 9, FADE, anchor='lm')
    txt(d, 300, 322, '勁、倩、凊、政、正、証、鴊、聖、鄭、呈、㽀、遉、偵、靗、性、姓、令、詅、聘、娉、俜、夐、詗、醟、矎、摒、併、并、偋、庰、浄、㵾、穽、靚、請、婧、盛、墭、晟、詺、輕、精', 8, FADE)
    txt(d, 300, 352, '十八戶四十六字；浄八最多，政·夐各四；底本聘户作五、見三', 11, INK)
    caption(d, 692, 46, '廣韻卷四　勁第四十五')
    seal(d, 690, 330)


def sc_jing46(d):
    """164 徑第四十六（去聲）獨用：十二户五十字。"""
    txt(d, 300, 26, '廣韻卷四　徑第四十六（去聲）　獨用　一韻十二小韻', 13, FADE)
    data = [7,4,3,2,4,9,7,3,2,2,4,3]
    labs = {0: '徑', 5: '矴', 6: '罄', 7: '聽', 10: '鎣'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 132 + row * 76
        r = 3.4 + math.sqrt(c) * 2.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '矴九　徑七　罄七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '寗四　定四　鎣四', 9, INK, anchor='lm')
    txt(d, 572, 148, '十二戶，五十字', 9, INK, anchor='lm')
    txt(d, 572, 176, '徑：步道也；俓：直也；逕：近也', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '定州：以安定天下為名', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '罄：説文曰器中空也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '徑、經、逕、俓、桱、寗、佞、濘、鸋、腥、醒、睲、脛、踁、定、掟、廷、錠、矴、釘、訂、飣、奠、顁、罄、磬、殸、鑋、聽、侹、汀、靘、掅、䒌、暝、鎣、瑩、瀅、零、令', 9, FADE)
    txt(d, 300, 352, '十二戶五十字；矴九最多，徑·罄各七', 11, INK)
    caption(d, 692, 46, '廣韻卷四　徑第四十六')
    seal(d, 690, 330)


def sc_zheng47(d):
    """165 證第四十七（去聲）與嶝同用：十六户四十二字。"""
    txt(d, 300, 26, '廣韻卷四　證第四十七（去聲）　與嶝同用　十六小韻', 13, FADE)
    data = [2,7,7,4,3,4,3,4,3,1,2,2,1,1,1,1]
    labs = {1: '孕', 2: '乗', 5: '甑', 7: '勝', 11: '稱', 13: '丞'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 122 + row * 62
        r = 2.4 + math.sqrt(c) * 1.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '孕七　乗七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '甑四　勝四　認四', 9, INK, anchor='lm')
    txt(d, 572, 148, '十六戶，四十二字', 9, INK, anchor='lm')
    txt(d, 572, 176, '應：物相應也；譍：以言對也', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '甑：黄帝始作甑', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '丞：匡衡所居；殑伽：釋典', 9, FADE, anchor='lm')
    txt(d, 300, 314, '證、烝、孕、䵴、賸、媵、㑞、鱦、膡、乗、剰、認、扔、芿、㭁、應、譍、噟', 9, FADE)
    txt(d, 300, 334, '甑、䰝、䙢、興、臖、嬹、勝、蕂、榺、瞪、凭、靐、稱、秤、凝、丞、覴、殑', 9, FADE)
    txt(d, 300, 360, '十六戶四十二字；孕·乗各七最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　證第四十七')
    seal(d, 690, 330)


def sc_deng48(d):
    """166 嶝第四十八（去聲）與證同用：十二户三十四字。"""
    txt(d, 300, 26, '廣韻卷四　嶝第四十八（去聲）　與證同用　十二小韻', 13, FADE)
    data = [7,2,6,2,6,5,2,1,2,1,1,1]
    labs = {0: '嶝', 1: '贈', 2: '亘', 4: '鄧', 6: '堋'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 132 + row * 76
        r = 3.4 + math.sqrt(c) * 2.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '嶝七　亘六　鄧六', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '懜五　贈二　堋二', 9, INK, anchor='lm')
    txt(d, 572, 148, '十二戶，三十四字', 9, INK, anchor='lm')
    txt(d, 572, 176, '嶝：小坂；鐙：鞍鐙；隥：梯隥', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '磴：巖磴；凳：牀凳出字林', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '堋：喪葬下土也', 9, FADE, anchor='lm')
    txt(d, 300, 318, '嶝、鐙、隥、橙、凳、磴、贈、亘、堩、搄、縆、䱎、蹭、鄧、蹬、僜、䮴、幐', 9, FADE)
    txt(d, 300, 338, '懜、䲛、堋、倗、倰、㱥、増、贈、蹭', 9, FADE)
    txt(d, 300, 362, '十二戶三十四字；嶝七最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　嶝第四十八')
    seal(d, 690, 330)


def sc_you49(d):
    """167 宥第四十九（去聲）與候幼同用：三十户一百六十四字。"""
    txt(d, 300, 26, '廣韻卷四　宥第四十九（去聲）　與候·幼同用　三十小韻', 13, FADE)
    data = [16,11,13,3,5,2,4,3,4,3,4,5,7,3,4,2,19,5,3,3,4,5,8,14,6,4,1,1,1,1]
    labs = {0: '宥', 1: '救', 2: '胄', 4: '狩', 16: '溜', 23: '狖'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 58, 98 + row * 38
        r = 1.4 + math.sqrt(c) * 1.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 7, ZHE, True)
    txt(d, 572, 100, '溜十九　宥十六', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '狖十四　胄十三', 9, INK, anchor='lm')
    txt(d, 572, 148, '三十戶，一百六十四字', 9, INK, anchor='lm')
    txt(d, 572, 176, '佑·祐·侑：佐也、神助、勸食', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '籀：史籀造大篆', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '蜼：雨則以尾塞鼻', 9, FADE, anchor='lm')
    txt(d, 300, 316, '宥、又、佑、右、祐、䀁、酭、囿、姷、䞥、侑、救、灸、廐、究、㝌、疚、㲃、猶、胄、酎、宙、繇、籀、伷、䛆、疛、駎、懤', 9, FADE)
    txt(d, 300, 336, '晝、咮、噣、狩、獸、守、首、收、臭、殠、岫、袖、牰、齅、嘼、呪、祝、舊、柩、瘦、漱、鏉、皺、甃、縐、䐢、副、仆、覆、褔、簉、富、鍑', 9, FADE)
    txt(d, 300, 356, '畜、溜、廖、霤、餾、瘤、窌、飂、勠、塯、秀、繡、琇、宿、僦、驟、就、鷲、糅、腬、狃、復、伏、狖、鼬、柚、蜼、授、售、綬、輮、蹂、莓、䞭', 9, FADE)
    txt(d, 300, 380, '三十戶一百六十四字；溜十九最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　宥第四十九')
    seal(d, 690, 336)


def sc_hou50(d):
    """168 候第五十（去聲）與宥幼同用：十八户一百五十字。"""
    txt(d, 300, 26, '廣韻卷四　候第五十（去聲）　與宥·幼同用　十八小韻', 13, FADE)
    data = [15,10,15,5,16,9,6,7,2,5,3,20,8,13,10,2,1,3]
    labs = {0: '候', 4: '豆', 5: '鬥', 11: '遘', 13: '陋', 2: '茂'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 118 + col * 72, 118 + row * 74
        r = 2.6 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '遘二十　豆十六', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '候十五　茂十五', 9, INK, anchor='lm')
    txt(d, 572, 148, '十八戶，一百五十字', 9, INK, anchor='lm')
    txt(d, 572, 176, '漏刻：晝夜百刻；禹耳三漏', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '竇：少康逃出自竇', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '鱟：雌常負雄，必得其雙', 9, FADE, anchor='lm')
    txt(d, 300, 318, '候、鮜、鄇、逅、訽、睺、后、後、堠、鱟、鍭、厚、䞧、䞀、寇、滱、怐、扣、䍍、詬、茂、貿', 9, FADE)
    txt(d, 300, 338, '鄮、戊、愗、袤、楙、懋、䓮、姆、苺、雺、仆、踣、䞳、㰴、豧、豆、竇、窬、逗、酘、荳、脰、郖', 9, FADE)
    txt(d, 300, 358, '梪、餖、浢、䄈、㛒、鬥、鬭、鬪、噣、䛠、斣、襡、䬦、槈、鎒、耨、擩、譳、瘶、嗽、欶、漱、嗾', 9, FADE)
    txt(d, 300, 378, '奏、走、透、咅、㰯、䟝、漚、䙔、遘、構、媾、覯、姤、購、䝭、雊、彀、句、軥、㝤、搆、煹、䃓、冓、㝅、輳、腠、湊、蔟、楱、陋、漏、鏤', 8, FADE)
    caption(d, 692, 46, '廣韻卷四　候第五十')
    seal(d, 690, 336)


def sc_you51(d):
    """169 幼第五十一（去聲）與宥候同用：四户五字，全卷最小。"""
    txt(d, 300, 26, '廣韻卷四　幼第五十一（去聲）　與宥·候同用　四小韻五字', 13, FADE)
    data = [1,2,1,1]
    labs = {0: '幼', 1: '謬', 2: '䠗'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 150 + i * 68, 190
        r = 5.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '四戶，五字', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '伊謬切　靡幼切', 9, INK, anchor='lm')
    txt(d, 572, 152, '丘繆切　巨幼切', 9, INK, anchor='lm')
    txt(d, 572, 178, '幼：少也', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '謬：誤也、詐也、差也、欺也', 9, ZHE, anchor='lm')
    txt(d, 572, 230, '繆：紕繆，又姓', 9, FADE, anchor='lm')
    txt(d, 300, 322, '幼　謬　繆　䠗　□', 11, INK)
    txt(d, 300, 352, '四戶五字，全卷最小之韻', 11, INK)
    caption(d, 692, 46, '廣韻卷四　幼第五十一')
    seal(d, 690, 330)


def sc_qin52(d):
    """170 沁第五十二（去聲）獨用：十九户五十六字。"""
    txt(d, 300, 26, '廣韻卷四　沁第五十二（去聲）　獨用　十九小韻', 13, FADE)
    data = [4,4,5,3,2,10,3,1,7,2,2,1,1,1,2,2,2,2,2]
    labs = {0: '沁', 3: '鴆', 5: '噤', 6: '禁', 8: '蔭'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 108 + row * 52
        r = 2.0 + math.sqrt(c) * 1.3
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '噤十　蔭七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '妊五　沁四　浸四', 9, INK, anchor='lm')
    txt(d, 572, 148, '十九戶，五十六字', 9, INK, anchor='lm')
    txt(d, 572, 176, '沁：因沁水以名之州', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '鴆：毛歷飲食則殺人', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '禁：避王莽家諱改曰省', 9, FADE, anchor='lm')
    txt(d, 300, 318, '沁、吣、䈜、浸、濅、祲、妊、絍、鵀、任、衽、鴆、沈、㼉、枕、針、䶖、噤、紟、鈙、凚、笒、齽', 9, FADE)
    txt(d, 300, 338, '禁、僸、㯲、賃、蔭、䅧、窨、喑、廕、飲、滲、罧、闖、譖、讖、吟、揕、臨、甚、䫴、深', 9, FADE)
    txt(d, 300, 362, '十九戶五十六字；噤十最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　沁第五十二')
    seal(d, 690, 330)


def sc_kan53(d):
    """171 勘第五十三（去聲）與闞同用：十四户四十九字。"""
    txt(d, 300, 26, '廣韻卷四　勘第五十三（去聲）　與闞同用　十四小韻', 13, FADE)
    data = [7,5,7,2,8,4,3,5,1,3,1,3,2,2]
    labs = {0: '勘', 1: '紺', 2: '憾', 4: '僋', 7: '醰'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 120 + row * 62
        r = 2.4 + math.sqrt(c) * 1.7
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '僋八　勘七　憾七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '紺五　醰五', 9, INK, anchor='lm')
    txt(d, 572, 148, '十四戶，四十九字', 9, INK, anchor='lm')
    txt(d, 572, 176, '勘：校也', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '灨：章貢二水合流立縣', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '琀：送死口中玉', 9, FADE, anchor='lm')
    txt(d, 300, 318, '勘、䘓、轗、竷、磡、紺、淦、灨、贛、憾、琀、浛、唅、蜭、莟、䐄、暗、闇', 9, FADE)
    txt(d, 300, 338, '僋、㶒、撢、㐁、傝、䐺、憛、誩、俕、閐、㤾、䫅、謲、參、㽩、醰、贉、瞫、䀍、儑、馾、妠、顲、䫲、篸、撍', 9, FADE)
    txt(d, 300, 362, '十四戶四十九字；僋八最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　勘第五十三')
    seal(d, 690, 330)


def sc_kan54(d):
    """172 闞第五十四（去聲）與勘同用：十户四十四字。"""
    txt(d, 300, 26, '廣韻卷四　闞第五十四（去聲）　與勘同用　十小韻', 13, FADE)
    data = [5,9,7,2,3,6,8,3,2,1]
    labs = {0: '闞', 1: '濫', 2: '賧', 5: '憨', 6: '憺'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 140 + row * 76
        r = 3.4 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '濫九　憺八　賧七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '憨六　闞五', 9, INK, anchor='lm')
    txt(d, 572, 148, '十戶，四十四字', 9, INK, anchor='lm')
    txt(d, 572, 176, '闞：魯邑，亦視也，姓闞止', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '䌫：甘寧以繒錦維舟', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '讖：暫猶卒也', 9, FADE, anchor='lm')
    txt(d, 300, 318, '闞、瞰、嚂、濫、㔋、䌫、爁、㜮、懢、䆾、賧、䆱、睒、澉、舕、蘫、䖔、憨、㺖、譀', 9, FADE)
    txt(d, 300, 338, '䗣、䐄、憺、惔、澹、腅、淡、啗、啖、倓、暫、蹔、鏨、擔、甔、三', 9, FADE)
    txt(d, 300, 362, '十戶四十四字；濫九最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　闞第五十四')
    seal(d, 690, 330)


def sc_yan55(d):
    """173 豔第五十五（去聲）與㮇釅同用：十五户五十二字。"""
    txt(d, 300, 26, '廣韻卷四　豔第五十五（去聲）　與㮇·釅同用　十五小韻', 13, FADE)
    data = [9,1,2,5,2,3,4,1,4,7,2,8,2,1,1]
    labs = {0: '豔', 3: '厭', 5: '驗', 9: '殮', 11: '襜'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 118 + col * 72, 118 + row * 74
        r = 2.6 + math.sqrt(c) * 2.2
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '豔九　襜八　殮七', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '厭五　閃四　壍四', 9, INK, anchor='lm')
    txt(d, 572, 148, '十五戶，五十二字', 9, INK, anchor='lm')
    txt(d, 572, 176, '豔：美色；爓·焰·焱：火華', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '窆：下棺；砭：以石刺病', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '壍：遶城水也', 9, FADE, anchor='lm')
    txt(d, 300, 318, '豔、艶、爓、焰、焱、鹽、灩、贍、染、髯、厭、猒、饜、嬮、窆、砭、驗、噞、閃、煔', 9, FADE)
    txt(d, 300, 338, '苫、掞、壍、塹、槧、嬱、殮、歛、㶑、爁、獫、覘、䀡、䠨、幨、襜、裧、韂、㙴、䦲、俺、占', 9, FADE)
    txt(d, 300, 362, '十五戶五十二字；豔九最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　豔第五十五')
    seal(d, 690, 330)


def sc_tian56(d):
    """174 㮇第五十六（去聲）與豔釅同用：十二户三十一字。"""
    txt(d, 300, 26, '廣韻卷四　㮇第五十六（去聲）　與豔·釅同用　十二小韻', 13, FADE)
    data = [6,2,11,2,2,1,1,1,1,2,1,1]
    labs = {0: '㮇', 2: '店', 3: '䃸', 1: '念'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 132 + row * 76
        r = 3.4 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '店十一　㮇六', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '念二　䃸二　磹二', 9, INK, anchor='lm')
    txt(d, 572, 148, '十二戶，三十一字', 9, INK, anchor='lm')
    txt(d, 572, 176, '㮇：火杖；煔：火光', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '店：置貨鬻物之處', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '䃸磹：電光也', 9, FADE, anchor='lm')
    txt(d, 300, 318, '㮇、舚、忝、煔、㐁、念、店、坫、沾、痁、墊、唸、㝪、埝、䀡、䃸、䆎、磹、㼭、趝、酓、僭、䁮、兼、䱤', 9, FADE)
    txt(d, 300, 340, '傔、稴', 9, FADE)
    txt(d, 300, 364, '十二戶三十一字；店十一最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　㮇第五十六')
    seal(d, 690, 330)


def sc_yan57(d):
    """175 釅第五十七（去聲）與豔㮇同用：四户七字。"""
    txt(d, 300, 26, '廣韻卷四　釅第五十七（去聲）　與豔·㮇同用　四小韻七字', 13, FADE)
    data = [2,2,2,1]
    labs = {0: '釅', 1: '脅', 2: '㪁'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        cx, cy = 150 + i * 68, 190
        r = 5.0 + math.sqrt(c) * 5.0
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '四戶，七字', 9, ZHE, anchor='lm')
    txt(d, 572, 126, '魚欠切　許欠切', 9, INK, anchor='lm')
    txt(d, 572, 152, '丘釅切　亡劒切', 9, INK, anchor='lm')
    txt(d, 572, 178, '釅：酒醋味厚', 9, ZHE, anchor='lm')
    txt(d, 572, 204, '脅：妨也；姭：好貌', 9, ZHE, anchor='lm')
    txt(d, 572, 230, '㪁：厓下也', 9, FADE, anchor='lm')
    txt(d, 300, 322, '釅　□　脅　姭　㪁　□　□', 11, INK)
    txt(d, 300, 352, '四戶七字，字阙三處', 11, INK)
    caption(d, 692, 46, '廣韻卷四　釅第五十七')
    seal(d, 690, 330)


def sc_xian58(d):
    """176 陷第五十八（去聲）與鑑梵同用：十户二十五字。"""
    txt(d, 300, 26, '廣韻卷四　陷第五十八（去聲）　與鑑·梵同用　十小韻', 13, FADE)
    data = [5,4,1,3,2,3,3,2,1,1]
    labs = {0: '陷', 1: '韽', 2: '蘸', 5: '詀', 7: '䫡'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 140 + row * 76
        r = 3.4 + math.sqrt(c) * 2.6
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '陷五　韽四', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '蘸一　站三　歉二', 9, INK, anchor='lm')
    txt(d, 572, 148, '十戶，二十五字', 9, INK, anchor='lm')
    txt(d, 572, 176, '陷：入地隤也；臽：小坑', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '站：江岸上地名，出括州記', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '蘸：以物内水；淊：水没', 9, FADE, anchor='lm')
    txt(d, 300, 318, '陷、䱤、臽、䐄、錎、韽、淊、揞、蘸、站、歉、䫡、詀、譧、儳、䪌、諵、顑', 9, FADE)
    txt(d, 300, 340, '十戶二十五字；陷五最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　陷第五十八')
    seal(d, 690, 330)


def sc_jian59(d):
    """177 鑑第五十九（去聲）與陷梵同用：九户三十一字。"""
    txt(d, 300, 26, '廣韻卷四　鑑第五十九（去聲）　與陷·梵同用　九小韻', 13, FADE)
    data = [5,6,3,3,3,2,2,6,1]
    labs = {0: '鑑', 1: '懺', 7: '鑱', 6: '㽉'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 132 + row * 76
        r = 3.4 + math.sqrt(c) * 2.4
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '懺六　鑱六　鑑五', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '覱三　釤三　㒈三', 9, INK, anchor='lm')
    txt(d, 572, 148, '九戶，三十一字', 9, INK, anchor='lm')
    txt(d, 572, 176, '鑑：鏡也、誡也、照也', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '監：衛康叔為連屬之監', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '㽉：盜伏於㽉下', 9, FADE, anchor='lm')
    txt(d, 300, 318, '鑑、鑒、監、㔋、懺、儳、摲、㺖、嚵、覱、釤、䀐、㣌、㒈、譀、闞、埿、湴、㽉、㯺、鑱、䪌、欃、䳻', 9, FADE)
    txt(d, 300, 340, '讒、艬、□　九戶三十一字', 9, FADE)
    txt(d, 300, 364, '九戶三十一字；懺·鑱各六最多', 11, INK)
    caption(d, 692, 46, '廣韻卷四　鑑第五十九')
    seal(d, 690, 330)


def sc_fan60(d):
    """178 梵第六十（去聲）與陷鑑同用：五户二十二字，卷四末韵。"""
    txt(d, 300, 26, '廣韻卷四　梵第六十（去聲）　與陷·鑑同用　五小韻　卷四末韵', 13, FADE)
    data = [3,8,1,2,8]
    labs = {0: '梵', 1: '汎', 2: '劒', 4: '俺'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 150 + row * 72
        r = 4.4 + math.sqrt(c) * 2.8
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=INK if i in labs else FADE, width=1)
        if i in labs:
            txt(d, cx, cy + 1, labs[i], 9, ZHE, True)
    txt(d, 572, 100, '汎八　俺八', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '梵三　欠二　劒一', 9, INK, anchor='lm')
    txt(d, 572, 148, '五戶，二十二字', 9, INK, anchor='lm')
    txt(d, 572, 176, '劒：釋名曰劒，檢也', 9, ZHE, anchor='lm')
    txt(d, 572, 202, '吳太皇帝有寶劒六', 9, ZHE, anchor='lm')
    txt(d, 572, 228, '錕鋙劒，切玉如泥', 9, FADE, anchor='lm')
    txt(d, 300, 318, '梵、帆、颿、汎、泛、䀀、汜、䒦、姂、劒、欠、㐸、俺、㤿、淹、㛪、裺、䛳', 9, FADE)
    txt(d, 300, 340, '覎　五戶二十二字，卷四六十韵讫', 9, FADE)
    txt(d, 300, 364, '五戶二十二字；汎·俺各八', 11, INK)
    caption(d, 692, 46, '廣韻卷四　梵第六十')
    seal(d, 690, 330)


def sc_wu179(d):
    """179 屋第一（入聲）獨用：四十六户五百五十五字，卷五开卷。"""
    txt(d, 300, 26, '廣韻卷五　屋第一（入聲）　獨用　四十六戶　五百五十五字', 13, FADE)
    data = [7,30,17,14,8,5,8,18,47,7,3,6,2,12,11,14,13,17,33,13,22,12,33,5,8,5,24,12,3,3,5,13,10,6,17,6,8,2,8,20,23,11,2,10,1,1]
    labs = {0: '屋', 8: '禄', 18: '伏', 22: '菊', 40: '肅', 39: '郁'}
    heads = ['屋','獨','穀','縠','哭','秃','豰','速','禄','嗀','族','瘯','鏃','暴','扑','卜','木','福','伏','縮',
             '六','逐','菊','麴','熟','俶','育','驧','鼀','肉','粥','叔','蓄','竹','蹙','珿','肭','縬','蝮','郁',
             '肅','目','囿','蓄','砡','□']
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 98 + row * 26
        r = 1.3 + math.sqrt(c) * 0.75
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=ZHE if i in labs else (INK if i < 40 else FADE), width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '四十六戶 五百五十五字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '禄四十七 全韻最大', 9, INK, anchor='lm')
    txt(d, 572, 144, '伏·菊各三十三', 9, INK, anchor='lm')
    txt(d, 572, 168, '屋：舍也 具也 止也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '木，冒也；目，默也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '三伏皆庚 金畏火', 9, FADE, anchor='lm')
    txt(d, 572, 240, '一宿為舍 再宿為信', 9, FADE, anchor='lm')
    txt(d, 572, 264, '鞠：今謂之毬子', 9, FADE, anchor='lm')
    txt(d, 300, 314, '屋獨穀縠哭秃豰速禄嗀族瘯鏃暴扑卜木福伏縮六逐菊麴熟俶育驧鼀', 9, FADE)
    txt(d, 300, 336, '肉粥叔蓄竹蹙珿肭縬蝮郁肅目囿蓄砡□　四十六戶五百五十五字', 9, FADE)
    txt(d, 300, 364, '卷五入聲三十四韻　自此開卷', 11, INK)
    caption(d, 692, 46, '廣韻卷五　屋第一')
    seal(d, 690, 330)


def sc_wo180(d):
    """180 沃第二（入聲）燭同用：十五户七十八字。"""
    txt(d, 300, 26, '廣韻卷五　沃第二（入聲）　與燭同用　十五戶　七十八字', 13, FADE)
    data = [7,8,11,6,8,6,2,9,5,4,4,3,3,1,1]
    labs = {2: '篤', 7: '梏', 1: '毒', 4: '鵠'}
    heads = ['沃','毒','篤','酷','鵠','僕','洬','梏','瑁','熇','褥','傶','襮','濼','□']
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 118 + col * 72, 116 + row * 74
        r = 12.5 + math.sqrt(c) * 0.85
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 8, ZHE if i in labs else INK)
    txt(d, 572, 100, '十五戶　七十八字', 9, ZHE, anchor='lm')
    txt(d, 572, 124, '篤十一　梏九　毒八', 9, INK, anchor='lm')
    txt(d, 572, 148, '沃：灌也', 9, ZHE, anchor='lm')
    txt(d, 572, 172, '毒：厚也 害人之草', 9, ZHE, anchor='lm')
    txt(d, 572, 196, '酷：酒味厚也', 9, ZHE, anchor='lm')
    txt(d, 572, 220, '竺：厚也 篤：馬行頓遲', 9, INK, anchor='lm')
    txt(d, 572, 244, '梏：手械 紂所作也', 9, FADE, anchor='lm')
    txt(d, 572, 268, '告上曰告 發下曰誥', 9, FADE, anchor='lm')
    txt(d, 300, 318, '沃毒篤酷鵠僕洬梏瑁熇褥傶襮濼□　十五戶七十八字', 9, FADE)
    txt(d, 300, 342, '沃者，灌而厚之；厚而不散，乃成毒，乃成酷', 9, FADE)
    txt(d, 300, 366, '十五戶七十八字；篤十一為最大', 11, INK)
    caption(d, 692, 46, '廣韻卷五　沃第二')
    seal(d, 690, 330)


def sc_zhu181(d):
    """181 燭第三（入聲）與沃同用：二十二户一百四十字。"""
    txt(d, 300, 26, '廣韻卷五　燭第三（入聲）　與沃同用　二十二戶　一百四十字', 13, FADE)
    data = [13,4,5,12,5,12,4,11,2,9,3,17,4,7,2,3,2,6,4,7,1,7]
    labs = {11: '録', 0: '燭', 3: '輂', 5: '蜀'}
    heads = ['燭','玉','旭','輂','局','蜀','觸','辱','束','欲','蠋','録','曲','瘃','足','贖','幞','促','續','粟','䪁','栜']
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 112 + row * 52
        r = 2.0 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 9, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十二戶　一百四十字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '録十七　燭十三', 9, INK, anchor='lm')
    txt(d, 572, 144, '輂·蜀各十二 辱十一', 9, INK, anchor='lm')
    txt(d, 572, 168, '玉：燥不輕 濕不重', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '獄：二犬所以守也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '蜀：葵中蟲也', 9, INK, anchor='lm')
    txt(d, 572, 240, '拲：兩手共梏', 9, FADE, anchor='lm')
    txt(d, 572, 264, '磨錢取鋊 漢書語', 9, FADE, anchor='lm')
    txt(d, 300, 314, '燭玉旭輂局蜀觸辱束欲蠋録曲瘃足贖幞促續粟䪁栜', 9, FADE)
    txt(d, 300, 338, '二十二戶一百四十字；録十七為最大', 9, FADE)
    txt(d, 300, 364, '燭者，以火照人之所不見', 11, INK)
    caption(d, 692, 46, '廣韻卷五　燭第三')
    seal(d, 690, 330)


def sc_jue182(d):
    """182 覺第四（入聲）獨用：十九户二百二十七字。"""
    txt(d, 300, 26, '廣韻卷五　覺第四（入聲）　獨用　十九戶　二百二十七字', 13, FADE)
    data = [18,8,12,7,12,19,14,9,20,15,19,16,17,6,5,3,9,10,8]
    labs = {8: '雹', 5: '斲', 10: '㱿', 16: '學'}
    heads = ['覺','嶽','浞','捉','朔','斲','剥','□','雹','璞','㱿','濁','渥','搦','逴','犖','學','㕰','娖']
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 110 + row * 56
        r = 2.0 + math.sqrt(c) * 1.5
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 9, ZHE if i in labs else INK)
    txt(d, 572, 96, '十九戶　二百二十七字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '雹二十 斲·㱿各十九', 9, INK, anchor='lm')
    txt(d, 572, 144, '覺：曉也 大也 明也 寤也 知也', 8, ZHE, anchor='lm')
    txt(d, 572, 168, '學：覺悟也 斆今音效', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '角出羌胡 驚中國之馬', 9, INK, anchor='lm')
    txt(d, 572, 216, '朔：月一日 命和叔宅朔方', 9, FADE, anchor='lm')
    txt(d, 572, 240, '墣：非以一墣塞江', 9, FADE, anchor='lm')
    txt(d, 572, 264, '梏訓直 剭訓刑', 9, FADE, anchor='lm')
    txt(d, 300, 314, '覺嶽浞捉朔斲剥□雹璞㱿濁渥搦逴犖學㕰娖', 9, FADE)
    txt(d, 300, 338, '十九戶二百二十七字；雹二十為最大', 9, FADE)
    txt(d, 300, 364, '覺者，自寐而寤', 11, INK)
    caption(d, 692, 46, '廣韻卷五　覺第四')
    seal(d, 690, 330)


def sc_zhi183(d):
    """183 質第五（入聲）術櫛通用：三十五户二百七十六字。"""
    txt(d, 300, 26, '廣韻卷五　質第五（入聲）　術櫛通用　三十五戶　二百七十六字', 13, FADE)
    data = [15,5,1,12,9,3,10,4,8,7,12,4,5,4,19,12,11,4,3,8,9,27,5,21,5,10,1,1,10,10,3,7,9,1,1]
    labs = {21: '必', 23: '邲', 14: '栗', 0: '質'}
    heads = ['質','日','實','秩','悉','一','七','匹','吉','暱','逸','詰','欯','抶','栗','窒','疾','㓼','失','堲',
             '蜜','必','姞','邲','䫻','率','叱','□','密','弼','乙','耴','筆','蛭','獝']
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 112 + col * 60, 104 + row * 34
        r = 1.8 + math.sqrt(c) * 1.1
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=ZHE if i in labs else (INK if c >= 12 else FADE), width=1)
        if i in labs:
            txt(d, cx, cy + 1, heads[i], 7, ZHE)
    txt(d, 572, 96, '三十五戶　二百七十六字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '必二十七 邲二十一', 9, INK, anchor='lm')
    txt(d, 572, 144, '栗十九 質十五', 9, INK, anchor='lm')
    txt(d, 572, 168, '日，實也；實，滿也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '室，實也，人物實滿其中', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '桎：在足曰桎', 9, INK, anchor='lm')
    txt(d, 572, 240, '害賢曰嫉 害色曰妬', 9, FADE, anchor='lm')
    txt(d, 572, 264, '筆：蒙恬所造 不律謂之筆', 9, FADE, anchor='lm')
    txt(d, 300, 316, '質日實秩悉一七匹吉暱逸詰欯抶栗窒疾㓼失堲蜜必姞邲䫻率叱□密弼乙耴筆蛭獝', 8, FADE)
    txt(d, 300, 338, '三十五戶二百七十六字；必二十七為最大', 9, FADE)
    txt(d, 300, 364, '質者，有物以為信', 11, INK)
    caption(d, 692, 46, '廣韻卷五　質第五')
    seal(d, 690, 330)


def sc_shu184(d):
    """184 術第六（入聲）與質通：十五户一百字。"""
    txt(d, 300, 26, '廣韻卷五　術第六（入聲）　與質通用　十五戶　一百字', 13, FADE)
    data = [11,8,4,21,5,15,8,8,8,3,1,1,2,1,4]
    labs = {3: '聿', 5: '䘏', 0: '術'}
    heads = ['術','橘','崒','聿','卒','䘏','律','黜','㤕','术','焌','出','□','崛','□']
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 118 + col * 72, 116 + row * 74
        r = 12.5 + math.sqrt(c) * 0.85
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 8, ZHE if i in labs else INK)
    txt(d, 572, 96, '十五戶　一百字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '聿二十一　䘏十五', 9, INK, anchor='lm')
    txt(d, 572, 144, '術十一 橘·律·黜·㤕各八', 8, INK, anchor='lm')
    txt(d, 572, 168, '術：邑中道也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '楚謂之聿 吳謂之不律', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '秦謂之筆', 9, ZHE, anchor='lm')
    txt(d, 572, 240, '律：律吕 又律法', 9, INK, anchor='lm')
    txt(d, 572, 264, '太歲在戌曰閹茂', 9, FADE, anchor='lm')
    txt(d, 300, 316, '術橘崒聿卒䘏律黜㤕术焌出□崛□　十五戶一百字', 9, FADE)
    txt(d, 300, 340, '聿二十一為最大；䘏十五', 9, FADE)
    txt(d, 300, 364, '術者，邑中之道', 11, INK)
    caption(d, 692, 46, '廣韻卷五　術第六')
    seal(d, 690, 330)


def sc_zhi185(d):
    """185 櫛第七（入聲）與質通：三户十三字。"""
    txt(d, 300, 26, '廣韻卷五　櫛第七（入聲）　與質通用　三戶　十三字', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(132, '櫛', 6), (286, '瑟', 6), (416, '□', 1)]
    for cx, ch, c in data:
        r = int(14 + c * 3.0)
        d.ellipse([P(int(cx - r), int(150 - r)), P(int(cx + r), int(150 + r))], outline=ZHE if ch != '□' else INK, width=1)
        txt(d, cx, 151, ch, 15, ZHE if ch != '□' else INK)
        txt(d, cx, 150 + r + 18, '%d 字' % c, 10, FADE)
    txt(d, 128, 240, '櫛：梳也', 10, ZHE)
    txt(d, 128, 262, '楖：上同', 10, INK)
    txt(d, 286, 240, '瑟：世本庖犧作瑟', 10, ZHE)
    txt(d, 286, 262, '璱：玉鮮絜皃　其色碧', 10, INK)
    txt(d, 416, 240, '齒聲', 10, INK)
    txt(d, 572, 96, '三戶　十三字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '櫛六　瑟六　□一', 9, INK, anchor='lm')
    txt(d, 572, 144, '全書最窄之韻', 9, FADE, anchor='lm')
    txt(d, 572, 168, '瀄：瀄汨水聲', 9, INK, anchor='lm')
    txt(d, 572, 192, '䄶：禾重生', 9, INK, anchor='lm')
    txt(d, 572, 216, '蝨：蟣蝨　俗作虱', 9, INK, anchor='lm')
    txt(d, 572, 240, '飋：飋䫻　風也', 9, INK, anchor='lm')
    txt(d, 572, 264, '蟋：蟋蟀　又音悉', 9, INK, anchor='lm')
    txt(d, 300, 316, '櫛瑟□　三戶十三字', 9, FADE)
    txt(d, 300, 340, '窄韵自證：切語下字落本韻', 9, FADE)
    txt(d, 300, 364, '櫛者，使之就理', 11, INK)
    caption(d, 692, 46, '廣韻卷五　櫛第七')
    seal(d, 690, 330)


def sc_wu186(d):
    """186 物第八（入聲獨用）：十一户九十七字。"""
    txt(d, 300, 26, '廣韻卷五　物第八（入聲）　獨用　十一戶　九十七字', 13, FADE)
    data = [9,20,12,10,3,9,9,6,6,12,1]
    heads = ['物','弗','鬱','□','屈','倔','佛','□','䬑','拂','崛']
    labs = {0:'物', 1:'弗', 2:'鬱'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 118 + col * 62, 116 + row * 84
        r = int(11 + math.sqrt(c) * 1.2)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 8, ZHE if i in labs else INK)
    txt(d, 572, 96, '十一戶　九十七字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '弗二十　鬱·拂各十二', 8, INK, anchor='lm')
    txt(d, 572, 144, '物·九勿切戶各十', 8, INK, anchor='lm')
    txt(d, 572, 168, '物：萬物 又旗名', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '周禮雜帛為物', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '巿：天子朱 諸侯赤', 9, INK, anchor='lm')
    txt(d, 572, 240, '厥：一族五名', 9, INK, anchor='lm')
    txt(d, 572, 264, '佛：漢明帝夢神人', 9, FADE, anchor='lm')
    txt(d, 300, 316, '物弗鬱□屈倔佛□䬑拂崛　十一戶九十七字', 9, FADE)
    txt(d, 300, 340, '䬍前脫圈，據切語分出', 9, FADE)
    txt(d, 300, 364, '物者，色與數也', 11, INK)
    caption(d, 692, 46, '廣韻卷五　物第八')
    seal(d, 690, 330)


def sc_qi187(d):
    """187 迄第九（入聲獨用）：五户二十四字。"""
    txt(d, 300, 26, '廣韻卷五　迄第九（入聲）　獨用　五戶　二十四字', 13, FADE)
    box(d, 96, 86, 452, 290, w=1.4)
    data = [(132, '迄', 9), (216, '訖', 5), (292, '疙', 5), (360, '䞘', 2), (422, '乞', 3)]
    for cx, ch, c in data:
        r = int(14 + c * 1.0)
        d.ellipse([P(int(cx - r), int(140 - r)), P(int(cx + r), int(140 + r))], outline=ZHE if c >= 5 else INK, width=1)
        txt(d, cx, 141, ch, 12, ZHE if c >= 5 else INK)
        txt(d, cx, 140 + r + 16, '%d 字' % c, 9, FADE)
    txt(d, 132, 208, '迄：至也', 9, ZHE, anchor='mm')
    txt(d, 132, 228, '汔：水涸盡', 9, INK, anchor='mm')
    txt(d, 216, 208, '訖：止也', 9, ZHE, anchor='mm')
    txt(d, 216, 228, '吃：語難', 9, INK, anchor='mm')
    txt(d, 292, 208, '疙：癡皃', 9, ZHE, anchor='mm')
    txt(d, 360, 208, '䞘：行皃', 9, INK, anchor='mm')
    txt(d, 422, 208, '乞：求也', 9, INK, anchor='mm')
    txt(d, 290, 270, '至者迄　止者訖　求者乞　一韻兩「到底」', 10, INK)
    txt(d, 572, 96, '五戶　二十四字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '迄九　訖五　疙五', 9, INK, anchor='lm')
    txt(d, 572, 144, '䞘二　乞三', 9, INK, anchor='lm')
    txt(d, 572, 168, '五切語皆落本韻', 9, FADE, anchor='lm')
    txt(d, 572, 192, '釳：防釳　廣三寸', 9, INK, anchor='lm')
    txt(d, 572, 216, '契：契丹夷名', 9, INK, anchor='lm')
    txt(d, 572, 240, '肸：肸蠁', 9, INK, anchor='lm')
    txt(d, 572, 264, '莔：孫休長子字', 9, FADE, anchor='lm')
    txt(d, 300, 316, '迄訖疙䞘乞　五戶二十四字', 9, FADE)
    txt(d, 300, 340, '至者迄　止者訖', 9, FADE)
    txt(d, 300, 364, '迄者，至也', 11, INK)
    caption(d, 692, 46, '廣韻卷五　迄第九')
    seal(d, 690, 330)


def sc_yue188(d):
    """188 月第十（入聲·與沒同用）：十六户百二十字。"""
    txt(d, 300, 26, '廣韻卷五　月第十（入聲）　與沒同用　十六戶　百二十字', 13, FADE)
    data = [11,14,16,19,4,13,3,6,5,6,5,5,6,5,1,1]
    heads = ['月','伐','越','厥','□','□','闕','髮','韤','□','謁','歇','訐','□','㤄','钀']
    labs = {0: '月', 1: '伐', 2: '越', 3: '厥'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 118 + col * 61, 114 + row * 62
        r = int(10 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 7, ZHE if i in labs else INK)
    txt(d, 572, 96, '十六戶　百二十字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '厥十九　越十六　伐十四', 8, INK, anchor='lm')
    txt(d, 572, 144, '其月切戶十三　月十一', 8, INK, anchor='lm')
    txt(d, 572, 168, '月者尺也　紀度成數', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '伐：征也　斬木也　自矜', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '罰：网言為詈　刀詈為罰', 9, INK, anchor='lm')
    txt(d, 572, 240, '闕：中央闕然為道也', 9, INK, anchor='lm')
    txt(d, 572, 264, '蟨為蛩蛩取食', 9, FADE, anchor='lm')
    txt(d, 300, 310, '月伐越厥□□闕髮韤□謁歇訐□㤄钀　十六戶百二十字', 8, FADE)
    txt(d, 300, 334, '「其月切」前脫圈，據切語分出', 9, FADE)
    txt(d, 300, 362, '月者，尺也', 11, INK)
    caption(d, 692, 46, '廣韻卷五　月第十')
    seal(d, 690, 330)


def sc_mo189(d):
    """189 沒第十一（入聲·與月同用）：二十户百七十八字。"""
    txt(d, 300, 26, '廣韻卷五　沒第十一（入聲）　與月同用　二十戶　百七十八字', 13, FADE)
    data = [6,1,16,23,4,6,14,9,17,16,5,5,15,5,7,5,6,5,10,3]
    heads = ['沒','□','骨','勃','咄','宊','突','□','忽','兀','䪬','□','窟','訥','窣','猝','捽','麧','搰','卒']
    labs = {0:'沒', 2:'骨', 3:'勃', 8:'忽', 9:'兀'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 60, 104 + row * 44
        r = int(9 + math.sqrt(c) * 0.8)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 7, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十戶　百七十八字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '勃二十三　忽·骨·兀十六', 8, INK, anchor='lm')
    txt(d, 572, 144, '窟十五　突十四', 8, INK, anchor='lm')
    txt(d, 572, 168, '沒：沈也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '骨：肉之覈也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '突：犬从穴中暫出', 9, INK, anchor='lm')
    txt(d, 572, 240, '忽：十蠶為一忽', 9, INK, anchor='lm')
    txt(d, 572, 264, '笏：天子玉 士木', 9, FADE, anchor='lm')
    txt(d, 300, 306, '沒□骨勃咄宊突□忽兀䪬□窟訥窣猝捽麧搰卒', 8, FADE)
    txt(d, 300, 330, '二十戶百七十八字', 9, FADE)
    txt(d, 300, 358, '沒者，沈也', 11, INK)
    caption(d, 692, 46, '廣韻卷五　沒第十一')
    seal(d, 690, 330)


def sc_he190(d):
    """190 曷第十二（入聲·與末同用）：十五户百二十二字。"""
    txt(d, 300, 26, '廣韻卷五　曷第十二（入聲）　與末同用　十五戶　百二十二字', 13, FADE)
    data = [11,8,10,13,11,16,8,2,4,13,10,9,3,3,1]
    heads = ['曷','䫘','怛','闥','遏','剌','渴','達','巀','嶭','葛','躠','攃','捺','䔾']
    labs = {0:'曷', 3:'闥', 5:'剌', 10:'葛'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 5, i // 5
        cx, cy = 134 + col * 72, 114 + row * 66
        r = int(13 + math.sqrt(c) * 0.9)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 8, ZHE if i in labs else INK)
    txt(d, 572, 96, '十五戶　百二十二字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '剌十六　闥·嶭十三', 8, INK, anchor='lm')
    txt(d, 572, 144, '遏·曷各十一　葛十', 8, INK, anchor='lm')
    txt(d, 572, 168, '曷：何也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '褐：編枲襪　短衣', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '鶡：鳥似雞 鬬至死', 9, INK, anchor='lm')
    txt(d, 572, 240, '妲：妲己 紂妃', 9, INK, anchor='lm')
    txt(d, 572, 264, '薩：普濟衆生', 9, FADE, anchor='lm')
    txt(d, 300, 306, '曷䫘怛闥遏剌渴達巀嶭葛躠攃捺䔾　十五戶', 9, FADE)
    txt(d, 300, 330, '「何也」二字居首　「普濟」居末', 9, FADE)
    txt(d, 300, 358, '曷者，何也', 11, INK)
    caption(d, 692, 46, '廣韻卷五　曷第十二')
    seal(d, 690, 330)


def sc_mo191(d):
    """191 末第十三（入聲·與曷同用）：十八户百七十字。"""
    txt(d, 300, 26, '廣韻卷五　末第十三（入聲）　與曷同用　十八戶　百七十字', 13, FADE)
    data = [27,1,1,16,6,21,6,8,8,8,9,3,13,5,5,8,2,25]
    heads = ['末','枂','柮','撥','□','括','闊','活','奪','豁','斡','繓','鏺','侻','捋','掇','撮','跋']
    labs = {0:'末', 3:'撥', 5:'括', 17:'跋'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 108 + row * 56
        r = int(10 + math.sqrt(c) * 0.9)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 7, ZHE if i in labs else INK)
    txt(d, 572, 96, '十八戶　百七十字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '末二十七　跋二十五', 8, INK, anchor='lm')
    txt(d, 572, 144, '括二十一　撥十六　鏺十三', 8, INK, anchor='lm')
    txt(d, 572, 168, '末：木上也　無也　弱也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '撥：理也 絶也 除也', 9, INK, anchor='lm')
    txt(d, 572, 216, '撮：四圭為撮', 9, INK, anchor='lm')
    txt(d, 572, 240, '妭：所居天不雨', 9, FADE, anchor='lm')
    txt(d, 572, 264, '胈：禹腓無胈', 9, FADE, anchor='lm')
    txt(d, 300, 306, '末枂柮撥□括闊活奪豁斡繓鏺侻捋掇撮跋　十八戶', 8, FADE)
    txt(d, 300, 330, '百七十字　末二十七為最大', 9, FADE)
    txt(d, 300, 358, '末者，木上也', 11, INK)
    caption(d, 692, 46, '廣韻卷五　末第十三')
    seal(d, 690, 330)


def sc_xia192(d):
    """192 黠第十四（入聲·與鎋同用）：二十一户百二十四字。"""
    txt(d, 300, 26, '廣韻卷五　黠第十四（入聲）　與鎋同用　二十一戶　百二十四字', 13, FADE)
    data = [4,6,3,12,8,10,5,6,4,7,3,18,10,7,7,2,3,3,1,4,1]
    heads = ['黠','札','拔','□','滑','八','窡','婠','豽','□','劀','戛','軋','殺','㑻','傄','痆','□','䯇','汃','茁']
    labs = {0:'黠', 1:'札', 11:'戛', 12:'軋'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 60, 104 + row * 50
        r = int(9 + math.sqrt(c) * 0.9)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 7, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十一戶　百二十四字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '戛十八　□十二　軋·八各十', 8, INK, anchor='lm')
    txt(d, 572, 144, '滑八　札·殺·㑻各七', 8, INK, anchor='lm')
    txt(d, 572, 168, '黠：黠慧 又堅黑', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '札：編之如櫛齒相比', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '察：説文覆也', 9, INK, anchor='lm')
    txt(d, 572, 240, '豽：似狸 善捕鼠', 9, FADE, anchor='lm')
    txt(d, 572, 264, '軋：車輾也', 9, FADE, anchor='lm')
    txt(d, 300, 306, '黠札拔□滑八窡婠豽□劀戛軋殺㑻傄痆□䯇汃茁', 8, FADE)
    txt(d, 300, 330, '二十一戶百二十四字　戛十八大', 9, FADE)
    txt(d, 300, 358, '黠者，慧而堅黑', 11, INK)
    caption(d, 692, 46, '廣韻卷五　黠第十四')
    seal(d, 690, 330)


def sc_xia193(d):
    """193 鎋第十五（入聲·與黠同用）：二十一户八十一字。"""
    txt(d, 300, 26, '廣韻卷五　鎋第十五（入聲）　與黠同用　二十一戶　八十一字', 13, FADE)
    data = [15,5,4,2,4,5,1,5,7,2,3,1,4,2,4,3,2,4,3,4,1]
    heads = ['鎋','□','齾','刹','□','瞎','獺','刮','頢','䫄','鵽','刷','刖','䵵','礣','妠','捌','□','□','哳','□']
    labs = {0:'鎋', 7:'刮', 10:'鵽', 19:'哳'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 60, 104 + row * 50
        r = int(8 + math.sqrt(c) * 1.1)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 7, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十一戶　八十一字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '鎋十五　頢七　刮·瞎各五', 8, INK, anchor='lm')
    txt(d, 572, 144, '齾·刖·礣·哳各四', 8, INK, anchor='lm')
    txt(d, 572, 168, '鎋：車軸頭鐵', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '舝·轄：上同', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '齾：器缺', 9, INK, anchor='lm')
    txt(d, 572, 240, '瞎：一目盲', 9, FADE, anchor='lm')
    txt(d, 572, 264, '鵽：鼠脚無後指', 9, FADE, anchor='lm')
    txt(d, 300, 306, '鎋□齾刹□瞎獺刮頢䫄鵽刷刖䵵礣妠捌□□哳□', 8, FADE)
    txt(d, 300, 330, '二十一戶八十一字　鎋十五最巨', 9, FADE)
    txt(d, 300, 358, '鎋者，貫轂而制', 11, INK)
    caption(d, 692, 46, '廣韻卷五　鎋第十五')
    seal(d, 690, 330)


def sc_xie194(d):
    """194 屑第十六（入聲·與薛同用）：二十四户二百九十字。"""
    txt(d, 300, 26, '廣韻卷五　屑第十六（入聲）　與薛同用　二十四戶　二百九十字', 13, FADE)
    data = [12,8,15,14,12,4,26,4,6,35,8,21,12,7,15,23,9,6,9,6,10,14,7,7]
    heads = ['屑','切','結','節','血','闋','玦','穴','抉','姪','鐵','纈','湼','□','齧','蔑','㢼','噎','猰','㚛','撆','蹩','窒','□']
    labs = {0:'屑', 6:'玦', 9:'姪', 10:'鐵'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 120 + col * 60, 104 + row * 50
        r = int(8 + math.sqrt(c) * 1.0)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 7, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十四戶　二百九十字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '姪三十五　玦二十六', 8, INK, anchor='lm')
    txt(d, 572, 144, '蔑二十三　纈二十一', 8, INK, anchor='lm')
    txt(d, 572, 168, '屑：屑屑 清敬顧勞', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '玦：環有缺 與之訣別', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '節：説文竹約也', 9, INK, anchor='lm')
    txt(d, 572, 240, '鐵：黑金 齧鐵之獸', 9, FADE, anchor='lm')
    txt(d, 572, 264, '蔑：勞目無精', 9, FADE, anchor='lm')
    txt(d, 96, 306, '屑切結節血闋玦穴抉姪鐵纈湼□齧蔑㢼噎猰㚛撆蹩窒□', 8, FADE, anchor='lm')
    txt(d, 300, 330, '二十四戶二百九十字　姪三十五最巨', 9, FADE)
    txt(d, 300, 358, '屑者，碎於動；玦者，缺於環', 11, INK)
    caption(d, 692, 46, '廣韻卷五　屑第十六')
    seal(d, 690, 330)


def sc_xue195(d):
    """195 薛第十七（入聲·與屑同用）：四十八户二百四十二字。"""
    txt(d, 300, 26, '廣韻卷五　薛第十七（入聲）　與屑同用　四十八戶　二百四十二字', 12, FADE)
    data = [19,22,5,15,2,9,4,1,12,2,5,7,1,3,4,1,7,2,1,5,1,11,2,15,13,4,2,5,5,4,6,2,1,6,1,5,2,4,8,1,2,7,2,1,1,2,1,1]
    heads = ['薛','列','哲','傑','熱','晢','舌','折','孼','滅','朅','鷩','絶','蕝','雪','□','恱','缺','噦','爇','說','拙','歠','輟','劣','瞥','别','轍','䇷','㕞','孑','設','呐','□','妜','蹶','茁','膬','蠽','榝','焆','屮','娎','啜','㔍','㿱','掣','抴']
    labs = {0:'薛', 1:'列', 3:'傑', 23:'輟'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 100 + row * 24
        r = int(4 + math.sqrt(c) * 0.8)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6, ZHE if i in labs else INK)
    txt(d, 572, 96, '四十八戶　二百四十二字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '列二十二　薛十九', 8, INK, anchor='lm')
    txt(d, 572, 144, '傑·輟各十五　劣十三', 8, INK, anchor='lm')
    txt(d, 572, 168, '薛：國名亦姓 草也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '列：説文分解也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '雪：綏綏然下 又拭也', 9, INK, anchor='lm')
    txt(d, 572, 240, '孼：猶樹之有孼生', 9, FADE, anchor='lm')
    txt(d, 572, 264, '鋝：十一銖有奇', 9, FADE, anchor='lm')
    txt(d, 96, 306, '薛列哲傑熱晢舌折孼滅朅鷩絶蕝雪□恱缺噦爇說拙歠輟', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '劣瞥别轍䇷㕞孑設呐□妜蹶茁膬蠽榝焆屮娎啜㔍㿱掣抴', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '四十八戶二百四十二字　列二十二最巨', 9, FADE)
    txt(d, 300, 366, '薛者草而為國；列者分而成序', 11, INK)
    caption(d, 692, 46, '廣韻卷五　薛第十七')
    seal(d, 690, 330)


def sc_yao196(d):
    """196 藥第十八（入聲·與鐸同用）：二十九户一百七十三字。"""
    txt(d, 300, 26, '廣韻卷五　藥第十八（入聲）　與鐸同用　二十九戶　一百七十三字', 12, FADE)
    data = [31,9,5,16,11,4,2,4,3,6,6,1,1,7,3,10,9,4,1,4,5,11,7,1,2,5,3,1,1]
    heads = ['藥','略','腳','灼','若','綽','約','郤','虐','妁','㲋','削','斮','爵','皭','鵲','噱','嬳','縛','䂄','□','玃','芍','著','躩','戄','逽','□','謔']
    labs = {0:'藥', 3:'灼', 13:'爵', 21:'玃'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 104 + row * 36
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十九戶　百七十三字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '藥三十一　灼十六', 8, INK, anchor='lm')
    txt(d, 572, 144, '若·玃各十一　鵲十', 8, INK, anchor='lm')
    txt(d, 572, 168, '藥：治病草 醫不三世', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '爵：殷三周五 玉爵', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '腳：釋名腳，卻也', 9, INK, anchor='lm')
    txt(d, 572, 240, '妁：斟酌二姓', 9, FADE, anchor='lm')
    txt(d, 572, 264, '矍：从又持鳥', 9, FADE, anchor='lm')
    txt(d, 96, 306, '藥略腳灼若綽約郤虐妁㲋削斮爵皭鵲噱嬳縛䂄□玃', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '芍著躩戄逽□謔', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '二十九戶百七十三字　藥三十一最巨', 9, FADE)
    txt(d, 300, 366, '藥者治病草；爵者殷三周五', 11, INK)
    caption(d, 692, 46, '廣韻卷五　藥第十八')
    seal(d, 690, 330)


def sc_duo197(d):
    """197 鐸第十九（入聲·與藥同用）：二十六户二百七十字。"""
    txt(d, 300, 26, '廣韻卷五　鐸第十九（入聲）　與藥同用　二十六戶　二百七十五字', 12, FADE)
    data = [15,16,34,18,6,7,5,3,25,15,4,11,11,6,11,20,20,1,12,10,6,10,6,1,1,1]
    heads = ['鐸','莫','落','託','作','錯','各','恪','咢','□','惡','泊','□','索','涸','昨','博','諾','霍','郭','雘','穫','廓','硦','㘀','瓁']
    labs = {0:'鐸', 2:'落', 1:'莫', 16:'博'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 104 + row * 36
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十六戶　二百七十五字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '落三十四　咢二十五', 8, INK, anchor='lm')
    txt(d, 572, 144, '昨·博各二十　託十八', 8, INK, anchor='lm')
    txt(d, 572, 168, '鐸：大鈴 號令之限度', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '落：草曰零 木曰落', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '莫：日在茻中 日旦冥', 9, INK, anchor='lm')
    txt(d, 572, 240, '咢：徒擊鼓謂之咢', 9, FADE, anchor='lm')
    txt(d, 572, 264, '郭：廓落在城外', 9, FADE, anchor='lm')
    txt(d, 96, 306, '鐸莫落託作錯各恪咢□惡泊□索涸昨博', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '諾霍郭雘穫廓硦㘀瓁', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '二十六戶二百七十五字　落三十四最巨', 9, FADE)
    txt(d, 300, 366, '鐸者號令之限度；落者始終之紀', 11, INK)
    caption(d, 692, 46, '廣韻卷五　鐸第十九')
    seal(d, 690, 330)


def sc_xi198(d):
    """198 昔第二十二（入聲·與麥同用）：二十二户百九十五字。"""
    txt(d, 300, 26, '廣韻卷五　昔第二十二（入聲）　與麥同用　二十二戶　一百九十五字', 12, FADE)
    data = [14,18,8,33,16,11,7,13,7,8,6,13,9,12,2,7,4,2,1,2,1,1]
    heads = ['昔','積','益','繹','釋','尺','石','隻','擲','皵','席','籍','擗','役','瞁','辟','僻','麝','碧','彳','□','□']
    labs = {0:'昔', 3:'繹', 5:'尺', 11:'籍'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 108 + row * 44
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十二戶　一百九十五字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '繹三十三　積十八　釋十六', 8, INK, anchor='lm')
    txt(d, 572, 144, '昔十四　隻·籍各十三', 8, INK, anchor='lm')
    txt(d, 572, 168, '昔：往也 始也 一昔之期', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '尺：十粟一分 十寸一尺', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '耤：帝耤千畮 使民如借', 9, INK, anchor='lm')
    txt(d, 572, 240, '璧：外圖象天 内方象地', 9, FADE, anchor='lm')
    txt(d, 572, 264, '脊：積續骨節脉絡上下', 9, FADE, anchor='lm')
    txt(d, 96, 306, '昔積益繹釋尺石隻擲皵席籍擗', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '役瞁辟僻麝碧彳□□', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '二十二戶百九十五字　繹三十三最巨', 9, FADE)
    txt(d, 300, 366, '時不可留；度不可亂', 11, INK)
    caption(d, 692, 46, '廣韻卷五　昔第二十二')
    seal(d, 690, 330)


def sc_mai199(d):
    """199 麥第二十一（入聲·與昔同用）：二十二户百七十五字。"""
    txt(d, 300, 26, '廣韻卷五　麥第二十一（入聲）　與昔同用　二十二戶　一百七十五字', 12, FADE)
    data = [8,8,16,5,4,7,11,2,14,6,21,9,16,9,14,14,2,4,2,1,1,1]
    heads = ['麥','獲','蟈','檗','䌟','賾','責','䞰','策','礊','剨','覈','隔','摘','戹','栜','□','虉','礐','㩇','□','□']
    labs = {0:'麥', 8:'策', 10:'剨', 12:'隔'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 108 + row * 44
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十二戶　一百七十五字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '剨二十一　蟈·隔各十六', 8, INK, anchor='lm')
    txt(d, 572, 144, '責·策·栜·戹各十四', 8, INK, anchor='lm')
    txt(d, 572, 168, '麥：金王而生 火王而死', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '策：教令於上 驅策諸下', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '脈：幕絡一體 以鹹養脈', 9, INK, anchor='lm')
    txt(d, 572, 240, '冊：札一長一短 中有二編', 9, FADE, anchor='lm')
    txt(d, 572, 264, '幘：髮有巾曰幘', 9, FADE, anchor='lm')
    txt(d, 96, 306, '麥獲蟈檗䌟賾責䞰策礊剨覈', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '隔摘戹栜□虉礐㩇□□', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '二十二戶百七十五字　剨二十一最巨', 9, FADE)
    txt(d, 300, 366, '時以五行定；令以竹簡行', 11, INK)
    caption(d, 692, 46, '廣韻卷五　麥第二十一')
    seal(d, 690, 330)


def sc_xi200(d):
    """200 錫第二十三（入聲·獨用）：二十三户二百八十四字。"""
    txt(d, 300, 26, '廣韻卷五　錫第二十三（入聲）　獨用　二十三戶　二百八十四字', 12, FADE)
    data = [13,9,7,45,28,26,8,5,29,21,4,9,4,5,23,4,6,2,7,11,9,7,2]
    heads = ['錫','激','霹','靂','藶','的','檄','鷁','荻','逖','績','燩','惄','寂','覓','甓','壁','闃','郹','戚','赥','酅','□']
    labs = {0:'錫', 3:'靂', 5:'的', 16:'壁'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 108 + row * 44
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十三戶　二百八十四字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '靂四十五　荻二十九', 8, INK, anchor='lm')
    txt(d, 572, 144, '藶二十八　的二十六', 8, INK, anchor='lm')
    txt(d, 572, 168, '錫：賜也與也 鉛錫之精', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '壁：辟也 辟禦風寒', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '的：指的也 又明也', 9, INK, anchor='lm')
    txt(d, 572, 240, '績：緝也 功業也', 9, FADE, anchor='lm')
    txt(d, 572, 264, '厯：黃帝始造厯', 9, FADE, anchor='lm')
    txt(d, 96, 306, '錫激霹靂藶的檄鷁荻逖績燩惄寂', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '覓甓壁闃郹戚赥酅□', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '二十三戶二百八十四字　靂四十五最巨', 9, FADE)
    txt(d, 300, 366, '賜者與之；辟者禦之', 11, INK)
    caption(d, 692, 46, '廣韻卷五　錫第二十三')
    seal(d, 690, 330)


def sc_zhi201(d):
    """201 職第二十四（入聲·與德同用）：三十户二百六十八字。"""
    txt(d, 300, 26, '廣韻卷五　職第二十四（入聲）　與德同用　三十戶　二百六十八字', 12, FADE)
    data = [9,4,9,14,2,2,11,8,10,5,4,1,6,6,17,15,1,11,34,16,10,14,14,13,11,8,5,3,2,1]
    heads = ['職','直','力','敇','陟','食','息','寔','識','赩','崱','極','匿','測','憶','色','䩯','殛','弋','即','逼','域','洫','堛','稄','愎','嶷','堲','割','䁇']
    labs = {0:'職', 5:'食', 15:'色', 18:'弋'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 100 + row * 40
        r = int(5 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6, ZHE if i in labs else INK)
    txt(d, 572, 96, '三十戶　二百六十八字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '弋三十四　憶十七　即十六', 8, INK, anchor='lm')
    txt(d, 572, 144, '色十五　敇·域·洫各十四', 8, INK, anchor='lm')
    txt(d, 572, 168, '職：主也 常也 記微也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '嗇：來者㐭而藏之', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '食：黃帝釜甑 火食道成', 9, INK, anchor='lm')
    txt(d, 572, 240, '稷：五穀總名 社稷之神', 9, FADE, anchor='lm')
    txt(d, 572, 264, '極：説文棟也 至也終也', 9, FADE, anchor='lm')
    txt(d, 96, 306, '職直力敇陟食息寔識赩崱極匿測憶色', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '殛弋即逼域洫堛稄愎嶷堲割䁇', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '三十戶二百六十八字　弋三十四最巨', 9, FADE)
    txt(d, 300, 366, '記則不亂；藏則不匱', 11, INK)
    caption(d, 692, 46, '廣韻卷五　職第二十四')
    seal(d, 690, 330)


def sc_de202(d):
    """202 德第二十五（入聲·與職同用）：二十一户百一十二字。"""
    txt(d, 300, 26, '廣韻卷五　德第二十五（入聲）　與職同用　二十一戶　一百一十二字', 12, FADE)
    data = [9,3,12,6,5,9,3,12,7,5,7,13,5,1,1,3,2,3,3,2,1]
    heads = ['德','則','勒','忒','刻','特','黑','墨','賊','塞','北','菔','或','國','劾','䘅','餩','裓','覆','□','摵']
    labs = {0:'德', 7:'墨', 12:'或', 13:'國'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 104 + row * 48
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十一戶　一百一十二字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '菔十三　勒·墨各十二', 8, INK, anchor='lm')
    txt(d, 572, 144, '德·特各九　賊·北各七', 8, INK, anchor='lm')
    txt(d, 572, 168, '德：惠也 升也 福也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '或：不定也 疑也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '國：邦國也 太公之後', 9, INK, anchor='lm')
    txt(d, 572, 240, '勒：石虎諱勒 呼馬勒為轡', 9, FADE, anchor='lm')
    txt(d, 572, 264, '蜮：三足含沙 以氣射人', 9, FADE, anchor='lm')
    txt(d, 96, 306, '德則勒忒刻特黑墨賊塞北菔或國', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '劾䘅餩裓覆□摵', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '二十一戶百一十二字　菔十三最巨', 9, FADE)
    txt(d, 300, 366, '得則行之；域則國之', 11, INK)
    caption(d, 692, 46, '廣韻卷五　德第二十五')
    seal(d, 690, 330)


def sc_ji203(d):
    """203 緝第二十六（入聲·獨用）：三十户百六十四字。"""
    txt(d, 300, 26, '廣韻卷五　緝第二十六（入聲）　獨用　三十戶　一百六十四字', 12, FADE)
    data = [6,4,6,13,9,2,2,3,11,7,6,4,9,11,2,3,5,8,12,9,8,3,2,4,5,2,1,2,1,4]
    heads = ['緝','十','執','習','集','入','揖','溼','㗱','及','蟄','縶','立','急','岌','泣','□','歰','吸','戢','邑','湁','熠','煜','孨','霵','□','鵖','卙','㞚']
    labs = {0:'緝', 3:'習', 4:'集', 20:'邑'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 100 + row * 40
        r = int(5 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6, ZHE if i in labs else INK)
    txt(d, 572, 96, '三十戶　一百六十四字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '習十三　吸·急·㗱各十一', 8, INK, anchor='lm')
    txt(d, 572, 144, '集·立·戢各九　歰·邑各八', 8, INK, anchor='lm')
    txt(d, 572, 168, '集：羣烏駐木上', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '邑：四井為邑', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '習：説文數飛也', 9, INK, anchor='lm')
    txt(d, 572, 240, '執：説文捕辠人也', 9, FADE, anchor='lm')
    txt(d, 572, 264, '級：絲次序也 拾級聚足', 9, FADE, anchor='lm')
    txt(d, 96, 306, '緝十執習集入揖溼㗱及蟄縶立急岌泣', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '歰吸戢邑湁熠煜孨霵鵖卙㞚', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '三十戶百六十四字　習十三最巨', 9, FADE)
    txt(d, 300, 366, '聚而不亂；分而不散', 11, INK)
    caption(d, 692, 46, '廣韻卷五　緝第二十六')
    seal(d, 690, 330)


def sc_he204(d):
    """204 合第二十七（入聲·與盍同用）：十七户百六十七字。"""
    txt(d, 300, 26, '廣韻卷五　合第二十七（入聲）　與盍同用　十七戶　一百六十七字', 12, FADE)
    data = [11,19,12,11,18,22,7,10,11,8,7,13,4,10,2,1,1]
    heads = ['合','閤','答','趿','沓','錔','雜','帀','拉','納','溘','姶','欱','㬎','䟃','遪','唈']
    labs = {0:'合', 6:'雜', 7:'帀', 13:'㬎'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 112 + row * 56
        r = int(6 + math.sqrt(c) * 0.8)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '十七戶　一百六十七字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '錔二十二　閤十九　沓十八', 8, INK, anchor='lm')
    txt(d, 572, 144, '姶十三　答十二　合·趿·拉十一', 8, INK, anchor='lm')
    txt(d, 572, 168, '合：六合 天地四方對也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '雜：五綵相合 帀而集也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '帀：遍也 周也', 9, INK, anchor='lm')
    txt(d, 572, 240, '㬎：日中見絲', 9, FADE, anchor='lm')
    txt(d, 572, 264, '錔：器物錔頭', 9, FADE, anchor='lm')
    txt(d, 96, 306, '合閤答趿沓錔雜帀拉納溘姶欱㬎', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '䟃遪唈', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '十七戶百六十七字　錔二十二最巨', 9, FADE)
    txt(d, 300, 366, '聚而不雜；周而不漏', 11, INK)
    caption(d, 692, 46, '廣韻卷五　合第二十七')
    seal(d, 690, 330)


def sc_he205(d):
    """205 盍第二十八（入聲·與合同用）：十六户百五字。"""
    txt(d, 300, 26, '廣韻卷五　盍第二十八（入聲）　與合同用　十六戶　一百零五字', 12, FADE)
    data = [10,14,11,19,3,3,10,7,2,2,8,6,4,3,2,1]
    heads = ['盍','臘','㿴','榻','□','魶','蹋','□','儑','䪞','䫦','榼','鰪','囃','砝','譫']
    labs = {0:'盍', 1:'臘', 3:'榻', 11:'榼'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 112 + row * 56
        r = int(6 + math.sqrt(c) * 0.8)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '十六戶　一百零五字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '榻十九　臘十四　㿴十一', 8, INK, anchor='lm')
    txt(d, 572, 144, '盍·蹋各十　䫦八　榼六', 8, INK, anchor='lm')
    txt(d, 572, 168, '盍：何不也 覆也 合也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '塔：浮圖也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '闔：門扇也 一曰閉也', 9, INK, anchor='lm')
    txt(d, 572, 240, '嗑：噬嗑，卦名', 9, FADE, anchor='lm')
    txt(d, 572, 264, '榼：酒器也', 9, FADE, anchor='lm')
    txt(d, 96, 306, '盍臘㿴榻□魶蹋□儑䪞䫦榼', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '鰪囃砝譫', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '十六戶百零五字　榻十九最巨', 9, FADE)
    txt(d, 300, 366, '覆者蔽其上；閉者守其內', 11, INK)
    caption(d, 692, 46, '廣韻卷五　盍第二十八')
    seal(d, 690, 330)


def sc_mo206(d):
    """206 陌第二十（入聲·與麥昔同用）：三十户百八十四字。"""
    txt(d, 300, 26, '廣韻卷五　陌第二十（入聲）　與麥昔同用　三十戶　一百八十四字', 12, FADE)
    data = [18,11,5,8,6,8,6,3,2,8,5,7,6,6,4,2,1,7,1,10,5,4,14,8,13,5,5,2,2,2]
    heads = ['陌','磔','白','伯','劇','㦸','索','柵','嚄','嘖','齚','隙','額','逆','客','啞','虩','□','䪝','拍','赫','垎','格','謋','宅','虢','擭','蹃','□','欂']
    labs = {0:'陌', 2:'白', 22:'格', 24:'宅'}
    box(d, 96, 84, 452, 292, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 100 + row * 40
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6, ZHE if i in labs else INK)
    txt(d, 572, 96, '三十戶　一百八十四字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '陌十八　格十四　宅十三', 8, INK, anchor='lm')
    txt(d, 572, 144, '磔十一　拍十　白八', 8, INK, anchor='lm')
    txt(d, 572, 168, '陌：阡陌，東西為陌', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '宅：託也；擇也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '逆：迎也 郤也 亂也', 9, INK, anchor='lm')
    txt(d, 572, 240, '貘：食鐵獸，似熊', 9, FADE, anchor='lm')
    txt(d, 96, 308, '陌磔白伯劇㦸索柵嚄嘖齚隙額逆客啞', 7.5, FADE, anchor='lm')
    txt(d, 96, 324, '虩□䪝拍赫垎格謋宅虢擭蹃□欂', 7.5, FADE, anchor='lm')
    txt(d, 300, 346, '三十戶百八十四字　陌十八最巨', 9, FADE)
    txt(d, 300, 368, '陌以界田，宅以托身', 11, INK)
    caption(d, 692, 46, '廣韻卷五　陌第二十')
    seal(d, 690, 330)


def sc_ye207(d):
    """207 葉第二十九（入聲·與怗同用）：二十一户百六十四字。"""
    txt(d, 300, 26, '廣韻卷五　葉第二十九（入聲）　與怗同用　二十一戶　一百六十四字', 12, FADE)
    data = [10,11,8,4,22,8,3,4,16,9,5,12,10,6,5,8,7,1,6,2,7]
    heads = ['葉','接','攝','涉','獵','捷','䐑','㪑','聶','謵','讘','讋','妾','鍤','衱','輒','曄','□','萐','□','魘']
    labs = {0:'葉', 3:'涉', 4:'獵', 12:'妾'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 108 + row * 44
        r = int(6 + math.sqrt(c) * 0.7)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '二十一戶　一百六十四字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '獵二十二　聶十六　讋十二', 8, INK, anchor='lm')
    txt(d, 572, 144, '接十一　葉·妾各十', 8, INK, anchor='lm')
    txt(d, 572, 168, '葉：枝葉；又姓', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '涉：徒行渡水也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '獵：為田除害', 9, INK, anchor='lm')
    txt(d, 572, 240, '妾：不聘', 9, FADE, anchor='lm')
    txt(d, 96, 306, '葉接攝涉獵捷䐑㪑聶謵讘讋妾鍤', 7.5, FADE, anchor='lm')
    txt(d, 96, 322, '衱輒曄□萐□魘', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '二十一戶百六十四字　獵二十二最巨', 9, FADE)
    txt(d, 300, 366, '葉薄而相覆，涉淺而能過', 11, INK)
    caption(d, 692, 46, '廣韻卷五　葉第二十九')
    seal(d, 690, 330)


def sc_tie208(d):
    """208 怗第三十（入聲·與葉同用）：十三户百二十四字。"""
    txt(d, 300, 26, '廣韻卷五　怗第三十（入聲）　與葉同用　十三戶　一百二十四字', 12, FADE)
    data = [11,10,9,8,30,15,16,4,12,1,3,4,1]
    heads = ['怗','協','頰','愜','牒','苶','燮','㼲','聑','䕹','浹','弽','䢡']
    labs = {0:'怗', 1:'協', 4:'牒', 6:'燮'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 112 + row * 56
        r = int(6 + math.sqrt(c) * 0.8)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '十三戶　一百二十四字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '牒三十　燮十六　苶十五', 8, INK, anchor='lm')
    txt(d, 572, 144, '聑十二　怗·協各十', 8, INK, anchor='lm')
    txt(d, 572, 168, '怗：安也 服也 靜也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '協：和也 合也；劦同力', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '貼：以物質錢也', 9, INK, anchor='lm')
    txt(d, 572, 240, '曡：三日得其宜乃行', 9, FADE, anchor='lm')
    txt(d, 96, 306, '怗協頰愜牒苶燮㼲聑䕹浹弽䢡', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '十三戶百二十四字　牒三十最巨', 9, FADE)
    txt(d, 300, 366, '怗以服人，協以同力', 11, INK)
    caption(d, 692, 46, '廣韻卷五　怗第三十')
    seal(d, 690, 330)


def sc_qia209(d):
    """209 洽第三十一（入聲·與狎同用）：十三户八十六字。"""
    txt(d, 300, 26, '廣韻卷五　洽第三十一（入聲）　與狎同用　十三戶　八十六字', 12, FADE)
    data = [14,10,6,15,6,10,4,4,7,3,4,1,2]
    heads = ['洽','恰','□','夾','眨','插','㘝','䶎','霎','劄','□','䀴','□']
    labs = {0:'洽', 1:'恰', 3:'夾', 5:'插'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 6, i // 6
        cx, cy = 122 + col * 60, 112 + row * 56
        r = int(6 + math.sqrt(c) * 0.8)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 6.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '十三戶　八十六字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '夾十五　洽十四　恰·插各十', 8, INK, anchor='lm')
    txt(d, 572, 144, '霎七　眨·□各六', 8, INK, anchor='lm')
    txt(d, 572, 168, '洽：和也 合也 霑也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '帢：弁缺四角，魏武製', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '夾：持也', 9, INK, anchor='lm')
    txt(d, 572, 240, '萐莆：不摇自扇飲食', 9, FADE, anchor='lm')
    txt(d, 96, 306, '洽恰□夾眨插㘝䶎霎劄□䀴□', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '十三戶八十六字　夾十五最巨', 9, FADE)
    txt(d, 300, 366, '洽者水之合，帢者帛之儉', 11, INK)
    caption(d, 692, 46, '廣韻卷五　洽第三十一')
    seal(d, 690, 330)


def sc_xia210(d):
    """210 狎第三十二（入聲·與業同用）：六户三十五字，全书户数最少之韵。"""
    txt(d, 300, 26, '廣韻卷五　狎第三十二（入聲）　與業同用　六戶　三十五字', 12, FADE)
    data = [11,6,6,10,8,4]
    heads = ['狎','□','鴨','甲','翣','呷']
    labs = {0:'狎', 3:'甲', 4:'翣'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 3, i // 3
        cx, cy = 170 + col * 110, 148 + row * 96
        r = int(14 + math.sqrt(c) * 1.2)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 9, ZHE if i in labs else INK)
    txt(d, 572, 96, '六戶　三十五字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '狎十一　甲十　翣八', 8, INK, anchor='lm')
    txt(d, 572, 144, '□·鴨各六　呷四', 8, INK, anchor='lm')
    txt(d, 572, 168, '狎：犬可習也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '柙：藏虎兕之檻', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '甲：甲兵 鎧 甲子', 9, INK, anchor='lm')
    txt(d, 572, 240, '翣：天子八 諸侯六', 9, FADE, anchor='lm')
    txt(d, 96, 306, '狎□鴨甲翣呷　六戶撐一韻', 8, FADE, anchor='lm')
    txt(d, 300, 344, '六戶三十五字　全書最少之韻', 9, FADE)
    txt(d, 300, 366, '狎者習之近，翣者禮之等', 11, INK)
    caption(d, 692, 46, '廣韻卷五　狎第三十二')
    seal(d, 690, 330)


def sc_ye211(d):
    """211 業第三十三（入聲·與乏同用）：七户六十三字。"""
    txt(d, 300, 26, '廣韻卷五　業第三十三（入聲）　與乏同用　七戶　六十三字', 12, FADE)
    data = [15,9,9,9,14,5,2]
    heads = ['業','脅','怯','劫','腌','跲','殜']
    labs = {0:'業', 1:'脅', 3:'劫'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 3, i // 3
        cx, cy = 170 + col * 110, 128 + row * 80
        r = int(13 + math.sqrt(c) * 1.1)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 8.5, ZHE if i in labs else INK)
    txt(d, 572, 96, '七戶　六十三字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '業十五　腌十四', 8, INK, anchor='lm')
    txt(d, 572, 144, '脅·怯·劫各九　跲五', 8, INK, anchor='lm')
    txt(d, 572, 168, '業：大版，飾縣鍾鼓', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '劫：以力脅止曰劫', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '腌：鹽漬魚也', 9, INK, anchor='lm')
    txt(d, 572, 240, '蜐：形如龜脚', 9, FADE, anchor='lm')
    txt(d, 96, 306, '業脅怯劫腌跲殜　七戶六十三字', 7.5, FADE, anchor='lm')
    txt(d, 300, 344, '七戶六十三字　業十五最巨', 9, FADE)
    txt(d, 300, 366, '業者架也，劫者止也', 11, INK)
    caption(d, 692, 46, '廣韻卷五　業第三十三')
    seal(d, 690, 330)


def sc_fa212(d):
    """212 乏第三十四（入聲·與業同用）：六户十二字，全书最后一韵。"""
    txt(d, 300, 26, '廣韻卷五　乏第三十四（入聲）　與業同用　六戶　十二字　全書末韻', 12, FADE)
    data = [3,2,1,2,3,1]
    heads = ['乏','法','□','猲','䎎','□']
    labs = {0:'乏', 1:'法'}
    box(d, 96, 86, 452, 290, w=1.4)
    for i, c in enumerate(data):
        col, row = i % 3, i // 3
        cx, cy = 170 + col * 110, 146 + row * 96
        r = int(15 + math.sqrt(c) * 1.2)
        d.ellipse([P(int(cx - r), int(cy - r)), P(int(cx + r), int(cy + r))],
                  outline=ZHE if i in labs else INK, width=1)
        txt(d, cx, cy + 1, heads[i], 9, ZHE if i in labs else INK)
    txt(d, 572, 96, '六戶　十二字', 9, ZHE, anchor='lm')
    txt(d, 572, 120, '乏三　䎎三　法·猲各二', 8, INK, anchor='lm')
    txt(d, 572, 144, '二百六韻之末', 9, ZHE, anchor='lm')
    txt(d, 572, 168, '乏：匱也', 9, ZHE, anchor='lm')
    txt(d, 572, 192, '法：則也 數也 常也', 9, ZHE, anchor='lm')
    txt(d, 572, 216, '灋：从水 从廌 从去', 9, INK, anchor='lm')
    txt(d, 572, 240, '猲：恐受財', 9, FADE, anchor='lm')
    txt(d, 96, 306, '乏法□猲䎎□　全書最小之韻', 8, FADE, anchor='lm')
    txt(d, 300, 344, '二百六韻至此收束　共二百十二課', 9, FADE)
    txt(d, 300, 366, '乏以終韻，法以立人', 11, INK)
    caption(d, 692, 46, '廣韻卷五　乏第三十四')
    seal(d, 690, 330)


SCENES = {1: sc_qie, 2: sc_ershiba, 3: sc_jium, 4: sc_wushi, 5: sc_liushi, 6: sc_sanse, 7: sc_jingwei, 8: sc_dong, 9: sc_dong2, 10: sc_zhong, 11: sc_jiang, 12: sc_zhi, 13: sc_zhi2, 14: sc_zhi3, 15: sc_wei, 16: sc_yu, 17: sc_yu2, 18: sc_mu, 19: sc_qi, 20: sc_jia, 21: sc_jie, 22: sc_hui, 23: sc_hai, 24: sc_zhen, 25: sc_zhun, 26: sc_zhen19, 27: sc_wen, 28: sc_xin, 29: sc_yuan, 30: sc_hun, 31: sc_hen, 32: sc_han, 33: sc_huan, 34: sc_shan27, 35: sc_shan28, 36: sc_xian2, 37: sc_xian1, 38: sc_xiao3, 39: sc_xiao4, 40: sc_yao5, 41: sc_hao6, 42: sc_ge7, 43: sc_ge8, 44: sc_ma9, 45: sc_yang10, 46: sc_tang11, 47: sc_geng12, 48: sc_qing13, 49: sc_qing15, 50: sc_zheng16, 51: sc_deng17, 52: sc_you18, 53: sc_hou19, 54: sc_you20, 55: sc_qin21, 56: sc_tan22, 57: sc_tan23, 58: sc_yan24, 59: sc_tian25, 60: sc_xian26, 61: sc_xian27, 62: sc_yan28, 63: sc_fan29, 64: sc_dong1, 65: sc_zhong2, 66: sc_jiang3, 67: sc_zhi4, 68: sc_zhi5, 69: sc_zhi6, 70: sc_wei7, 71: sc_yu8, 72: sc_yu9, 73: sc_lao10, 74: sc_ji11, 75: sc_xie12, 76: sc_hai13, 77: sc_hui14, 78: sc_hai15, 79: sc_zhen16, 80: sc_zhun17, 81: sc_wen18, 82: sc_yin19, 83: sc_ruan20, 84: sc_hun21, 85: sc_hen22, 86: sc_han23, 87: sc_huan24, 88: sc_shan25, 89: sc_chan26, 90: sc_xian27, 91: sc_mian28, 92: sc_xiao29, 93: sc_xiao30, 94: sc_qiao31, 95: sc_hao32, 96: sc_ge33, 97: sc_guo34, 98: sc_ma35, 99: sc_yang36, 100: sc_dang37, 101: sc_geng38, 102: sc_geng39, 103: sc_jing40, 104: sc_jiong41, 105: sc_zheng42, 106: sc_deng43, 107: sc_you44, 108: sc_hou45, 109: sc_you46, 110: sc_you47, 111: sc_gan48, 112: sc_gan49, 113: sc_yan50, 114: sc_tian51, 115: sc_yan52, 116: sc_xian53, 117: sc_kan54, 118: sc_fan55, 119: sc_song1, 120: sc_song2, 121: sc_yong3, 122: sc_jiang4, 123: sc_zhi5, 124: sc_zhi6, 125: sc_zhi7, 126: sc_wei8, 127: sc_yu9, 128: sc_yu10, 129: sc_mu11, 130: sc_ji12, 131: sc_ji13, 132: sc_tai14, 133: sc_gua15, 134: sc_guai16, 135: sc_kuai17, 136: sc_dui18, 137: sc_dai19, 138: sc_fei20, 139: sc_zhen21, 140: sc_zhun22, 141: sc_wen23, 142: sc_xin24, 143: sc_yuan25, 144: sc_hun26, 145: sc_hen27, 146: sc_han28, 147: sc_huan29, 148: sc_jian30, 149: sc_jian31, 150: sc_xian32, 151: sc_xian33, 152: sc_xiao34, 153: sc_xiao35, 154: sc_xiao36, 155: sc_hao37, 156: sc_ge38, 157: sc_guo39, 158: sc_ma40, 159: sc_yang41, 160: sc_dang42, 161: sc_ying43, 162: sc_zheng44, 163: sc_jing45, 164: sc_jing46, 165: sc_zheng47, 166: sc_deng48, 167: sc_you49, 168: sc_hou50, 169: sc_you51, 170: sc_qin52, 171: sc_kan53, 172: sc_kan54, 173: sc_yan55, 174: sc_tian56, 175: sc_yan57, 176: sc_xian58, 177: sc_jian59, 178: sc_fan60, 179: sc_wu179, 180: sc_wo180, 181: sc_zhu181, 182: sc_jue182, 183: sc_zhi183, 184: sc_shu184, 185: sc_zhi185, 186: sc_wu186, 187: sc_qi187, 188: sc_yue188, 189: sc_mo189, 190: sc_he190, 191: sc_mo191, 192: sc_xia192, 193: sc_xia193, 194: sc_xie194, 195: sc_xue195, 196: sc_yao196, 197: sc_duo197, 198: sc_xi198, 199: sc_mai199, 200: sc_xi200, 201: sc_zhi201, 202: sc_de202, 203: sc_ji203, 204: sc_he204, 205: sc_he205, 206: sc_mo206, 207: sc_ye207, 208: sc_tie208, 209: sc_qia209, 210: sc_xia210, 211: sc_ye211, 212: sc_fa212}


def build(n):
    img, d = canvas()
    SCENES[n](d)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03da-tu1.jpg' % n)
    img.resize((1328, 699), Image.LANCZOS).save(p, quality=92)
    print('fig1', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(SCENES)
    for n in ns:
        build(n)
