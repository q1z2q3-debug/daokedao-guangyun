# -*- coding: utf-8 -*-
"""图二（广韵）：义理 SVG，viewBox 760×400，纸墨五色，一图一断语。
用法：python3 scripts/fig/fig2.py [n...]
"""
import os, sys

PAPER = '#F5EEDE'
INK = '#34302C'
FADE = '#766C62'
ZHE = '#A45C30'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig2')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def T(x, y, s, size=18, col=INK, anchor='start', bold=False):
    w = ' font-weight="700"' if bold else ''
    return ('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'
            % (x, y, size, col, anchor, w, esc(s)))


def R(x, y, w, h, sw=1.4, col=INK):
    return '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, col, sw)


def L(x1, y1, x2, y2, sw=1.2, col=FADE, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, col, sw, d)


def DOT(x, y, r=3, col=ZHE):
    return '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, col)


def arrow(x1, y1, x2, y2, col=FADE, sw=1.2):
    return L(x1, y1, x2, y2, sw, col) + '<path d="M%d,%d l-7,-3 l0,6 z" fill="%s"/>' % (x2, y2, col)


def frame():
    out = ['<rect x="0" y="0" width="760" height="400" fill="%s"/>' % PAPER]
    out.append(R(30, 20, 700, 360, 1.2, ZHE))
    out.append(R(38, 28, 684, 344, 0.6, ZHE))
    return out


def title_block(t):
    y = 62
    parts = []
    for ch in t:
        parts.append(T(700, y, ch, 17, FADE, 'middle'))
        y += 21
    return [''.join(parts)], y


def concl(y, s):
    return [L(120, y - 8, 640, y - 8, 0.6, ZHE), T(380, y + 22, s, 19, ZHE, 'middle', True)]


def seal():
    return ('<rect x="672" y="322" width="26" height="26" fill="%s"/>'
            '<text x="685" y="336" font-size="11" fill="%s" text-anchor="middle">潤</text>'
            '<text x="685" y="347" font-size="11" fill="%s" text-anchor="middle">澤</text>' % (ZHE, PAPER, PAPER))


# ---------- 帧 ----------

def f1():
    """001 切：一音中分，上声下韵。"""
    s, _ = title_block('廣韻序例　一音中分')
    s += [R(300, 62, 160, 100, 1.6), T(380, 104, '聲', 24, INK, 'middle', True)]
    s += [R(300, 162, 160, 100, 1.6), T(380, 204, '韻', 24, INK, 'middle', True)]
    s += [L(286, 162, 480, 162, 2.0, ZHE), T(516, 158, '一刀', 12, ZHE, 'middle')]
    s += [T(600, 96, '上字取聲', 11, FADE, 'middle'), L(474, 92, 592, 92, 0.6, FADE)]
    s += [T(600, 212, '下字取韻與調', 11, FADE, 'middle'), L(474, 208, 580, 208, 0.6, FADE)]
    s += [T(380, 322, '徳紅切　上聲得「徳」　下韻得「紅」與平', 11, FADE, 'middle')]
    s += concl(344, '韻者，非音之謂，乃類之謂')
    s += [seal()]
    return s


def f2():
    """002 上平：三群之界，二十八格。"""
    s, _ = title_block('廣韻卷一　三群一線')
    names = [('東', 0), ('冬', 1), ('鍾', 2), ('江', 3), ('支', 4), ('脂', 5), ('之', 6), ('微', 7),
             ('魚', 8), ('虞', 9), ('模', 10), ('齊', 11), ('山', 27)]
    for i in range(28):
        x = 74 + i * 21
        s += [R(x, 96, 18, 34, 0.6, FADE)]
    bounds = [(0, 4, '一'), (4, 11, '二'), (11, 28, '三')]
    for (a, b, lab) in bounds:
        x0 = 74 + a * 21 - 4
        x1 = 74 + b * 21 - 3
        s += [L(x0, 140, x1, 140, 1.6, ZHE), T((x0 + x1) / 2, 158, lab + '群', 11, ZHE, 'middle')]
    for (nm, i) in names:
        x = 74 + i * 21 + 9
        s += [T(x, 118, nm, 9, INK, 'middle')]
    s += [T(380, 210, '東冬鍾江　/　支脂之微魚虞模　/　齊以下十七', 12, FADE, 'middle')]
    s += [T(380, 240, '三群以音相近而合，非同音；同用則以押韻許可而合', 11, FADE, 'middle')]
    s += [T(380, 272, '界在許可，不在聲音', 12, ZHE, 'middle', True)]
    s += concl(344, '上平者，非上之謂，乃卷次之謂')
    s += [seal()]
    return s


def f3():
    """003 下平：九韵收 -m，与 -p 相配。"""
    s, _ = title_block('廣韻卷二　一聲兩函')
    mr = ['侵', '覃', '談', '鹽', '添', '咸', '銜', '嚴', '凡']
    pr = ['緝', '合', '盍', '葉', '怗', '洽', '狎', '業', '乏']
    for i, nm in enumerate(mr):
        x = 120 + i * 62
        s += [R(x - 22, 92, 44, 30, 1.0, FADE), T(x, 112, nm, 13, INK, 'middle'), T(x, 136, '-m', 9, FADE, 'middle')]
        s += [R(x - 22, 214, 44, 30, 1.0, FADE), T(x, 234, pr[i], 13, INK, 'middle'), T(x, 258, '-p', 9, FADE, 'middle')]
        s += [L(x, 122, x, 214, 0.6, ZHE)]
    s += [T(380, 296, '陽聲鼻收，入聲塞收；尾不同而腹同', 11, FADE, 'middle')]
    s += [T(380, 322, '平剖為二卷，非兩調；裝不下而已', 10, FADE, 'middle')]
    s += concl(344, '下平者，一聲之兩函，非兩聲也')
    s += [seal()]
    return s


def f4():
    """004 上声：转而上收。"""
    s, _ = title_block('廣韻卷三　轉而上收')
    s += ['<path d="M150,280 C260,268 350,180 380,140" fill="none" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M380,140 C400,120 410,110 396,104" fill="none" stroke="%s" stroke-width="2"/>' % ZHE]
    s += [DOT(380, 140, 4), DOT(150, 280, 3, FADE)]
    s += [T(150, 302, '平', 13, FADE, 'middle'), T(396, 96, '上', 13, ZHE, 'middle')]
    s += [T(260, 300, '聲至平而轉，故曰上；上者，上也，其聲高而短', 11, FADE, 'middle')]
    # 四声相配示例
    for i, (nm, lab) in enumerate([('東', '平'), ('董', '上'), ('送', '去'), ('屋', '入')]):
        x = 420 + i * 58
        s += [R(x - 22, 150, 44, 44, 1.0, FADE), T(x, 178, nm, 15, INK, 'middle'), T(x, 208, lab, 9, FADE, 'middle')]
        if i < 3:
            s += [L(x + 22, 172, x + 44, 172, 0.8, ZHE)]
    s += [T(516, 236, '一韻四聲　聲轉而義隨', 10, FADE, 'middle')]
    s += [T(380, 322, '上聲字少於平聲　以其多變入去聲，韻書仍守舊讀', 11, FADE, 'middle')]
    s += concl(344, '上聲者，非升之謂，乃轉之謂也')
    s += [seal()]
    return s


def f5():
    """005 去声：自高而降，远送。"""
    s, _ = title_block('廣韻卷四　遠送其字')
    s += ['<path d="M150,120 C300,124 440,150 560,246" fill="none" stroke="%s" stroke-width="2"/>' % INK]
    s += [DOT(150, 120, 3, FADE), DOT(560, 246, 4)]
    s += [T(150, 100, '平', 12, FADE, 'middle'), T(560, 276, '去', 12, ZHE, 'middle')]
    s += [T(360, 120, '聲自高而降', 11, FADE, 'middle')]
    # 三门独高
    for i, nm in enumerate(['祭', '泰', '廢']):
        x = 150 + i * 60
        s += [R(x - 20, 220, 40, 70, 1.2, ZHE), T(x, 258, nm, 14, ZHE, 'middle'), T(x, 306, '無平', 9, FADE, 'middle')]
    s += [T(196, 300, '有去必有平　此三解不通', 10, FADE, 'middle')]
    s += [T(600, 300, '六十一格，獨此三格無所從來', 10, FADE, 'middle')]
    s += concl(344, '去聲者，非去之謂，乃送之謂也')
    s += [seal()]
    return s


def f6():
    """006 入声：以塞收。"""
    s, _ = title_block('廣韻卷五　以塞收聲')
    s += ['<path d="M176,152 L184,116 L256,116 L264,152 Q220,182 176,152" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [R(206, 100, 28, 18, 1.2, ZHE), T(220, 148, '塞', 11, ZHE, 'middle')]
    s += [T(220, 204, '一塞而聲止', 11, FADE, 'middle')]
    for i, (lab, n) in enumerate([('-k', 8), ('-t', 7), ('-p', 5)]):
        x = 380 + i * 92
        for k in range(n):
            y = 108 + k * 15
            s += [L(x - 12, y, x + 2, y, 0.5, FADE), DOT(x + 9, y, 1.6)]
        s += [T(x, 88, lab, 12, ZHE, 'middle')]
    s += [T(500, 268, '三尾配三陽聲', 11, FADE, 'middle')]
    s += [T(320, 300, '-k 配 -ng　　-t 配 -n　　-p 配 -m', 12, INK, 'middle')]
    s += [T(320, 326, '無配者，陰聲韻也', 10, FADE, 'middle')]
    s += concl(344, '入聲者，非入之謂，乃塞之謂也')
    s += [seal()]
    return s


def f7():
    """007 经纬：韵横纽纵，交而定音。"""
    s, _ = title_block('廣韻附論　經與緯')
    x0, y0, cw, ch = 260, 104, 56, 34
    ys = ['東', '鍾', '支', '真', '先', '陽']
    ns = ['見', '端', '幫', '精', '影']
    for i in range(6):
        s += [L(x0, y0 + i * ch, x0 + 4 * cw, y0 + i * ch, 0.7)]
        s += [T(x0 - 24, y0 + i * ch + 4, ys[i], 12, INK, 'middle')]
    for j in range(5):
        s += [L(x0 + j * cw, y0, x0 + j * cw, y0 + 5 * ch, 0.7)]
        s += [T(x0 + j * cw, y0 - 10, ns[j], 12, INK, 'middle')]
    for i in range(6):
        for j in range(5):
            s += [DOT(x0 + j * cw, y0 + i * ch, 1.8, FADE)]
    s += [DOT(x0, y0, 5, ZHE), T(x0 - 14, y0 + 20, '小韻之首', 9, ZHE, 'end')]
    s += [T(380, 320, '横為二百六韻　縱為三十六字母　一交即一音', 11, FADE, 'middle')]
    s += concl(344, '韻者經，紐者緯；一經一緯，交而後有音')
    s += [seal()]
    return s


def f8():
    """008 東韵：一韵之内，声同者聚为一户。"""
    s, _ = title_block('廣韻卷一　東第一')
    s += [R(140, 84, 300, 208, 1.6), T(290, 104, '東　仍在平聲　獨用', 12, INK, 'middle')]
    rows = [('東', '徳紅切　十七'), ('同', '徒紅切　四十五'), ('中', '陟弓切　四')]
    for i, (ch, note) in enumerate(rows):
        y = 134 + i * 50
        s += [R(170, y, 42, 40, 1.0, ZHE), T(191, y + 21, ch, 16, ZHE, 'middle', True)]
        s += [T(230, y + 16, note, 11, INK), T(230, y + 32, '一戶之字，音同而形異', 9, FADE)]
    s += [T(290, 314, '三十四戶，收三百五十餘字', 11, FADE, 'middle')]
    s += [T(560, 150, '聲異則分戶', 11, FADE, 'middle'), L(452, 146, 540, 146, 0.6, FADE)]
    s += [T(560, 210, '同聲則同居', 11, FADE, 'middle'), L(452, 206, 540, 206, 0.6, FADE)]
    s += [T(560, 290, '戶非牆也，界在聲不在字', 10, ZHE, 'middle')]
    s += concl(344, '韻者格也，紐者戶也；一戶之中，音同而形異')
    s += [seal()]
    return s


def f9():
    """009 同用：两格一桥，界宽而音不并。"""
    s, _ = title_block('廣韻卷一　冬與鍾')
    s += [R(130, 112, 150, 96, 1.6), T(205, 148, '冬', 20, INK, 'middle', True), T(205, 172, '都宗切', 9, FADE, 'middle')]
    s += [R(400, 112, 150, 96, 1.6), T(475, 148, '鍾', 20, INK, 'middle', True), T(475, 172, '職容切', 9, FADE, 'middle')]
    s += ['<path d="M282,160 C330,142 362,142 398,160" fill="none" stroke="%s" stroke-width="2"/>' % ZHE]
    s += [T(340, 130, '同用', 12, ZHE, 'middle', True)]
    s += [T(340, 186, '押韻之許可', 9, FADE, 'middle')]
    s += [T(205, 234, '冬・彤・賨・農　十戶', 10, FADE, 'middle')]
    s += [T(475, 234, '鍾・龍・舂・松　十八戶', 10, FADE, 'middle')]
    # 東冬不同用：虚线隔
    s += [R(130, 268, 150, 40, 0.8, FADE), R(400, 268, 150, 40, 0.8, FADE)]
    s += [T(205, 292, '東', 14, FADE, 'middle'), T(475, 292, '冬', 14, FADE, 'middle')]
    s += ['<path d="M300,288 l14,-14 M300,274 l14,14" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += [T(624, 292, '不同用', 10, ZHE, 'middle')]
    s += concl(344, '同用者，界之寬，非音之合也')
    s += [seal()]
    return s


def f10():
    """010 一音两形：鍾与鐘同户。"""
    s, _ = title_block('廣韻卷一　鍾與鐘')
    s += [R(170, 96, 110, 110, 1.6), T(225, 150, '鍾', 34, INK, 'middle', True), T(225, 186, '酒器　量名', 9, FADE, 'middle')]
    s += [R(440, 96, 110, 110, 1.6), T(495, 150, '鐘', 34, INK, 'middle', True), T(495, 186, '樂器', 9, FADE, 'middle')]
    s += ['<path d="M290,152 L430,152" stroke="%s" stroke-width="1.4" stroke-dasharray="5 4"/>' % ZHE]
    s += [T(360, 140, '同一小韻', 10, ZHE, 'middle')]
    s += [T(360, 214, '職容切　十八字　一戶', 11, INK, 'middle')]
    s += [T(360, 268, '器不同，音不異；字不同，戶不異', 11, FADE, 'middle')]
    s += [T(360, 296, '形別而音同，正小韻之為小韻', 10, FADE, 'middle')]
    s += concl(344, '同戶之字，音同而形異也')
    s += [seal()]
    return s


def f11():
    """011 独用之墙：界不由字数。"""
    s, _ = title_block('廣韻卷一　江之獨用')
    s += [R(120, 96, 96, 60, 1.4), T(168, 126, '東', 16, INK, 'middle'), T(168, 148, '356', 9, FADE, 'middle')]
    s += [R(120, 176, 96, 60, 1.4), T(168, 206, '冬', 16, INK, 'middle'), T(168, 228, '65', 9, FADE, 'middle')]
    s += [R(120, 256, 96, 60, 1.4), T(168, 286, '鍾', 16, INK, 'middle'), T(168, 308, '190', 9, FADE, 'middle')]
    # 墙
    for y in range(96, 322, 12):
        s += [L(240, y, 244, y + 10, 1.2, ZHE)]
    s += [T(242, 86, '獨用', 10, ZHE, 'middle')]
    s += [R(272, 96, 130, 220, 1.6), T(337, 128, '江', 18, INK, 'middle', True), T(337, 156, '108 字', 10, FADE, 'middle')]
    s += [T(337, 190, '十八戶', 10, FADE, 'middle'), T(337, 296, '窄而獨立', 10, ZHE, 'middle')]
    s += [T(500, 130, '寬者獨立，', 11, FADE)]
    s += [T(500, 160, '窄者配伍——', 11, FADE)]
    s += [T(500, 190, '江則窄而獨，', 11, ZHE)]
    s += [T(500, 220, '故知界有二因：', 11, INK)]
    s += [T(500, 250, '一由字數，一由音理', 11, INK)]
    s += concl(344, '江者，非流之謂，乃限之謂也')
    s += [seal()]
    return s


def f12():
    """012 三分而枝：一韵之字散为五十六户。"""
    s, _ = title_block('廣韻卷一　支之分')
    s += [L(240, 292, 240, 178, 2.2, INK)]
    for (x, y) in ((168, 112), (240, 100), (312, 112)):
        s += [L(240, 178, x, y, 1.4, INK)]
    for (x, lab, n) in ((168, '支', '五十六戶'), (240, '脂', '數十戶'), (312, '之', '數十戶')):
        s += [DOT(x, 106, 3), T(x, 84, lab, 15, ZHE, 'middle', True)]
    s += [T(240, 314, '一韻　五十六戶', 10, FADE, 'middle')]
    s += [T(430, 130, '支之為字，去竹之枝也', 11, INK)]
    s += [T(430, 158, '去其枝而幹存，分其戶而韻存', 11, FADE)]
    s += [T(430, 200, '五十六戶，皆出於一韻', 11, FADE)]
    s += [T(430, 240, '三韻同用，支脂之不孤', 11, ZHE)]
    s += concl(344, '支者，非枝之謂，乃分之謂也')
    s += [seal()]
    return s


def f13():
    """013 脂：凝而不流。"""
    s, _ = title_block('廣韻卷一　脂之凝')
    s += ['<path d="M180,96 C154,140 144,176 180,196 C216,176 206,140 180,96 Z" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += ['<path d="M252,124 C234,158 228,182 252,198 C276,182 270,158 252,124 Z" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += ['<path d="M208,198 Q230,208 244,198" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="4 3"/>' % ZHE]
    s += [T(180, 224, '膏也', 10, FADE, 'middle'), T(252, 224, '亦聚也', 10, FADE, 'middle')]
    s += [T(210, 264, '凝則不散，故六十二戶同居一韻', 11, FADE, 'middle')]
    s += [T(210, 292, '脂之與支：一支一凝，分之極而凝', 10, ZHE, 'middle')]
    s += [T(470, 130, '支以分為義', 11, INK), T(470, 158, '脂以凝為義', 11, INK)]
    s += [T(470, 194, '分者見其枝，凝者見其體', 11, FADE)]
    s += [T(470, 232, '二者同用，故枝與體並存', 11, ZHE)]
    s += concl(344, '脂者，非膏之謂，乃凝之謂也')
    s += [seal()]
    return s


def f14():
    """014 之出：草出土而渐长。"""
    s, _ = title_block('廣韻卷一　之之出')
    # 地平线
    s += [L(120, 250, 470, 250, 1.0, FADE)]
    # 草三茎，渐长
    for (x, h) in ((190, 60), (250, 100), (310, 146)):
        s += [L(x, 250, x, 250 - h, 1.6, INK)]
        s += ['<path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="1.2"/>'
              % (x, 250 - h + 12, x - 14, 250 - h - 4, x - 6, 250 - h - 18, INK)]
        s += ['<path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="1.2"/>'
              % (x, 250 - h + 26, x + 14, 250 - h + 8, x + 8, 250 - h - 6, INK)]
    s += [T(190, 270, '初', 12, FADE, 'middle'), T(250, 270, '出', 12, FADE, 'middle'), T(310, 270, '之', 12, ZHE, 'middle')]
    s += [T(190, 290, '初生', 9, FADE, 'middle'), T(250, 290, '漸長', 9, FADE, 'middle'), T(310, 290, '益大', 9, ZHE, 'middle')]
    s += [T(560, 120, '之者，草過屮而枝莖益大', 11, INK)]
    s += [T(560, 152, '故其義為出，為往，為適', 11, FADE)]
    s += [T(560, 190, '出者自內而外', 10, FADE)]
    s += [T(560, 218, '往者自此而彼', 10, FADE)]
    s += [T(560, 246, '適者有所至', 10, FADE)]
    s += [T(560, 286, '一線三義，皆自出始', 10, ZHE)]
    s += concl(344, '之者，非往之謂，乃出之謂也')
    s += [seal()]
    return s


def f15():
    """015 微：隐行。"""
    s, _ = title_block('廣韻卷一　微之隱行')
    # 雾带
    for k in range(4):
        y = 150 + k * 22
        s += ['<path d="M120,%d Q240,%d 380,%d" fill="none" stroke="%s" stroke-width="0.8" stroke-dasharray="6 5"/>'
              % (y, y - 8, y, FADE)]
    # 远行之人（背影）：头＋身，淡墨
    s += [DOT(260, 180, 7, FADE)]
    s += [L(260, 188, 260, 216, 1.3, FADE)]
    s += [L(260, 216, 248, 234, 1.1, FADE), L(260, 216, 272, 232, 1.1, FADE)]
    s += [L(260, 198, 250, 210, 1.0, FADE), L(260, 198, 272, 206, 1.0, FADE)]
    s += [T(260, 250, '隱行者，行而不見其行', 10, FADE, 'middle')]
    s += [T(560, 130, '妙者，不可見', 10, FADE)]
    s += [T(560, 158, '細者，不可分', 10, FADE)]
    s += [T(560, 186, '少者，不可多', 10, FADE)]
    s += [T(560, 222, '三訓皆自隱生', 10, ZHE)]
    s += [T(560, 258, '隱非無也，隱而未顯', 11, INK)]
    s += concl(344, '微者，非細之謂，乃隱之謂也')
    s += [seal()]
    return s


def f16():
    """016 魚之象：象形之字，加偏旁而义转。"""
    s, _ = title_block('廣韻卷一　魚之象')
    s += ['<ellipse cx="212" cy="188" rx="62" ry="26" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += ['<path d="M268,188 L302,164 L296,188 L302,212 Z" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [DOT(180, 180, 3)]
    s += [T(150, 250, '象其形', 10, ZHE, 'middle')]
    s += [T(150, 278, '魚，水蟲也', 11, FADE, 'middle')]
    # 两形
    s += [T(420, 150, '魚', 26, INK, 'middle', True)]
    s += [T(560, 150, '漁', 26, INK, 'middle', True)]
    s += [L(450, 142, 532, 142, 1.0, ZHE), T(491, 128, '加水旁', 9, ZHE, 'middle')]
    s += [T(420, 182, '名物', 9, FADE, 'middle'), T(560, 182, '動作', 9, FADE, 'middle')]
    s += [T(500, 226, '一義兩形，形變而義轉', 10, FADE, 'middle')]
    s += [T(500, 256, '底本另收䰻・䱷，皆漁之異體', 9, FADE, 'middle')]
    s += [T(500, 292, '魚韻所收，多此類形聲之字', 10, FADE, 'middle')]
    s += concl(344, '魚者，非水蟲之謂，乃象之謂也')
    s += [seal()]
    return s


def f17():
    """017 騶虞：仁兽之象。"""
    s, _ = title_block('廣韻卷一　騶虞之仁')
    # 兽形（简化：身、足、尾、头）
    s += ['<path d="M150,220 Q150,180 196,176 Q250,172 286,196 Q300,206 292,222" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += ['<path d="M286,196 Q306,186 316,194" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<ellipse cx="326" cy="198" rx="11" ry="9" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M320,190 L316,176" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [L(176, 222, 176, 244, 1.2, INK), L(204, 224, 204, 244, 1.2, INK)]
    s += [L(246, 224, 246, 244, 1.2, INK), L(272, 222, 272, 242, 1.2, INK)]
    s += [DOT(330, 197, 2.0)]
    s += [L(120, 246, 344, 246, 0.8, FADE)]
    s += ['<path d="M150,220 Q132,202 130,182" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [T(230, 268, '騶虞　仁獸也', 11, ZHE, 'middle')]
    s += [T(230, 294, '白虎黑文，不食生物', 10, FADE, 'middle')]
    s += [T(490, 130, '虞：度也', 11, INK)]
    s += [T(490, 158, '山虞澤虞，掌山林之官', 10, FADE)]
    s += [T(490, 186, '不食生物，故曰仁', 10, FADE)]
    s += [T(490, 222, '一音三義：獸、官、度', 10, ZHE)]
    s += [T(490, 256, '義雖三，音則一；韻書不辨義', 10, INK)]
    s += concl(344, '虞者，非獸之謂，乃度之謂也')
    s += [seal()]
    return s


def f18():
    """018 模：铸范之象。"""
    s, _ = title_block('廣韻卷一　模範之器')
    # 外范
    s += [R(112, 150, 150, 100, 1.4)]
    # 内腔（器形）
    s += ['<path d="M150,214 Q150,180 182,176 Q214,172 214,214" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [L(164, 184, 164, 214, 0.8, FADE), L(192, 180, 192, 214, 0.8, FADE)]
    # 浇口
    s += [L(240, 150, 240, 126, 1.2, INK), L(232, 126, 248, 126, 1.2, INK)]
    s += [T(244, 116, '澆口', 9, FADE, 'middle')]
    s += [T(186, 272, '外范內腔，以木為模', 10, ZHE, 'middle')]
    s += [T(186, 294, '一模可翻萬器', 9, FADE, 'middle')]
    s += [T(490, 130, '模：法也，形也', 11, INK)]
    s += [T(490, 158, '本義為鑄器之範', 10, FADE)]
    s += [T(490, 186, '有範然後有器', 10, FADE)]
    s += [T(490, 214, '有器然後有法', 10, FADE)]
    s += [T(490, 246, '法自範出，非範效法', 10, ZHE)]
    s += [T(490, 274, '字在模韻，義卻在「範」', 10, INK)]
    s += concl(344, '模者，非法之謂，乃範之謂也')
    s += [seal()]
    return s


def f19():
    """019 齊：禾穗之齐。"""
    s, _ = title_block('廣韻卷一　齊者整也')
    # 左：参差三穗
    xs = [150, 186, 222]
    hs = [96, 74, 58]
    for x, h in zip(xs, hs):
        s += [L(x, 214, x, 214 - h, 1.2, INK)]
        s += [T(x, 214 - h - 4, '芒', 8, FADE, 'middle')]
    s += [L(132, 214, 244, 214, 0.8, FADE)]
    s += [T(188, 240, '參差', 10, FADE, 'middle')]
    # 右：齐平三穗
    xs2 = [320, 356, 392]
    for x in xs2:
        s += [L(x, 214, x, 128, 1.2, ZHE)]
    s += [L(302, 128, 410, 128, 0.8, ZHE)]
    s += [L(302, 214, 410, 214, 0.8, FADE)]
    s += [T(356, 240, '齊', 11, ZHE, 'middle')]
    s += [T(470, 130, '齊：整也，中也', 11, INK)]
    s += [T(470, 158, '莊也，好也', 10, FADE)]
    s += [T(470, 186, '疾也，等也', 10, FADE)]
    s += [T(470, 214, '六訓皆自「平」出', 10, FADE)]
    s += [T(470, 246, '齊非一也，乃使之同', 10, ZHE)]
    s += [T(470, 272, '禾穗上平，是謂之齊', 10, INK)]
    s += concl(344, '齊者，非等之謂，乃整之謂也')
    s += [seal()]
    return s


def f20():
    """020 佳：人执圭之象。"""
    s, _ = title_block('廣韻卷一　佳者信也')
    # 圭：上圜下方
    s += ['<path d="M176,132 Q176,104 204,104 Q232,104 232,132 L232,246 L176,246 Z" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [L(180, 168, 228, 168, 0.8, FADE)]
    s += [L(180, 214, 228, 214, 0.8, FADE)]
    s += [T(204, 268, '圭　瑞玉也', 11, ZHE, 'middle')]
    s += [T(204, 292, '二土為圭，上圜下方', 9, FADE, 'middle')]
    # 人（侧影简笔），右手持圭
    s += ['<path d="M300,196 Q300,170 322,168 Q344,166 344,192" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<circle cx="322" cy="158" r="8" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [L(310, 196, 306, 244, 1.2, INK), L(334, 196, 338, 244, 1.2, INK)]
    s += ['<path d="M300,196 Q268,186 236,178" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [T(322, 272, '人執圭', 10, ZHE, 'middle')]
    s += [T(490, 130, '佳：善也，大也，好也', 10, INK)]
    s += [T(490, 158, '从人从圭', 10, FADE)]
    s += [T(490, 186, '圭者，信玉也', 10, FADE)]
    s += [T(490, 214, '有信然後美善', 10, FADE)]
    s += [T(490, 246, '美自外鑠，信由中出', 10, ZHE)]
    s += [T(490, 272, '故佳字不訓美，訓善', 10, INK)]
    s += concl(344, '佳者，非美之謂，乃信之謂也')
    s += [seal()]
    return s


def f21():
    """021 皆：二人相比之象。"""
    s, _ = title_block('廣韻卷一　皆者比也')
    for x, c in ((168, INK), (268, ZHE)):
        s += ['<circle cx="%d" cy="152" r="9" fill="none" stroke="%s" stroke-width="1.2"/>' % (x, c)]
        s += [L(x, 161, x, 214, 1.3, c)]
        s += [L(x - 16, 176, x + 16, 176, 1.0, c)]
        s += [L(x, 214, x - 12, 248, 1.1, c), L(x, 214, x + 12, 248, 1.1, c)]
    s += [L(196, 150, 240, 150, 0.7, FADE, '3,3')]
    s += [T(218, 132, '比', 10, ZHE, 'middle')]
    s += [T(218, 272, '二人相並，是為比', 10, FADE, 'middle')]
    s += [T(218, 294, '並而後有「俱」', 10, ZHE, 'middle')]
    s += [T(470, 130, '皆：俱詞也', 11, INK)]
    s += [T(470, 158, '从比从白', 10, FADE)]
    s += [T(470, 186, '比者，二人相並', 10, FADE)]
    s += [T(470, 214, '白者，詞之所出', 10, FADE)]
    s += [T(470, 246, '俱者其成，比者其根', 10, ZHE)]
    s += [T(470, 272, '方可俱，人乃相比', 10, INK)]
    s += concl(344, '皆者，非俱之謂，乃比之謂也')
    s += [seal()]
    return s


def f22():
    """022 灰：死火之余。"""
    s, _ = title_block('廣韻卷一　灰者餘也')
    s += [L(116, 254, 260, 254, 0.7, FADE)]
    # 灰堆：大拱 + 两道纹理
    s += ['<path d="M126,254 Q186,176 246,254" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += ['<path d="M146,254 Q186,206 226,254" fill="none" stroke="%s" stroke-width="0.9" stroke-dasharray="5,4"/>' % FADE]
    s += ['<path d="M162,254 Q186,228 210,254" fill="none" stroke="%s" stroke-width="0.8" stroke-dasharray="4,4"/>' % FADE]
    # 余烬两点
    s += [L(178, 196, 184, 182, 1.4, ZHE), L(194, 198, 200, 186, 1.2, ZHE)]
    s += [T(186, 276, '死火之餘，是為灰', 10, ZHE, 'middle')]
    s += [T(186, 298, '火盡而灰存', 9, FADE, 'middle')]
    s += [T(470, 130, '灰：死火也', 11, INK)]
    s += [T(470, 158, '說文：灰，死火餘燼', 9, FADE)]
    s += [T(470, 186, '火在則不謂之灰', 10, FADE)]
    s += [T(470, 214, '火盡而其體猶存', 10, FADE)]
    s += [T(470, 246, '存者非火，乃火之餘', 10, ZHE)]
    s += [T(470, 272, '故灰字不訓燼，訓餘', 10, INK)]
    s += concl(344, '灰者，非燼之謂，乃餘之謂也')
    s += [seal()]
    return s


def f23():
    """023 咍：应声之笑。"""
    s, _ = title_block('廣韻卷一　咍者應笑')
    # 笑口
    s += ['<path d="M132,196 Q186,244 240,196" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [L(132, 196, 240, 196, 1.2, INK)]
    s += [L(160, 196, 160, 216, 0.7, FADE), L(186, 196, 186, 222, 0.7, FADE), L(212, 196, 212, 216, 0.7, FADE)]
    s += [T(186, 272, '口開而笑', 10, ZHE, 'middle')]
    # 应声波纹
    for r in (18, 30, 42):
        s += ['<path d="M268,%d A%d,%d 0 0 1 268,%d" fill="none" stroke="%s" stroke-width="1.1"/>'
              % (200 - r, r, r, 200 + r, FADE)]
    s += [T(300, 262, '應聲', 10, FADE, 'middle')]
    s += [T(470, 130, '咍：笑也', 11, INK)]
    s += [T(470, 158, '楚辭：眾咍遽以離心', 9, FADE)]
    s += [T(470, 186, '笑在人先者謂之嗤', 10, FADE)]
    s += [T(470, 214, '笑應人後者謂之咍', 10, FADE)]
    s += [T(470, 246, '應者不主，主者不應', 10, ZHE)]
    s += [T(470, 272, '一字之別，主客分焉', 10, INK)]
    s += concl(344, '咍者，非笑之謂，乃應之謂也')
    s += [seal()]
    return s


def f24():
    """024 真：字之解剖。"""
    s, _ = title_block('廣韻卷一　真者不偽')
    # 目
    s += [R(166, 178, 44, 30, 1.4)]
    s += [L(170, 188, 206, 188, 0.7, FADE), L(170, 198, 206, 198, 0.7, FADE)]
    s += [T(188, 172, '目', 9, ZHE, 'middle')]
    # 匕
    s += ['<path d="M176,120 L196,152" stroke="%s" stroke-width="1.3"/>' % INK]
    s += [T(188, 108, '匕', 9, ZHE, 'middle')]
    # 八
    s += [L(172, 226, 164, 250, 1.3, INK), L(200, 226, 208, 250, 1.3, INK)]
    s += [T(186, 268, '八', 9, ZHE, 'middle')]
    s += [T(188, 292, '匕・目・八，合而為真', 9, FADE, 'middle')]
    s += [T(470, 130, '真：仙人變形而登天', 9, INK)]
    s += [T(470, 158, '說文本義如是', 9, FADE)]
    s += [T(470, 186, '後世借為真偽之真', 9, FADE)]
    s += [T(470, 214, '本義既失，借義獨行', 9, FADE)]
    s += [T(470, 246, '故真不以實立', 9, ZHE)]
    s += [T(470, 272, '而以「不偽」立', 9, ZHE)]
    s += [T(470, 300, '一字的降格，即一義的升格', 8, INK)]
    s += concl(344, '真者，非實之謂，乃不偽之謂也')
    s += [seal()]
    return s


def f25():
    """025 谆：言之复。"""
    s, _ = title_block('廣韻卷一　諄者復也')
    # 口（小）
    s += ['<path d="M132,206 Q156,232 180,206" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(132, 206, 180, 206, 1.1, INK)]
    s += [T(156, 250, '一告', 9, FADE, 'middle')]
    # 三重回环
    for r in (18, 32, 46):
        s += ['<circle cx="300" cy="196" r="%d" fill="none" stroke="%s" stroke-width="1.1"/>' % (r, ZHE if r > 40 else FADE)]
    s += [T(300, 196, '復', 10, ZHE, 'middle')]
    s += [T(300, 268, '告之復，是謂諄諄', 10, FADE, 'middle')]
    s += [T(470, 130, '諄：至也', 11, INK)]
    s += [T(470, 158, '誠懇貌也', 10, FADE)]
    s += [T(470, 186, '言之至者必復', 10, FADE)]
    s += [T(470, 214, '一告而止者，不謂之諄', 10, FADE)]
    s += [T(470, 246, '復而不厭，乃見其誠', 10, ZHE)]
    s += [T(470, 272, '故諄諄連言，成一成語', 10, INK)]
    s += concl(344, '諄者，非告之謂，乃復之謂也')
    s += [seal()]
    return s


def f26():
    """026 臻：渐而至。"""
    s, _ = title_block('廣韻卷一　臻者漸至')
    # 标的横线
    s += [L(320, 168, 360, 168, 1.4, ZHE)]
    s += [T(340, 152, '標的', 9, ZHE, 'middle')]
    # 三级阶
    s += [L(120, 250, 180, 250, 0.8, FADE)]
    s += [L(180, 250, 180, 226, 1.2, INK), L(180, 226, 226, 226, 0.8, FADE)]
    s += [L(226, 226, 226, 202, 1.2, INK), L(226, 202, 268, 202, 0.8, FADE)]
    s += [L(268, 202, 268, 172, 1.2, INK), L(268, 172, 316, 172, 1.1, INK)]
    s += [T(150, 274, '一', 9, FADE, 'middle'), T(204, 250, '二', 9, FADE, 'middle'), T(248, 226, '三', 9, FADE, 'middle')]
    s += [T(214, 302, '拾級而上，乃至於標', 10, ZHE, 'middle')]
    s += [T(470, 130, '臻：至也，乃也', 10, INK)]
    s += [T(470, 158, '至者其終，漸者其途', 10, FADE)]
    s += [T(470, 186, '一蹴而至者，不謂之臻', 10, FADE)]
    s += [T(470, 214, '詩云：如日之升', 9, FADE)]
    s += [T(470, 246, '日臻完善，語存此義', 10, ZHE)]
    s += [T(470, 272, '故臻字義在「漸」不在「到」', 10, INK)]
    s += concl(344, '臻者，非至之謂，乃漸之謂也')
    s += [seal()]
    return s


def f27():
    """027 文：错画之象。"""
    s, _ = title_block('廣韻卷一　文者錯畫')
    # 交画之纹：两组斜线交错
    for i in range(4):
        x = 142 + i * 26
        s += [L(x, 140, x + 34, 236, 1.1, INK)]
    for i in range(4):
        x = 142 + i * 26
        s += [L(x, 236, x + 34, 140, 1.0, FADE)]
    s += [R(132, 132, 176, 110, 0.6, FADE)]
    s += [T(220, 276, '錯畫交文，是謂之文', 10, ZHE, 'middle')]
    s += [T(220, 298, '畫先於字', 9, FADE, 'middle')]
    s += [T(470, 130, '文：錯畫也', 11, INK)]
    s += [T(470, 158, '象交文', 10, FADE)]
    s += [T(470, 186, '先有交錯之紋', 10, FADE)]
    s += [T(470, 214, '後有記事之字', 9, FADE)]
    s += [T(470, 246, '紋者其形，字者其用', 10, ZHE)]
    s += [T(470, 272, '故文不訓字，訓畫', 10, INK)]
    s += [T(470, 300, '文章之文，是第三層', 9, FADE)]
    s += concl(344, '文者，非字之謂，乃畫之謂也')
    s += [seal()]
    return s


def f28():
    """028 欣：喜形于色。"""
    s, _ = title_block('廣韻卷一　欣者形也')
    # 面：轮廓 + 眉 + 眼 + 口
    s += ['<ellipse cx="184" cy="194" rx="66" ry="78" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += ['<path d="M148,168 Q162,158 176,166" fill="none" stroke="%s" stroke-width="1.1"/>' % FADE]
    s += ['<path d="M192,166 Q206,158 220,168" fill="none" stroke="%s" stroke-width="1.1"/>' % FADE]
    s += [L(156, 188, 172, 188, 1.3, INK), L(196, 188, 212, 188, 1.3, INK)]
    s += ['<path d="M162,226 Q184,252 206,226" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [T(184, 292, '喜形於色', 10, ZHE, 'middle')]
    s += [T(184, 314, '眉起、眼合、口笑', 9, FADE, 'middle')]
    s += [T(470, 130, '欣：笑喜也', 11, INK)]
    s += [T(470, 158, '說文：欣，笑喜也', 9, FADE)]
    s += [T(470, 186, '喜在內者謂之樂', 10, FADE)]
    s += [T(470, 214, '喜見外者謂之欣', 10, FADE)]
    s += [T(470, 246, '內不可見，外乃可見', 10, ZHE)]
    s += [T(470, 272, '故欣字從見意，不從得', 10, INK)]
    s += concl(344, '欣者，非喜之謂，乃形之謂也')
    s += [seal()]
    return s


def f29():
    """029 元：种初萌。"""
    s, _ = title_block('廣韻卷一　元者始也')
    s += [L(110, 236, 266, 236, 0.8, FADE)]
    # 土块
    s += ['<path d="M138,236 Q160,220 182,236" fill="none" stroke="%s" stroke-width="0.9" stroke-dasharray="5,4"/>' % FADE]
    # 种一点
    s += [DOT(188, 232, 5, ZHE)]
    # 芽：一茎两叶
    s += [L(188, 228, 188, 174, 1.4, INK)]
    s += ['<path d="M188,196 Q164,184 168,166" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M188,188 Q212,176 208,158" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [T(188, 264, '種初萌，是謂之元', 10, ZHE, 'middle')]
    s += [T(188, 286, '未有形而有端', 9, FADE, 'middle')]
    s += [T(470, 130, '元：始也', 11, INK)]
    s += [T(470, 158, '說文：元，始也', 9, FADE)]
    s += [T(470, 186, '首言其位，始言其時', 10, FADE)]
    s += [T(470, 214, '居首者或後至', 10, FADE)]
    s += [T(470, 246, '開端者必在先', 10, ZHE)]
    s += [T(470, 272, '故元不訓首，訓始', 10, INK)]
    s += concl(344, '元者，非首之謂，乃始之謂也')
    s += [seal()]
    return s


def f30():
    """030 魂：阳气上升。"""
    s, _ = title_block('廣韻卷一　魂者陽氣')
    s += [L(110, 250, 270, 250, 0.9, FADE)]
    # 魄之形（体）：一线体重
    s += [L(150, 250, 150, 196, 1.2, FADE), L(230, 250, 230, 196, 1.2, FADE)]
    s += [T(190, 268, '魄：陰形，隨體而止', 9, FADE, 'middle')]
    # 魂之气：上升三缕
    for dx in (-26, 0, 26):
        s += ['<path d="M%d,190 Q%d,160 %d,132" fill="none" stroke="%s" stroke-width="1.2"/>'
              % (190 + dx, 190 + dx + 6, 190 + dx - 4, ZHE)]
    s += [T(190, 116, '魂：陽氣，上行不止', 9, ZHE, 'middle')]
    s += [T(470, 130, '魂：陽氣也', 11, INK)]
    s += [T(470, 158, '說文：魂，陽氣也', 9, FADE)]
    s += [T(470, 186, '魄，陰神也', 9, FADE)]
    s += [T(470, 214, '氣上升者为魂', 10, FADE)]
    s += [T(470, 246, '形下止者为魄', 10, ZHE)]
    s += [T(470, 272, '故魂字重在「升」', 10, INK)]
    s += [T(470, 300, '非重在「灵」', 9, FADE)]
    s += concl(344, '魂者，非魄之謂，乃氣之謂也')
    s += [seal()]
    return s


def f31():
    """031 痕：伤已愈而迹存。"""
    s, _ = title_block('廣韻卷一　痕者記也')
    # 一道面（长方）与痕（斜纹）
    s += [R(130, 150, 120, 100, 0.8, FADE)]
    s += ['<path d="M164,168 Q196,190 176,232" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [L(170, 178, 190, 186, 0.8, ZHE), L(166, 200, 186, 208, 0.8, ZHE)]
    s += [T(190, 272, '傷已愈，而跡尚存', 10, ZHE, 'middle')]
    s += [T(190, 294, '是謂之痕', 9, FADE, 'middle')]
    s += [T(470, 130, '痕：胝也', 11, INK)]
    s += [T(470, 158, '說文：痕，胝也', 9, FADE)]
    s += [T(470, 186, '傷者是事，痕者是後', 10, FADE)]
    s += [T(470, 214, '事已過而形猶在', 10, FADE)]
    s += [T(470, 246, '故痕不訓傷，訓記', 10, ZHE)]
    s += [T(470, 272, '一字所存，是時間之跡', 10, INK)]
    s += concl(344, '痕者，非傷之謂，乃記之謂也')
    s += [seal()]
    return s


def f32():
    """032 寒：宀下蜷人、覆草、下冰。"""
    s, _ = title_block('廣韻卷一　寒者藏也')
    # 宀
    s += [L(120, 176, 190, 132, 1.4, INK), L(190, 132, 260, 176, 1.4, INK)]
    # 蜷人
    s += ['<path d="M170,214 Q190,196 212,214" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += ['<circle cx="190" cy="196" r="7" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    # 覆草（茻）
    s += [L(136, 226, 160, 216, 0.9, FADE), L(150, 230, 174, 220, 0.9, FADE)]
    s += [L(226, 226, 248, 216, 0.9, FADE), L(212, 230, 236, 220, 0.9, FADE)]
    # 仌
    s += [L(168, 250, 184, 240, 1.2, INK), L(184, 250, 200, 240, 1.2, INK)]
    s += [L(200, 250, 216, 240, 1.2, INK)]
    s += [T(190, 278, '宀下蜷人，草覆冰上', 9, ZHE, 'middle')]
    s += [T(470, 130, '寒：凍也', 11, INK)]
    s += [T(470, 158, '說文：寒，凍也', 9, FADE)]
    s += [T(470, 186, '从人在宀下，以茻薦覆之', 8, FADE)]
    s += [T(470, 214, '下有仌', 9, FADE)]
    s += [T(470, 246, '藏而後能禦凍', 10, ZHE)]
    s += [T(470, 272, '故寒字義在「藏」，不在「冷」', 10, INK)]
    s += concl(344, '寒者，非冷之謂，乃藏之謂也')
    s += [seal()]
    return s


def f33():
    """033 桓：柱立。"""
    s, _ = title_block('廣韻卷一　桓者柱也')
    # 础石
    s += [L(142, 248, 234, 248, 1.4, INK)]
    s += [L(152, 256, 224, 256, 0.8, FADE)]
    # 柱
    s += [R(172, 120, 32, 128, 1.4)]
    s += [L(176, 136, 200, 136, 0.7, FADE), L(176, 232, 200, 232, 0.7, FADE)]
    # 侧柱（楹）
    s += [R(118, 150, 18, 98, 0.9, FADE), R(238, 150, 18, 98, 0.9, FADE)]
    s += [T(188, 276, '柱立曰桓，桓楹是也', 9, ZHE, 'middle')]
    s += [T(470, 130, '桓：木也，武也', 10, INK)]
    s += [T(470, 158, '詩云：桓桓武王', 9, FADE)]
    s += [T(470, 186, '檀弓：桓楹', 9, FADE)]
    s += [T(470, 214, '柱之立者謂之桓', 10, FADE)]
    s += [T(470, 246, '立而不可摇，是谓之武', 10, ZHE)]
    s += [T(470, 272, '故桓字義在「立」', 10, INK)]
    s += concl(344, '桓者，非木之謂，乃柱之謂也')
    s += [seal()]
    return s


def f34():
    """034 删：削而去之，然后定。"""
    s, _ = title_block('廣韻卷一　刪者定也')
    # 竹简三片
    for i in range(3):
        x = 140 + i * 32
        s += [R(x, 130, 22, 116, 1.0, FADE)]
        s += [L(x + 4, 150, x + 18, 150, 0.6, FADE), L(x + 4, 168, x + 18, 168, 0.6, FADE)]
    # 刀削一片
    s += ['<path d="M116,196 L156,196 L156,206 L116,206 Z" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [L(156, 201, 210, 190, 1.3, INK)]
    s += [T(186, 272, '削而去之，然後定', 9, ZHE, 'middle')]
    s += [T(470, 130, '刪：剟也', 11, INK)]
    s += [T(470, 158, '剟者，削而去之', 10, FADE)]
    s += [T(470, 186, '孔子刪詩，定三百五篇', 8, FADE)]
    s += [T(470, 214, '去者其行，定者其的', 10, FADE)]
    s += [T(470, 246, '故刪字義不在「減」，在「定」', 10, ZHE)]
    s += [T(470, 272, '刪而後有定本', 10, INK)]
    s += concl(344, '刪者，非去之謂，乃定之謂也')
    s += [seal()]
    return s


def f35():
    """035 山：宣气散生。"""
    s, _ = title_block('廣韻卷一　山者宣也')
    # 三峰
    s += ['<path d="M110,250 L160,150 L200,250" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += ['<path d="M186,250 L236,124 L286,250" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(96, 250, 300, 250, 0.8, FADE)]
    # 气上散
    for dx in (-14, 6, 26):
        s += ['<path d="M%d,112 Q%d,88 %d,66" fill="none" stroke="%s" stroke-width="1.0"/>' % (236 + dx, 236 + dx + 4, 236 + dx - 6, ZHE)]
    s += [T(198, 278, '山者，宣也，宣氣散生萬物', 9, ZHE, 'middle')]
    s += [T(470, 130, '山：宣也', 11, INK)]
    s += [T(470, 158, '說文：山，宣也', 9, FADE)]
    s += [T(470, 186, '宣氣散生萬物', 9, FADE)]
    s += [T(470, 214, '有形者見其峰', 10, FADE)]
    s += [T(470, 246, '無形者行其氣', 10, ZHE)]
    s += [T(470, 272, '故山字義不在「石」，在「宣」', 9, INK)]
    s += concl(344, '山者，非石之謂，乃宣之謂也')
    s += [seal()]
    return s


def f36():
    """036 先：足先至。"""
    s, _ = title_block('廣韻卷二　先者步先')
    s += [L(110, 250, 290, 250, 0.8, FADE)]
    # 两枚足印，前一小
    s += ['<ellipse cx="248" cy="204" rx="11" ry="16" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += ['<ellipse cx="216" cy="222" rx="12" ry="17" fill="none" stroke="%s" stroke-width="1.0" stroke-dasharray="4,3"/>' % FADE]
    s += [L(226, 216, 242, 208, 0.7, FADE, '3,3')]
    s += [T(200, 272, '足先至，是謂先', 10, ZHE, 'middle')]
    s += [T(470, 130, '先：先後也', 11, INK)]
    s += [T(470, 158, '从止从儿', 10, FADE)]
    s += [T(470, 186, '止者足，儿者人也', 9, FADE)]
    s += [T(470, 214, '人之行，以足为先', 10, FADE)]
    s += [T(470, 246, '故先字言步，不言位', 10, ZHE)]
    s += [T(470, 272, '居前而足不至者，非先', 9, INK)]
    s += concl(344, '先者，非位之謂，乃步之謂也')
    s += [seal()]
    return s


def f37():
    """037 仙：迁入山。"""
    s, _ = title_block('廣韻卷二　仙者遷也')
    # 山（两峰）
    s += ['<path d="M186,250 L248,150 L298,250" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += ['<path d="M280,250 L328,176 L376,250" fill="none" stroke="%s" stroke-width="1.4" stroke-opacity="0.9"/>' % FADE]
    s += [L(96, 250, 386, 250, 0.8, FADE)]
    # 人（侧影，向山行）
    s += ['<circle cx="128" cy="196" r="7" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += [L(128, 203, 128, 232, 1.3, ZHE), L(128, 232, 116, 250, 1.1, ZHE), L(128, 232, 140, 250, 1.1, ZHE)]
    s += [T(240, 278, '遷而入山，是謂之仙', 9, ZHE, 'middle')]
    s += [T(470, 130, '仙：遷也', 11, INK)]
    s += [T(470, 158, '釋名：仙，遷也', 9, FADE)]
    s += [T(470, 186, '遷入山也，故字從人', 9, FADE)]
    s += [T(470, 214, '老而不死曰仙', 9, FADE)]
    s += [T(470, 246, '不死者其說，遷者其字', 10, ZHE)]
    s += [T(470, 272, '故仙字義在「遷」，不在「壽」', 9, INK)]
    s += concl(344, '仙者，非不死之謂，乃遷之謂也')
    s += [seal()]
    return s


def f38():
    """038 蕭：蒿之萧，肃之萧。"""
    s, _ = title_block('廣韻卷二　蕭者蒿也')
    # 一束蒿草：三茎带叶
    for dx in (-18, 0, 18):
        s += ['<path d="M%d,238 Q%d,190 %d,150" fill="none" stroke="%s" stroke-width="1.2"/>' % (150 + dx, 150 + dx + dx // 3, 150 + dx * 2, INK if dx == 0 else FADE)]
    for dx, y in ((-34, 168), (-20, 182), (14, 176), (32, 190), (26, 148)):
        s += ['<path d="M%d,%d q-6,-8 -12,-4 q4,-8 12,-2" fill="none" stroke="%s" stroke-width="0.9"/>' % (150 + dx, y, ZHE)]
    s += [L(104, 238, 232, 238, 0.8, FADE)]
    s += [T(168, 276, '蒿生于野，秋則蕭然', 9, ZHE, 'middle')]
    s += [T(470, 130, '蕭：蒿也', 11, INK)]
    s += [T(470, 158, '又肅也', 10, FADE)]
    s += [T(470, 186, '詩：采蕭穫菽', 9, FADE)]
    s += [T(470, 214, '蕭墻之外，其貌肅然', 10, FADE)]
    s += [T(470, 246, '草至秋而聲息俱斂', 9, ZHE)]
    s += [T(470, 272, '故蕭字兼「艾」與「肅」', 9, INK)]
    s += concl(344, '蕭者，非蒿之謂，乃肅之謂也')
    s += [seal()]
    return s


def f39():
    """039 宵：屋下见月。"""
    s, _ = title_block('廣韻卷二　宵者夜也')
    # 宀（屋）
    s += ['<path d="M116,148 L172,116 L228,148" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [L(124, 148, 124, 238, 1.0, FADE), L(220, 148, 220, 238, 1.0, FADE)]
    s += [L(112, 238, 232, 238, 0.8, FADE)]
    # 屋下之月
    s += ['<circle cx="172" cy="196" r="17" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += ['<path d="M172,179 a17,17 0 0 1 0,34" fill="none" stroke="%s" stroke-width="0.8"/>' % ZHE]
    s += [T(172, 276, '宀下見月，是謂宵', 9, ZHE, 'middle')]
    s += [T(470, 130, '宵：夜也', 11, INK)]
    s += [T(470, 158, '从宀，宀下冥也', 9, FADE)]
    s += [T(470, 186, '月入屋下而人不見天', 9, FADE)]
    s += [T(470, 214, '又宵者小也', 10, FADE)]
    s += [T(470, 246, '宵人、宵雅，皆小之謂', 9, ZHE)]
    s += [T(470, 272, '夜者一日之小，故亦曰宵', 9, INK)]
    s += concl(344, '宵者，非夜之謂，乃小之謂也')
    s += [seal()]
    return s


def f40():
    """040 肴：杂陈之食。"""
    s, _ = title_block('廣韻卷二　肴者雜也')
    # 俎（几）
    s += [L(126, 214, 214, 214, 1.4, INK), L(136, 214, 136, 248, 1.0, FADE), L(204, 214, 204, 248, 1.0, FADE)]
    # 三味（三块不同形）
    s += ['<rect x="134" y="196" width="22" height="16" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += ['<circle cx="172" cy="204" r="10" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += ['<path d="M192,212 L202,196 L212,212 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += [T(172, 272, '骨體與菜，雜陳於俎', 9, ZHE, 'middle')]
    s += [T(470, 130, '肴：骨體也', 11, INK)]
    s += [T(470, 158, '凡非穀而食曰肴', 9, FADE)]
    s += [T(470, 186, '肉、菜、果、菹，皆得稱肴', 9, FADE)]
    s += [T(470, 214, '肴从肉，爻聲', 10, FADE)]
    s += [T(470, 246, '爻者交也，眾味相交', 9, ZHE)]
    s += [T(470, 272, '故肴字義在「雜」，不在「肉」', 9, INK)]
    s += concl(344, '肴者，非肉之謂，乃雜之謂也')
    s += [seal()]
    return s


def f41():
    """041 豪：豕鬣如笔管。"""
    s, _ = title_block('廣韻卷二　豪者長也')
    # 豕（猪身）
    s += ['<path d="M126,232 Q118,196 148,188 L206,188 Q232,192 232,212 Q232,232 214,232 Z" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += [L(126, 232, 238, 232, 0.8, FADE)]
    # 首（前伸）
    s += ['<path d="M126,214 L104,222 L112,232" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<circle cx="140" cy="200" r="2.2" fill="%s"/>' % INK]
    # 四足
    for x in (136, 156, 196, 216):
        s += [L(x, 232, x - 2, 248, 0.9, FADE)]
    # 背上刚毛（豪）
    for dx in (-18, -2, 14):
        s += ['<path d="M%d,188 L%d,150" stroke="%s" stroke-width="1.6"/>' % (180 + dx, 174 + dx, ZHE)]
        s += ['<path d="M%d,150 l3,-6 l2,6" fill="none" stroke="%s" stroke-width="0.9"/>' % (174 + dx, ZHE)]
    s += [T(180, 276, '豕背之剛毛，如筆管者', 9, ZHE, 'middle')]
    s += [T(470, 130, '豪：豕鬣如筆管者', 10, INK)]
    s += [T(470, 158, '說文：豪，豕鬣如筆管者', 9, FADE)]
    s += [T(470, 186, '亦州名，古鍾離國', 9, FADE)]
    s += [T(470, 214, '毛之長者謂豪', 10, FADE)]
    s += [T(470, 246, '人之長者亦謂豪', 10, ZHE)]
    s += [T(470, 272, '故豪字義在「長」，不在「彊」', 9, INK)]
    s += concl(344, '豪者，非彊之謂，乃長之謂也')
    s += [seal()]
    return s


def f42():
    """042 歌：声之上下如柯叶。"""
    s, _ = title_block('廣韻卷二　歌者柯也')
    # 一干
    s += [L(186, 248, 186, 140, 1.2, INK)]
    # 三枝错落（上下）
    s += ['<path d="M186,214 Q156,196 138,172" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<path d="M186,190 Q214,174 232,150" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<path d="M186,166 Q160,150 146,128" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    # 叶
    for x, y in ((132, 166), (238, 144), (140, 122), (196, 210)):
        s += ['<ellipse cx="%d" cy="%d" rx="8" ry="4" fill="none" stroke="%s" stroke-width="0.9" transform="rotate(-28 %d %d)"/>' % (x, y, ZHE, x, y)]
    s += [L(120, 248, 252, 248, 0.8, FADE)]
    s += [T(186, 276, '聲之上下，如柯之有葉', 9, ZHE, 'middle')]
    s += [T(470, 130, '歌：詠也', 11, INK)]
    s += [T(470, 158, '釋名：歌，柯也', 9, FADE)]
    s += [T(470, 186, '以聲吟詠上下', 9, FADE)]
    s += [T(470, 214, '如草木之有柯葉', 9, FADE)]
    s += [T(470, 246, '柯者枝，葉者聲', 10, ZHE)]
    s += [T(470, 272, '故歌字義在「柯」，不在「聲」', 9, INK)]
    s += concl(344, '歌者，非聲之謂，乃柯之謂也')
    s += [seal()]
    return s


def f43():
    """043 戈：平头戟，横刃内勾。"""
    s, _ = title_block('廣韻卷二　戈者句兵')
    # 柲（长柄）
    s += [L(196, 96, 196, 244, 1.3, INK)]
    # 横刃（内勾）
    s += ['<path d="M196,120 L256,112 L262,124 L204,134 Z" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += ['<path d="M196,112 L182,98 L206,100" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    # 镦（下端）
    s += [L(190, 244, 202, 244, 1.0, FADE)]
    s += ['<path d="M262,124 L272,140 L260,136" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += [T(206, 276, '横刃旁出而内勾', 9, ZHE, 'middle')]
    s += [T(470, 130, '戈：平頭戟也', 11, INK)]
    s += [T(470, 158, '干戈，古禾切', 9, FADE)]
    s += [T(470, 186, '橫刃旁出，用主勾啄', 9, FADE)]
    s += [T(470, 214, '不主直刺', 10, FADE)]
    s += [T(470, 246, '刺者直，勾者曲', 10, ZHE)]
    s += [T(470, 272, '故戈字義在「句」，不在「刺」', 9, INK)]
    s += concl(344, '戈者，非刺之謂，乃句之謂也')
    s += [seal()]
    return s


def f44():
    """044 麻：绩以为布。"""
    s, _ = title_block('廣韻卷二　麻者枲也')
    # 麻束（三茎）与分缕
    for dx in (-16, 0, 16):
        s += [L(178 + dx, 244, 178 + dx * 2, 150, 1.2, INK if dx == 0 else FADE)]
    s += [L(154, 186, 202, 186, 1.0, ZHE)]
    s += ['<path d="M154,186 q-14,4 -22,-4" fill="none" stroke="%s" stroke-width="0.9"/>' % ZHE]
    s += ['<path d="M202,186 q14,4 22,-4" fill="none" stroke="%s" stroke-width="0.9"/>' % ZHE]
    # 分缕（三细丝自束中散出）
    for k, dy in enumerate((-8, 0, 8)):
        s += ['<path d="M178,150 Q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="0.8"/>' % (168 + k, 132, 158 + k * 8, 112 + dy, ZHE)]
    s += [L(120, 244, 236, 244, 0.8, FADE)]
    s += [T(178, 276, '漚之、績之，乃成布', 9, ZHE, 'middle')]
    s += [T(470, 130, '麻：枲也', 11, INK)]
    s += [T(470, 158, '說文：麻，枲也', 9, FADE)]
    s += [T(470, 186, '从广从林', 9, FADE)]
    s += [T(470, 214, '生於田，漚於水，績於手', 9, FADE)]
    s += [T(470, 246, '三功而後成縷', 10, ZHE)]
    s += [T(470, 272, '故麻字義在「績」，不在「草」', 9, INK)]
    s += concl(344, '麻者，非枲之謂，乃績之謂也')
    s += [seal()]
    return s


def f45():
    """045 陽：山之南，水之北。"""
    s, _ = title_block('廣韻卷二　陽者向也')
    # 山（单峰）
    s += ['<path d="M120,244 L200,132 L280,244" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(104, 244, 300, 244, 0.8, FADE)]
    # 日（右上）与斜射之光
    s += ['<circle cx="318" cy="110" r="16" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    for d in ((-1, 1), (0, 1), (1, 1)):
        s += [L(318 + d[0] * 24, 110 + d[1] * 6, 318 + d[0] * 38, 110 + d[1] * 10, 0.7, ZHE, '4,3')]
    # 南坡受光（短斜线群）
    for t in range(4):
        x, y = 200 + t * 12, 132 + t * 26
        s += [L(x + 10, y + 6, x + 26, y + 18, 0.7, ZHE, '3,3')]
    s += [T(200, 276, '山南水北，向日之處為陽', 9, ZHE, 'middle')]
    s += [T(470, 130, '陽：高、明也', 11, INK)]
    s += [T(470, 158, '从阜，昜聲', 9, FADE)]
    s += [T(470, 186, '山南曰陽，水北曰陽', 9, FADE)]
    s += [T(470, 214, '向日者暖，背日者寒', 9, FADE)]
    s += [T(470, 246, '明者其果，向者其因', 10, ZHE)]
    s += [T(470, 272, '故陽字義在「向」，不在「明」', 9, INK)]
    s += concl(344, '陽者，非明之謂，乃向之謂也')
    s += [seal()]
    return s


def f46():
    """046 唐：大言无实。"""
    s, _ = title_block('廣韻卷二　唐者大言')
    # 口
    s += ['<path d="M150,200 q26,-14 52,0 q0,26 -26,26 q-26,-2 -26,-26 Z" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    # 言气外散
    for dy in (-16, 0, 16):
        s += ['<path d="M206,200 Q234,%d 262,%d" fill="none" stroke="%s" stroke-width="0.9"/>' % (200 + dy, 194 + dy * 2, ZHE)]
    # 空框（虚）
    s += ['<rect x="286" y="184" width="44" height="32" fill="none" stroke="%s" stroke-width="0.9" stroke-dasharray="5,4"/>' % FADE]
    s += [T(200, 276, '言大而中空，是謂唐', 9, ZHE, 'middle')]
    s += [T(470, 130, '唐：大言也', 11, INK)]
    s += [T(470, 158, '說文：唐，大言也', 9, FADE)]
    s += [T(470, 186, '亦州名，古唐堯之後', 9, FADE)]
    s += [T(470, 214, '大言者，其聲有餘而實不足', 9, FADE)]
    s += [T(470, 246, '故荒唐、唐捐，皆「空」義', 9, ZHE)]
    s += [T(470, 272, '故唐字義在「空」，不在「大」', 9, INK)]
    s += concl(344, '唐者，非大之謂，乃空之謂也')
    s += [seal()]
    return s


def f47():
    """047 庚：秋实庚庚。"""
    s, _ = title_block('廣韻卷二　庚者實也')
    # 三穗垂实
    for i, dx in enumerate((-34, 0, 34)):
        x = 170 + dx
        s += [L(x, 244, x, 150, 1.2, INK if i == 1 else FADE)]
        for k in range(4):
            y = 168 + k * 18
            s += ['<ellipse cx="%d" cy="%d" rx="4.5" ry="7" fill="none" stroke="%s" stroke-width="0.9"/>' % (x - 7, y, ZHE)]
            s += ['<ellipse cx="%d" cy="%d" rx="4.5" ry="7" fill="none" stroke="%s" stroke-width="0.9"/>' % (x + 7, y + 7, ZHE)]
    s += [L(112, 244, 228, 244, 0.8, FADE)]
    s += [T(170, 276, '秋時萬物，庚庚有實', 9, ZHE, 'middle')]
    s += [T(470, 130, '庚：位西方', 11, INK)]
    s += [T(470, 158, '說文：象秋時萬物庚庚有實', 9, FADE)]
    s += [T(470, 186, '庚庚者，堅實之貌', 9, FADE)]
    s += [T(470, 214, '又更也，償也', 9, FADE)]
    s += [T(470, 246, '實則可更，虛則不能', 10, ZHE)]
    s += [T(470, 272, '故庚字義在「實」，不在「更」', 9, INK)]
    s += concl(344, '庚者，非更之謂，乃實之謂也')
    s += [seal()]
    return s


def f48():
    """048 清：水澄见底。"""
    s, _ = title_block('廣韻卷二　清者澄也')
    # 水面
    s += [L(104, 168, 296, 168, 1.2, INK)]
    # 波纹（三道）
    for y in (186, 206, 226):
        s += ['<path d="M110,%d q22,-6 44,0 q22,6 44,0 q22,-6 44,0" fill="none" stroke="%s" stroke-width="0.8"/>' % (y, FADE)]
    # 底石（见底）
    s += ['<path d="M150,238 q10,-12 22,-2 q10,10 24,2 q8,-8 16,0" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    s += ['<path d="M228,240 q8,-8 18,-2 q8,8 16,2" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    s += [T(200, 276, '澄水見底，是謂清', 9, ZHE, 'middle')]
    s += [T(470, 130, '清：朖也', 11, INK)]
    s += [T(470, 158, '說文：澂水之貌', 9, FADE)]
    s += [T(470, 186, '从水，青聲', 9, FADE)]
    s += [T(470, 214, '非無濁，乃濁者見底', 9, FADE)]
    s += [T(470, 246, '澈者，無所隱', 10, ZHE)]
    s += [T(470, 272, '故清字義在「澈」，不在「潔」', 9, INK)]
    s += concl(344, '清者，非潔之謂，乃澈之謂也')
    s += [seal()]
    return s


def f49():
    """049 青：东方色，木生火。"""
    s, _ = title_block('廣韻卷二　青者生也')
    # 地面
    s += [L(104, 240, 300, 240, 0.8, FADE)]
    # 幼芽（两瓣）
    s += ['<path d="M200,240 L200,196" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M200,204 q-22,-6 -30,-20 q22,2 30,20" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += ['<path d="M200,206 q22,-6 30,-20 q-22,2 -30,20" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    # 根（三细线）
    for dx in (-10, 0, 10):
        s += ['<path d="M200,240 q%d,10 %d,18" fill="none" stroke="%s" stroke-width="0.7"/>' % (dx, dx * 2, FADE)]
    s += [T(200, 276, '木生火，其色青', 9, ZHE, 'middle')]
    s += [T(470, 130, '青：東方色也', 11, INK)]
    s += [T(470, 158, '說文：木生火，其色青', 9, FADE)]
    s += [T(470, 186, '从生从丹', 9, FADE)]
    s += [T(470, 214, '東方者春，春者生', 9, FADE)]
    s += [T(470, 246, '色者其表，生者其里', 10, ZHE)]
    s += [T(470, 272, '故青字義在「生」，不在「色」', 9, INK)]
    s += concl(344, '青者，非色之謂，乃生之謂也')
    s += [seal()]
    return s


def f50():
    """050 蒸：气上蒸。"""
    s, _ = title_block('廣韻卷二　蒸者升也')
    # 釜
    s += ['<path d="M140,214 L152,250 L208,250 L220,214" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += [L(132, 214, 228, 214, 1.2, INK)]
    # 火（下三束）
    for dx in (-16, 0, 16):
        s += ['<path d="M%d,262 q6,-10 0,-18 q-6,8 0,18" fill="none" stroke="%s" stroke-width="0.9"/>' % (180 + dx, ZHE)]
    # 蒸气（上三缕曲折上行）
    for dx, h in ((-12, 96), (0, 76), (12, 96)):
        s += ['<path d="M%d,206 q-8,-14 0,-26 q8,-12 0,-24" fill="none" stroke="%s" stroke-width="1.0"/>' % (180 + dx, ZHE)]
    s += [T(180, 292, '火在下，氣上行，是謂蒸', 9, ZHE, 'middle')]
    s += [T(470, 130, '蒸：析麻中榦也', 11, INK)]
    s += [T(470, 158, '又：火氣上行曰蒸', 9, FADE)]
    s += [T(470, 186, '从艸，烝聲', 9, FADE)]
    s += [T(470, 214, '麻榦析去，所存者蒸', 9, FADE)]
    s += [T(470, 246, '輕而上浮者，皆謂之蒸', 10, ZHE)]
    s += [T(470, 272, '故蒸字義在「升」，不在「火」', 9, INK)]
    s += concl(344, '蒸者，非火之謂，乃升之謂也')
    s += [seal()]
    return s


def f51():
    """051 登：上车、登场。"""
    s, _ = title_block('廣韻卷二　登者成也')
    # 三级台阶
    s += [L(104, 250, 300, 250, 0.8, FADE)]
    for k in range(3):
        x = 150 + k * 34
        s += [L(x, 250 - k * 26, x + 96, 250 - k * 26, 1.1, INK)]
        s += [L(x, 250 - k * 26, x, 250 - (k + 1) * 26 if k < 2 else 250 - k * 26, 0.7, FADE)]
    # 豆（器）在顶
    s += [L(180, 172, 206, 172, 1.0, ZHE), L(180, 172, 190, 196, 0.9, ZHE), L(206, 172, 196, 196, 0.9, ZHE), L(184, 196, 200, 196, 0.9, ZHE)]
    s += ['<ellipse cx="193" cy="166" rx="13" ry="5" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    s += [T(200, 280, '拾階而上，登而成之', 9, ZHE, 'middle')]
    s += [T(470, 130, '登：上車也', 11, INK)]
    s += [T(470, 158, '从癶，豆聲', 9, FADE)]
    s += [T(470, 186, '癶者，兩足分張', 9, FADE)]
    s += [T(470, 214, '穀登場曰登，人登第曰登', 9, FADE)]
    s += [T(470, 246, '升而有所就，乃謂之登', 10, ZHE)]
    s += [T(470, 272, '故登字義在「成」，不在「高」', 9, INK)]
    s += concl(344, '登者，非高之謂，乃成之謂也')
    s += [seal()]
    return s


def f52():
    """052 尤：赘疣。"""
    s, _ = title_block('廣韻卷二　尤者贅也')
    # 掌
    s += ['<rect x="126" y="214" width="96" height="30" rx="11" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    # 四指
    for i, x in enumerate((140, 158, 176, 194)):
        s += ['<rect x="%d" y="%d" width="12" height="%d" rx="6" fill="none" stroke="%s" stroke-width="1.0"/>' % (x, 196 - i, 22 + i, FADE)]
    # 拇指
    s += ['<path d="M126,222 q-20,-4 -26,-14" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    # 赘疣（掌上突起）
    s += ['<path d="M188,216 q14,-2 14,10 q0,10 -12,10" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<circle cx="196" cy="224" r="2" fill="%s"/>' % ZHE]
    s += [T(176, 276, '手之餘肉，是謂尤', 9, ZHE, 'middle')]
    s += [T(470, 130, '尤：異也', 11, INK)]
    s += [T(470, 158, '本作疣，手之贅也', 9, FADE)]
    s += [T(470, 186, '贅則異於常', 9, FADE)]
    s += [T(470, 214, '異則過，過則最', 9, FADE)]
    s += [T(470, 246, '故「尤」有過、有最、有異', 9, ZHE)]
    s += [T(470, 272, '故尤字義在「贅」，不在「最」', 9, INK)]
    s += concl(344, '尤者，非最之謂，乃贅之謂也')
    s += [seal()]
    return s


def f53():
    """053 侯：射侯之的。"""
    s, _ = title_block('廣韻卷二　侯者的也')
    # 布侯（一张悬布）
    s += ['<path d="M120,140 L120,244 M232,140 L232,244" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<rect x="120" y="152" width="112" height="76" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += ['<rect x="152" y="178" width="48" height="30" fill="none" stroke="%s" stroke-width="0.9"/>' % ZHE]
    # 鹄（中心）
    s += ['<circle cx="176" cy="193" r="6" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    # 箭（斜中鹄）
    s += ['<path d="M120,120 L172,190" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M172,190 l7,4 l-4,2" fill="none" stroke="%s" stroke-width="0.9"/>' % INK]
    s += [L(104, 248, 260, 248, 0.8, FADE)]
    s += [T(176, 278, '射而中者，謂之侯', 9, ZHE, 'middle')]
    s += [T(470, 130, '侯：射侯也', 11, INK)]
    s += [T(470, 158, '張布為之，中畫一鵠', 9, FADE)]
    s += [T(470, 186, '射中者為諸侯，故名', 9, FADE)]
    s += [T(470, 214, '諸侯者，爵也，本於射', 9, FADE)]
    s += [T(470, 246, '的者其形，爵者其用', 10, ZHE)]
    s += [T(470, 272, '故侯字義在「的」，不在「爵」', 9, INK)]
    s += concl(344, '侯者，非爵之謂，乃的之謂也')
    s += [seal()]
    return s


def f54():
    """054 幽：微而不可见。"""
    s, _ = title_block('廣韻卷二　幽者微也')
    # 两山夹一径
    s += ['<path d="M96,244 L150,150 L188,244" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += ['<path d="M204,244 L246,160 L300,244" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += [L(88, 244, 308, 244, 0.8, FADE)]
    # 径中一点微光
    s += ['<circle cx="196" cy="212" r="4" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += ['<circle cx="196" cy="212" r="11" fill="none" stroke="%s" stroke-width="0.6" stroke-dasharray="3,3"/>' % ZHE]
    s += [T(198, 276, '深谷一線，微而難見', 9, ZHE, 'middle')]
    s += [T(470, 130, '幽：隱也', 11, INK)]
    s += [T(470, 158, '从山，從幺幺', 9, FADE)]
    s += [T(470, 186, '幺者小，小而又小', 9, FADE)]
    s += [T(470, 214, '在山之深處，光不可及', 9, FADE)]
    s += [T(470, 246, '故幽非無光，乃光之微', 10, ZHE)]
    s += [T(470, 272, '故幽字義在「微」，不在「暗」', 9, INK)]
    s += concl(344, '幽者，非暗之謂，乃微之謂也')
    s += [seal()]
    return s


def f55():
    """055 侵：渐进。"""
    s, _ = title_block('廣韻卷二　侵者漸也')
    # 岸（左岸一线）
    s += [L(96, 200, 250, 200, 1.1, INK)]
    s += [L(96, 200, 96, 248, 0.8, FADE), L(250, 200, 250, 248, 0.8, FADE)]
    s += [L(96, 248, 300, 248, 0.8, FADE)]
    # 三级水线（渐涨）
    for k, y in enumerate((212, 226, 240)):
        x0 = 100 + k * 8
        s += ['<path d="M%d,%d q24,-5 48,0 q24,5 48,0 q24,-5 48,0" fill="none" stroke="%s" stroke-width="1.0"/>' % (x0, y, INK if k == 2 else FADE)]
    s += ['<path d="M240,214 L258,170" fill="none" stroke="%s" stroke-width="0.8" stroke-dasharray="4,3"/>' % ZHE]
    s += [T(180, 276, '水漸及岸，不覺其來', 9, ZHE, 'middle')]
    s += [T(470, 130, '侵：漸進也', 11, INK)]
    s += [T(470, 158, '說文：侵，漸進也', 9, FADE)]
    s += [T(470, 186, '从人从又，持帚', 9, FADE)]
    s += [T(470, 214, '侵晨、侵尋，皆漸之謂', 9, FADE)]
    s += [T(470, 246, '犯者其果，漸者其始', 10, ZHE)]
    s += [T(470, 272, '故侵字義在「漸」，不在「犯」', 9, INK)]
    s += concl(344, '侵者，非犯之謂，乃漸之謂也')
    s += [seal()]
    return s


def f56():
    """056 覃：长味、延及。"""
    s, _ = title_block('廣韻卷二　覃者延也')
    # 一株植物，根延（长）
    s += [L(180, 244, 180, 168, 1.2, INK)]
    s += ['<path d="M180,196 q-18,-6 -26,-16 q18,2 26,16" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    s += ['<path d="M180,196 q18,-6 26,-16 q-18,2 -26,16" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    # 长根（三道向下延展）
    for dx in (-6, 0, 6):
        s += ['<path d="M180,244 q%d,22 %d,40" fill="none" stroke="%s" stroke-width="0.8"/>' % (dx * 2, dx * 3, ZHE)]
    s += [L(120, 244, 240, 244, 0.8, FADE)]
    s += [T(180, 300, '其味長，其及遠', 9, ZHE, 'middle')]
    s += [T(470, 130, '覃：及也，延也', 11, INK)]
    s += [T(470, 158, '說文：覃，長味也', 9, FADE)]
    s += [T(470, 186, '从鹵从鹹省', 9, FADE)]
    s += [T(470, 214, '味之長者，久久不去', 9, FADE)]
    s += [T(470, 246, '故覃有「延及」之義', 10, ZHE)]
    s += [T(470, 272, '故覃字義在「延」，不在「深」', 9, INK)]
    s += concl(344, '覃者，非深之謂，乃延之謂也')
    s += [seal()]
    return s


def f57():
    """057 談：二人對語。"""
    s, _ = title_block('廣韻卷二　談者對語')
    # 两人相对（左人）
    s += ['<circle cx="128" cy="172" r="9" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M128,181 L128,214 L116,246 M128,214 L140,246" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    # 右人
    s += ['<circle cx="248" cy="172" r="9" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M248,181 L248,214 L236,246 M248,214 L260,246" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    # 中间对话（三层弧，双向）
    s += ['<path d="M156,178 q-10,8 0,16" fill="none" stroke="%s" stroke-width="0.9"/>' % ZHE]
    s += ['<path d="M220,178 q10,8 0,16" fill="none" stroke="%s" stroke-width="0.9"/>' % ZHE]
    s += ['<path d="M170,204 q18,-8 36,0" fill="none" stroke="%s" stroke-width="0.7"/>' % FADE]
    s += [L(96, 252, 292, 252, 0.8, FADE)]
    s += [T(188, 280, '二人相對而語，是謂談', 9, ZHE, 'middle')]
    s += [T(470, 130, '談：語也', 11, INK)]
    s += [T(470, 158, '从言，炎聲', 9, FADE)]
    s += [T(470, 186, '炎者，氣之上升相合', 9, FADE)]
    s += [T(470, 214, '一人言則曰言，二人語則曰談', 9, FADE)]
    s += [T(470, 246, '故談必有對，言可獨', 10, ZHE)]
    s += [T(470, 272, '故談字義在「對」，不在「說」', 9, INK)]
    s += concl(344, '談者，非說之謂，乃對之謂也')
    s += [seal()]
    return s


def f58():
    """058 鹽：煮卤成盐。"""
    s, _ = title_block('廣韻卷二　鹽者煮也')
    # 釜
    s += ['<path d="M136,196 L148,236 L212,236 L224,196" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += [L(128, 196, 232, 196, 1.1, INK)]
    # 卤水（釜内液面）
    s += [L(144, 208, 216, 208, 0.9, FADE)]
    # 火（三束）
    for dx in (-14, 0, 14):
        s += ['<path d="M%d,252 q5,-9 0,-16 q-5,7 0,16" fill="none" stroke="%s" stroke-width="0.8"/>' % (180 + dx, ZHE)]
    # 盐粒（旁一皿，三粒结晶）
    s += ['<path d="M246,214 q4,20 22,20 q18,0 22,-20" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    for dx, dy in ((0, 0), (12, -3), (24, 1)):
        s += ['<rect x="%d" y="%d" width="6" height="6" transform="rotate(45 %d %d)" fill="none" stroke="%s" stroke-width="0.9"/>' % (254 + dx, 208 + dy, 257 + dx, 211 + dy, ZHE)]
    s += [T(180, 282, '煮鹵為鹽，人功成之', 9, ZHE, 'middle')]
    s += [T(470, 130, '鹽：鹵也', 11, INK)]
    s += [T(470, 158, '从鹵，監聲', 9, FADE)]
    s += [T(470, 186, '海鹵、池鹵、井鹵', 9, FADE)]
    s += [T(470, 214, '鹵非鹽，煮之乃成', 9, FADE)]
    s += [T(470, 246, '天生其鹵，人成其鹽', 10, ZHE)]
    s += [T(470, 272, '故鹽字義在「煮」，不在「鹵」', 9, INK)]
    s += concl(344, '鹽者，非鹵之謂，乃煮之謂也')
    s += [seal()]
    return s


def f59():
    """059 添：益水。"""
    s, _ = title_block('廣韻卷二　添者益也')
    # 碗
    s += ['<path d="M132,196 q0,52 44,52 q44,0 44,-52" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += [L(128, 196, 224, 196, 1.1, INK)]
    # 碗中水面（两级：原有与添后）
    s += [L(140, 218, 212, 218, 0.8, FADE)]
    s += [L(140, 206, 212, 206, 0.9, ZHE)]
    # 添注（一线自上而下）
    s += [L(176, 118, 176, 186, 1.0, ZHE)]
    s += ['<path d="M176,186 q-4,6 0,8 q4,-2 0,-8" fill="none" stroke="%s" stroke-width="0.8"/>' % ZHE]
    s += [T(176, 276, '水不足而益之，是謂添', 9, ZHE, 'middle')]
    s += [T(470, 130, '添：益也', 11, INK)]
    s += [T(470, 158, '从水，忝聲', 9, FADE)]
    s += [T(470, 186, '益者，補其不足', 9, FADE)]
    s += [T(470, 214, '非增其有餘', 10, FADE)]
    s += [T(470, 246, '故添為「足」，不為「多」', 10, ZHE)]
    s += [T(470, 272, '故添字義在「足」，不在「加」', 9, INK)]
    s += concl(344, '添者，非加之謂，乃足之謂也')
    s += [seal()]
    return s


def f60():
    """060 咸：众口同味。"""
    s, _ = title_block('廣韻卷二　咸者皆也')
    # 盂
    s += ['<path d="M140,206 q4,44 40,44 q36,0 40,-44" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += [L(136, 206, 224, 206, 1.1, INK)]
    # 三粒（同味）
    for dx in (-16, 0, 16):
        s += ['<circle cx="%d" cy="220" r="5" fill="none" stroke="%s" stroke-width="1.0"/>' % (180 + dx, ZHE)]
    # 三张口味（上方三口形，皆向盂）
    for dx in (-26, 0, 26):
        s += ['<path d="M%d,164 q10,-6 20,0 q0,10 -10,10 q-10,-2 -10,-10 Z" fill="none" stroke="%s" stroke-width="0.8"/>' % (180 + dx, FADE)]
    s += [T(180, 282, '眾口同味，是謂咸', 9, ZHE, 'middle')]
    s += [T(470, 130, '咸：皆也，悉也', 11, INK)]
    s += [T(470, 158, '从口从戌', 9, FADE)]
    s += [T(470, 186, '口者眾口，戌者盡也', 9, FADE)]
    s += [T(470, 214, '味之同者曰咸', 10, FADE)]
    s += [T(470, 246, '同則皆，皆則悉', 10, ZHE)]
    s += [T(470, 272, '故咸字義在「同」，不在「盡」', 9, INK)]
    s += concl(344, '咸者，非盡之謂，乃同之謂也')
    s += [seal()]
    return s


def f61():
    """061 銜：马勒口中。"""
    s, _ = title_block('廣韻卷二　銜者勒也')
    # 马首侧影：颈自左下，面向前下
    s += ['<path d="M132,250 Q142,200 156,172 Q176,146 200,158 Q218,172 214,196 Q210,212 194,208 Q168,204 156,226 Q148,244 146,250 Z" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    # 耳
    s += ['<path d="M158,168 L162,146 L176,162" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    # 眼
    s += ['<circle cx="182" cy="176" r="2.6" fill="%s"/>' % INK]
    # 口（鼻端）
    s += ['<path d="M206,196 q8,2 8,8" fill="none" stroke="%s" stroke-width="1.0"/>' % INK]
    # 衔铁横穿口角，环与缰
    s += [L(192, 202, 226, 200, 1.5, ZHE)]
    s += ['<circle cx="232" cy="200" r="6" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    s += ['<path d="M238,200 Q252,208 258,222" fill="none" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(180, 276, '鐵在口中，是謂銜', 9, ZHE, 'middle')]
    s += [T(470, 130, '銜：馬勒口中也', 11, INK)]
    s += [T(470, 158, '从行从金', 9, FADE)]
    s += [T(470, 186, '勒者制之，銜者含之', 9, FADE)]
    s += [T(470, 214, '含而制，故曰銜', 10, FADE)]
    s += [T(470, 246, '引申為銜恩、銜恨', 9, ZHE)]
    s += [T(470, 272, '故銜字義在「勒」，不在「含」', 9, INK)]
    s += concl(344, '銜者，非含之謂，乃勒之謂也')
    s += [seal()]
    return s


def f62():
    """062 嚴：教命急也，威形敬实。"""
    s, _ = title_block('廣韻卷二　嚴者敬也')
    # 一人拱手端立
    s += ['<circle cx="170" cy="150" r="14" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M170,164 L170,206" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M170,176 L146,196" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<path d="M170,176 L194,196" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<path d="M170,206 L152,242 M170,206 L188,242" stroke="%s" stroke-width="1.0"/>' % FADE]
    # 合拱之形：两袖相并
    s += ['<circle cx="170" cy="196" r="9" fill="none" stroke="%s" stroke-width="0.9"/>' % ZHE]
    s += [T(170, 268, '拱手而立，是敬', 9, ZHE, 'middle')]
    # 界限：前方一竖
    s += ['<line x1="268" y1="120" x2="268" y2="250" stroke="' + ZHE + '" stroke-width="2" stroke-dasharray="5 4"/>']
    s += [T(280, 268, '界', 9, FADE)]
    s += [T(470, 130, '嚴：教命急也，威也敬也', 11, INK)]
    s += [T(470, 158, '从吅从厂，聲气相加', 9, FADE)]
    s += [T(470, 186, '威者其形，敬者其實', 9, FADE)]
    s += [T(470, 214, '不急則不立，不敬則不威', 10, FADE)]
    s += [T(470, 246, '避漢明帝諱，莊姓改嚴', 9, ZHE)]
    s += [T(470, 272, '故嚴之義在「敬」，不在「猛」', 9, INK)]
    s += concl(344, '嚴者，非猛之謂，乃敬之謂也')
    return s


def f63():
    """063 凡：常也、皆也，非一也。"""
    s, _ = title_block('廣韻卷二　凡者常也')
    s += ['<circle cx="196" cy="150" r="11" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<rect x="232" y="140" width="22" height="22" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<path d="M288,162 L300,140 L312,162 Z" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<path d="M176,200 q12,-14 24,0" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<path d="M252,200 m-6,0 a6,6 0 1,0 12,0 a6,6 0 1,0 -12,0" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += [L(150, 232, 344, 232, 1.8, ZHE)]
    s += [T(356, 236, '常', 10, ZHE)]
    s += [T(246, 272, '物各不同，而一線皆過之', 9, ZHE, 'middle')]
    s += [T(470, 130, '凡：常也、皆也、輕也、非一也', 11, INK)]
    s += [T(470, 160, '凡者，通例之謂', 9, FADE)]
    s += [T(470, 188, '非一一盡舉，乃舉其常', 9, FADE)]
    s += [T(470, 216, '故「凡」字下有千萬，而字只一筆', 10, FADE)]
    s += [T(470, 248, '本韻九字，二百六韻之最小', 9, ZHE)]
    s += [T(470, 274, '故凡之義在「常」，不在「皆」', 9, INK)]
    s += concl(344, '凡者，非皆之謂，乃常之謂也')
    return s


def f64():
    """064 董：督也正也固也，绳墨之事。"""
    s, _ = title_block('廣韻卷三　董者正也')
    # 垂线正木：一木横立，墨线自上下垂
    s += [L(150, 236, 300, 236, 2.0, INK)]
    s += [L(166, 236, 166, 128, 1.0, ZHE)]
    s += ['<path d="M150,128 L182,128" stroke="' + ZHE + '" stroke-width="1.0"/>']
    # 垂重（墨斗）
    s += ['<rect x="158" y="132" width="16" height="10" fill="none" stroke="' + ZHE + '" stroke-width="0.8"/>']
    s += [T(150, 268, '垂繩而正木，是董', 9, ZHE, 'middle')]
    s += [T(470, 130, '董：督也、正也、固也', 11, INK)]
    s += [T(470, 158, '董从艸从重，草之重者', 9, FADE)]
    s += [T(470, 186, '草既重，則須督以正之', 9, FADE)]
    s += [T(470, 214, '督者非責，正者非猛', 10, FADE)]
    s += [T(470, 246, '故董姓出隴西，董父好龍', 9, ZHE)]
    s += [T(470, 272, '故董之義在「正」，不在「責」', 9, INK)]
    s += concl(344, '董者，非督之謂，乃正之謂也')
    return s


def f65():
    """065 腫：寒热气钟聚。"""
    s, _ = title_block('廣韻卷三　腫者聚也')
    # 一身之形（侧影），气绕而聚于一处
    s += ['<path d="M198,120 q22,0 22,22 q0,22 -22,22 q-22,0 -22,-22 q0,-22 22,-22 Z" fill="none" stroke="' + INK + '" stroke-width="1.2"/>']
    s += ['<path d="M198,166 L198,236 M198,180 L176,206 M198,180 L220,206 M198,236 L182,262 M198,236 L214,262" fill="none" stroke="' + FADE + '" stroke-width="1.0"/>']
    # 气圈聚于肩
    for cx, cy, rr in ((236, 176, 14), (250, 190, 9), (242, 200, 6)):
        s += ['<circle cx="' + str(cx) + '" cy="' + str(cy) + '" r="' + str(rr) + '" fill="none" stroke="' + ZHE + '" stroke-width="1.0" stroke-dasharray="4 3"/>']
    s += [T(196, 288, '寒熱之氣鍾聚，是謂腫', 9, ZHE, 'middle')]
    s += [T(470, 130, '腫：疾也，癰也', 11, INK)]
    s += [T(470, 158, '釋名：腫，鍾也', 9, FADE)]
    s += [T(470, 186, '寒熱之氣鍾聚而為之', 9, FADE)]
    s += [T(470, 214, '鍾者聚，聚者不能散', 10, FADE)]
    s += [T(470, 246, '故塚曰冢，亦取高聚之義', 9, ZHE)]
    s += [T(470, 272, '故腫之義在「聚」，不在「病」', 9, INK)]
    s += concl(344, '腫者，非疾之謂，乃聚之謂也')
    return s


def f66():
    """066 講：和解也，两说相合。"""
    s, _ = title_block('廣韻卷三　講者和也')
    # 两半相合：左半右半各一弧，合成一整
    s += ['<path d="M188,150 a34,34 0 1,0 0,68" fill="none" stroke="' + INK + '" stroke-width="1.3"/>']
    s += ['<path d="M200,150 a34,34 0 1,1 0,68" fill="none" stroke="' + ZHE + '" stroke-width="1.3"/>']
    s += ['<line x1="200" y1="148" x2="200" y2="220" stroke="' + FADE + '" stroke-width="0.8" stroke-dasharray="4 3"/>']
    # 合缝
    s += [T(196, 268, '兩半相合，是講', 9, ZHE, 'middle')]
    # 二人对坐（简）
    s += ['<circle cx="288" cy="164" r="8" fill="none" stroke="' + FADE + '" stroke-width="0.9"/>']
    s += ['<path d="M268,206 q20,-16 20,0" fill="none" stroke="' + FADE + '" stroke-width="0.9"/>']
    s += ['<circle cx="332" cy="164" r="8" fill="none" stroke="' + FADE + '" stroke-width="0.9"/>']
    s += ['<path d="M352,206 q-20,-16 -20,0" fill="none" stroke="' + FADE + '" stroke-width="0.9"/>']
    s += [L(278, 190, 302, 190, 1.0, ZHE)]
    s += [L(318, 190, 342, 190, 1.0, ZHE)]
    s += [T(470, 130, '講：告也、謀也、論也', 11, INK)]
    s += [T(470, 158, '說文：講，和解也', 9, FADE)]
    s += [T(470, 186, '兩說相對，終須一合', 9, FADE)]
    s += [T(470, 214, '不合則爭，合則為講', 10, FADE)]
    s += [T(470, 246, '講堂、講席，皆取此義', 9, ZHE)]
    s += [T(470, 272, '故講之義在「和」，不在「說」', 9, INK)]
    s += concl(344, '講者，非論之謂，乃和之謂也')
    return s


def f67():
    """067 紙：砥也，平滑如砥石。"""
    s, _ = title_block('廣韻卷三　紙者砥也')
    # 砥石（下方厚石）与覆其上的一片纸
    s += [f'<path d="M126,216 L306,216 L292,266 L140,266 Z" fill="none" stroke="{INK}" stroke-width="1.3"/>']
    s += [L(126, 216, 306, 216, 1.4, INK)]
    # 纸：一片薄面自石面延展开
    s += [f'<path d="M120,206 L300,206 L312,216 L108,216 Z" fill="none" stroke="{ZHE}" stroke-width="1.2"/>']
    s += [f'<path d="M108,216 q10,-8 18,-2" fill="none" stroke="{ZHE}" stroke-width="0.9"/>']
    s += [L(140, 224, 292, 224, 0.6, FADE)]
    s += [L(150, 238, 282, 238, 0.7, FADE)]
    s += [L(160, 252, 272, 252, 0.6, FADE)]
    s += [T(212, 278, '紙覆砥石，其用在平', 9, ZHE, 'middle')]
    s += [T(470, 130, '紙：釋名曰砥也', 11, INK)]
    s += [T(470, 158, '平滑如砥石，故名紙', 9, FADE)]
    s += [T(470, 186, '後漢蔡倫以魚網敝布為之', 9, FADE)]
    s += [T(470, 214, '紙从糸，本縑帛之屬', 10, FADE)]
    s += [T(470, 246, '故紙之貴，不在白，在平', 9, ZHE)]
    s += [T(470, 272, '故紙之義在「砥」，不在「帛」', 9, INK)]
    s += concl(344, '紙者，非帛之謂，乃砥之謂也')
    return s


def f68():
    """068 旨：匕取甘者，味之美。"""
    s, _ = title_block('廣韻卷三　旨者美也')
    # 甘：口含一
    s += [f'<rect x="168" y="168" width="64" height="52" fill="none" stroke="{INK}" stroke-width="1.2"/>']
    s += [L(178, 194, 222, 194, 1.6, INK)]
    # 匕：勺形，自上而下取之
    s += [f'<path d="M232,124 q16,10 12,26 q-4,16 -20,14 q-14,-2 -10,-18 q3,-14 18,-22 Z" fill="none" stroke="{ZHE}" stroke-width="1.2"/>']
    s += [L(232, 130, 258, 108, 1.0, ZHE)]
    s += [T(200, 256, '匕取甘者，是謂旨', 9, ZHE, 'middle')]
    s += [T(470, 130, '旨：說文云美也，从匕甘', 11, INK)]
    s += [T(470, 158, '匕所以取，甘所以味', 9, FADE)]
    s += [T(470, 186, '取甘者而美之，故曰旨', 9, FADE)]
    s += [T(470, 214, '引申為旨意、宗旨', 10, FADE)]
    s += [T(470, 246, '旨酒、甘旨，皆味之美', 9, ZHE)]
    s += [T(470, 272, '故旨之義在「美」，不在「甘」', 9, INK)]
    s += concl(344, '旨者，非甘之謂，乃美之謂也')
    return s


def f69():
    """069 止：足也，足停而后有止意。"""
    s, _ = title_block('廣韻卷三　止者足也')
    # 足印：掌 + 五趾
    s += [f'<path d="M196,178 q30,-8 34,22 q4,30 -14,42 q-20,10 -30,-6 q-10,-18 10,-58 Z" fill="none" stroke="{INK}" stroke-width="1.3"/>']
    for dx, dy, rr in ((-16, 138, 6), (-4, 130, 5), (8, 132, 4), (18, 140, 3.4), (25, 152, 2.8)):
        s += [f'<circle cx="{208 + dx}" cy="{dy}" r="{rr}" fill="none" stroke="{FADE}" stroke-width="0.9"/>']
    s += [T(196, 268, '止者，足之形也', 9, ZHE, 'middle')]
    s += [T(470, 130, '止：停也、足也、禮也', 11, INK)]
    s += [T(470, 158, '止本為足，後借為停', 9, FADE)]
    s += [T(470, 186, '趾从止，即其本形', 9, FADE)]
    s += [T(470, 214, '足止而後身定，故有止意', 10, FADE)]
    s += [T(470, 246, '故基址、交阯，皆从止得義', 9, ZHE)]
    s += [T(470, 272, '故止之義在「足」，不在「停」', 9, INK)]
    s += concl(344, '止者，非停之謂，乃足之謂也')
    return s


def f70():
    """070 尾：末也，末则微。"""
    s, _ = title_block('廣韻卷三　尾者微也')
    # 身之末：一尾自躯后出，渐细而曲
    s += [f'<path d="M150,138 q10,-8 22,-4 L196,140" fill="none" stroke="{INK}" stroke-width="1.3"/>']
    s += [f'<path d="M196,140 q34,6 44,30 q8,20 -6,34 q-12,12 -26,4" fill="none" stroke="{ZHE}" stroke-width="1.1"/>']
    s += [f'<path d="M208,206 q-6,10 2,18" fill="none" stroke="{ZHE}" stroke-width="0.9"/>']
    s += [L(150, 138, 150, 232, 1.0, FADE)]
    s += [T(196, 268, '身之末曰尾，末則微', 9, ZHE, 'middle')]
    s += [T(470, 130, '尾：首尾也，末也', 11, INK)]
    s += [T(470, 158, '从尸从毛，兽尾之形', 9, FADE)]
    s += [T(470, 186, '身之末，故曰微', 9, FADE)]
    s += [T(470, 214, '尾聲、末尾，皆取其末', 10, FADE)]
    s += [T(470, 246, '本韻字多美、鬼、虺，皆微物', 9, ZHE)]
    s += [T(470, 272, '故尾之義在「微」，不在「後」', 9, INK)]
    s += concl(344, '尾者，非後之謂，乃微之謂也')
    return s


def f71():
    """071 語：与人语，必有受者。"""
    s, _ = title_block('廣韻卷三　語者與也')
    # 口出一线，接一耳
    s += [f'<circle cx="176" cy="176" r="15" fill="none" stroke="{INK}" stroke-width="1.2"/>']
    s += [L(176, 192, 176, 232, 1.1, INK)]
    s += [L(176, 200, 158, 222, 0.9, FADE)]
    s += [L(176, 200, 194, 222, 0.9, FADE)]
    # 语线：自口出，三节而达
    for x0, x1 in ((196, 236), (244, 284), (292, 322)):
        s += [L(x0, 176, x1, 176, 1.0, ZHE)]
    # 耳
    s += [f'<path d="M322,168 q14,-10 20,2 q6,14 -6,22 q-10,6 -14,-4" fill="none" stroke="{INK}" stroke-width="1.1"/>']
    s += [T(224, 268, '語必有受者，不然則獨語', 9, ZHE, 'middle')]
    s += [T(470, 130, '語：說文論也', 11, INK)]
    s += [T(470, 158, '从言吾聲，吾者我也', 9, FADE)]
    s += [T(470, 186, '我言而人听，是謂語', 9, FADE)]
    s += [T(470, 214, '故語與言別：言在己，語在與', 10, FADE)]
    s += [T(470, 246, '論語之語，亦取相答之義', 9, ZHE)]
    s += [T(470, 272, '故語之義在「與」，不在「言」', 9, INK)]
    s += concl(344, '語者，非言之謂，乃與之謂也')
    return s


def f72():
    """072 麌：牡鹿，麌麌群聚之貌。"""
    s, _ = title_block('廣韻卷三　麌者群也')
    for cx, cy, sc in ((150, 210, 1.0), (196, 196, 0.9), (240, 214, 0.85)):
        # 简鹿：身、腿、颈、头、角
        s += [f'<path d="M{cx - 26 * sc}, {cy} q{28 * sc},{-10 * sc} {52 * sc},0 l0,{12 * sc}" fill="none" stroke="{INK}" stroke-width="1.1"/>']
        s += [L(cx - 18 * sc, cy + 12 * sc, cx - 20 * sc, cy + 34 * sc, 0.9, FADE)]
        s += [L(cx + 16 * sc, cy + 12 * sc, cx + 18 * sc, cy + 34 * sc, 0.9, FADE)]
        s += [L(cx + 24 * sc, cy, cx + 26 * sc, cy - 22 * sc, 1.0, INK)]
        s += [f'<circle cx="{cx + 27 * sc}" cy="{cy - 26 * sc}" r="{4 * sc}" fill="none" stroke="{INK}" stroke-width="0.9"/>']
        s += [L(cx + 24 * sc, cy - 30 * sc, cx + 18 * sc, cy - 40 * sc, 0.8, ZHE)]
        s += [L(cx + 28 * sc, cy - 30 * sc, cx + 34 * sc, cy - 40 * sc, 0.8, ZHE)]
    s += [T(196, 274, '麌麌者，羣聚之貌', 9, ZHE, 'middle')]
    s += [T(470, 130, '麌：牡鹿也', 11, INK)]
    s += [T(470, 158, '又麌麌，羣聚之皃', 9, FADE)]
    s += [T(470, 186, '鹿之聚，故从鹿从吴', 9, FADE)]
    s += [T(470, 214, '一鹿为鹿，众鹿为麌麌', 10, FADE)]
    s += [T(470, 246, '本韻武二十四、甫十九，皆众聚之字', 9, ZHE)]
    s += [T(470, 272, '故麌之義在「羣」，不在「鹿」', 9, INK)]
    s += concl(344, '麌者，非鹿之謂，乃羣之謂也')
    return s


def f73():
    """073 姥：老母，或作姆，女师也。"""
    s, _ = title_block('廣韻卷三　姥者姆也')
    s += [DOT(100, 226, 16, INK)]
    s += [L(100, 242, 100, 304, 1.7, INK)]
    s += [L(100, 304, 86, 340, 1.7, INK), L(100, 304, 114, 340, 1.7, INK)]
    s += [L(100, 264, 134, 298, 1.7, INK)]
    s += [L(100, 268, 74, 292, 1.7, INK)]
    s += [L(68, 340, 74, 292, 2.2, ZHE)]
    s += [DOT(170, 272, 10, INK)]
    s += [L(170, 282, 170, 318, 1.6, INK)]
    s += [L(170, 318, 160, 342, 1.6, INK), L(170, 318, 180, 342, 1.6, INK)]
    s += [L(170, 292, 142, 300, 1.6, INK)]
    s += [T(140, 366, '老為其貌，師為其義', 9, ZHE, 'middle')]
    s += [T(470, 130, '姥：老母也，或作姆', 11, INK)]
    s += [T(470, 158, '姆者，女師也', 9, FADE)]
    s += [T(470, 186, '亦天姥山名，在今剡縣', 9, FADE)]
    s += [T(470, 214, '老非其義，乃其貌', 10, FADE)]
    s += [T(470, 246, '故姥之義在「師」，不在「老」', 9, ZHE)]
    s += [T(470, 276, '本韻户 23、古 21，皆人之聚居', 9, INK)]
    s += concl(344, '姥者，非老之謂，乃姆之謂也')
    s += seal()
    return s

def f74():
    """074 薺：薺菜生于野，成片则齐。"""
    s, _ = title_block('廣韻卷三　薺者齊也')
    for cx in (118, 196, 274):
        s += [L(cx, 296, cx, 322, 1.7, INK)]
        s += [L(cx, 296, cx, 262, 1.4, FADE)]
        s += [L(cx, 296, cx - 22, 288, 1.3, FADE), L(cx, 296, cx + 22, 290, 1.3, FADE)]
        s += [L(cx - 15, 308, cx - 2, 302, 1.2, FADE), L(cx + 15, 310, cx + 2, 304, 1.2, FADE)]
        s += [L(cx - 16, 327, cx + 16, 327, 1.2, FADE)]
    s += [L(84, 336, 308, 336, 2.0, ZHE)]
    s += [T(470, 130, '薺：草名，薺菜也', 11, INK)]
    s += [T(470, 158, '本韻首户濟，訓「齊也」', 9, FADE)]
    s += [T(470, 186, '濟濟多威儀之貌，亦此齊', 9, FADE)]
    s += [T(470, 214, '草之齊，人之齊，一齊字貫之', 10, FADE)]
    s += [T(470, 246, '故薺之義在「齊」，不在「菜」', 9, ZHE)]
    s += [T(470, 272, '本韻十三户、八十九字', 9, INK)]
    s += concl(344, '薺者，非草之謂，乃齊之謂也')
    s += seal()
    return s

def f75():
    """075 蟹：蟹脱壳曰解。"""
    s, _ = title_block('廣韻卷三　蟹者解也')
    s += ['<ellipse cx="150" cy="272" rx="44" ry="26" fill="none" stroke="%s" stroke-width="1.7"/>' % INK]
    s += [DOT(132, 258, 3, INK), DOT(168, 258, 3, INK)]
    s += [L(148, 256, 148, 244, 1.4, INK), L(152, 256, 152, 244, 1.4, INK)]
    s += [L(110, 282, 78, 300, 1.4, FADE), L(150, 296, 148, 314, 1.4, FADE), L(190, 282, 222, 300, 1.4, FADE)]
    s += [L(112, 264, 86, 252, 1.4, FADE), L(188, 264, 214, 252, 1.4, FADE)]
    s += [L(94, 296, 66, 282, 1.3, ZHE), L(94, 296, 64, 292, 1.3, ZHE)]
    s += [L(206, 296, 234, 282, 1.3, ZHE), L(206, 296, 238, 292, 1.3, ZHE)]
    s += ['<ellipse cx="270" cy="300" rx="34" ry="20" fill="none" stroke="%s" stroke-width="1.0" stroke-dasharray="4,3"/>' % FADE]
    s += [T(272, 336, '蜕殼', 8, FADE, 'middle')]
    s += [T(470, 130, '蟹：水蟲也', 11, INK)]
    s += [T(470, 158, '與「解」同户，解者，脫也', 9, FADE)]
    s += [T(470, 186, '解廌仁獸，一角而觸不直', 9, FADE)]
    s += [T(470, 214, '蟹之生，脫其故殼而後長', 10, FADE)]
    s += [T(470, 246, '故蟹之義在「解」，不在「蟲」', 9, ZHE)]
    s += [T(470, 272, '本韻十五户、四十五字', 9, INK)]
    s += concl(344, '蟹者，非蟲之謂，乃解之謂也')
    s += seal()
    return s

def f76():
    """076 駭：众惧功不成，故九河一曰徒骇。"""
    s, _ = title_block('廣韻卷三　駭者戒也')
    # 人仰身惊退
    s += [DOT(168, 236, 14, INK)]
    s += [L(168, 250, 186, 300, 1.8, INK)]
    s += [L(186, 300, 200, 340, 1.6, INK), L(186, 300, 168, 338, 1.6, INK)]
    s += [L(172, 268, 140, 250, 1.5, FADE), L(172, 268, 146, 284, 1.5, FADE)]
    # 界线与堤
    s += [L(70, 340, 330, 340, 2.0, ZHE)]
    for x in (110, 150, 190, 230, 270):
        s += [L(x, 340, x - 6, 322, 1.2, FADE)]
    s += [T(196, 314, '九河之一曰徒駭', 9, ZHE, 'middle')]
    s += [T(470, 130, '駭：驚也', 11, INK)]
    s += [T(470, 158, '又九河名，一曰徒駭', 9, FADE)]
    s += [T(470, 186, '禹疏九河，功衆懼不成', 9, FADE)]
    s += [T(470, 214, '衆懼者，駭之本義', 10, FADE)]
    s += [T(470, 246, '同韻有楷，訓「模也、式也、法也」', 9, ZHE)]
    s += [T(470, 272, '驚與戒，一韻之內相對而立', 9, INK)]
    s += concl(344, '駭者，非驚之謂，乃戒之謂也')
    s += seal()
    return s

def f77():
    """077 賄：五百珠为一琲，众石为磥，皆聚也。"""
    s, _ = title_block('廣韻卷三　賄者聚也')
    for k in range(7):
        cx = 92 + k * 20
        s += [DOT(cx, 222 + (6 if k % 2 else 0), 5, FADE)]
    s += [L(92, 222, 212, 222, 0.8, ZHE)]
    s += [T(152, 202, '珠五百枚曰一琲', 9, ZHE, 'middle')]
    for cx, r in ((120, 13), (146, 9), (102, 8), (132, 6)):
        s += ['<circle cx="%d" cy="286" r="%d" fill="none" stroke="%s" stroke-width="1.2"/>' % (cx, r, INK)]
    s += [T(124, 314, '衆石曰磥', 9, FADE, 'middle')]
    s += [L(240, 306, 258, 268, 1.5, FADE), L(258, 268, 282, 306, 1.5, FADE), L(258, 268, 262, 248, 1.3, FADE)]
    s += [T(266, 322, '山林崇積', 8, FADE, 'middle')]
    s += [T(470, 130, '賄：財也，又贈送也', 11, INK)]
    s += [T(470, 158, '同韻磥，衆石皃；磊，上同', 9, FADE)]
    s += [T(470, 186, '琲，珠五百枚；嶊，山林崇積', 9, FADE)]
    s += [T(470, 214, '財非一物，乃物之聚', 10, FADE)]
    s += [T(470, 246, '故賄之義在「聚」，不在「財」', 9, ZHE)]
    s += [T(470, 272, '本韻十七户、一百字', 9, INK)]
    s += concl(344, '賄者，非財之謂，乃聚之謂也')
    s += seal()
    return s

def f78():
    """078 海：天池也，以纳百川者。"""
    s, _ = title_block('廣韻卷三　海者納也')
    for y in (252, 276, 300, 324):
        s += [L(66, y, 214, 300, 1.2, FADE)]
    s += [L(214, 250, 214, 340, 1.8, INK)]
    s += [R(214, 262, 200, 68, 1.4, ZHE)]
    for y in (284, 300, 316):
        s += ['<path d="M242,%d q18,-7 36,0 t36,0 t36,0 t36,0" fill="none" stroke="%s" stroke-width="1.0"/>' % (y, FADE)]
    s += [T(470, 130, '海：說文曰天池也', 11, INK)]
    s += [T(470, 158, '以納百川者', 9, FADE)]
    s += [T(470, 186, '納者，受而不拒，容而不滿', 10, FADE)]
    s += [T(470, 214, '故海之義在「納」，不在「水」', 10, FADE)]
    s += [T(470, 246, '本韻駘、愷、宰、采，皆人之位', 9, ZHE)]
    s += [T(470, 272, '底本此頁可核二十户、六十六字', 9, INK)]
    s += concl(344, '海者，非水之謂，乃納之謂也')
    s += seal()
    return s

def f79():
    """079 軫：车后横木，车之所以转。"""
    s, _ = title_block('廣韻卷三　軫者轉也')
    s += ['<circle cx="160" cy="266" r="52" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += [DOT(160, 266, 6, ZHE)]
    for a in range(0, 360, 45):
        import math
        s += [L(160, 266, int(160 + 50 * math.cos(math.radians(a))), int(266 + 50 * math.sin(math.radians(a))), 0.8, FADE)]
    s += [L(160, 314, 330, 314, 2.2, ZHE)]
    s += [L(160, 326, 330, 326, 1.0, FADE)]
    s += [T(268, 302, '輿下横木曰軫', 9, ZHE, 'middle')]
    s += [T(470, 130, '軫：動也，車後横木也', 11, INK)]
    s += [T(470, 158, '横木承輿，軸贯其下', 9, FADE)]
    s += [T(470, 186, '车之所以能转者，在此一木', 10, FADE)]
    s += [T(470, 214, '故軫之義在「轉」，不在「木」', 9, ZHE)]
    s += [T(470, 246, '本韻引十四、愍十四、窘十', 9, FADE)]
    s += [T(470, 272, '引者開弓，亦一轉也', 9, INK)]
    s += concl(344, '軫者，非木之謂，乃轉之謂也')
    s += seal()
    return s

def f80():
    """080 凖：水停则平，所以度物。"""
    s, _ = title_block('廣韻卷三　凖者度也')
    s += [L(120, 236, 350, 236, 1.6, INK)]
    s += [L(120, 236, 120, 300, 1.2, INK), L(350, 236, 350, 300, 1.2, INK), L(120, 300, 350, 300, 1.2, INK)]
    for x in range(134, 348, 24):
        s += [L(x, 252, x, 290, 0.7, FADE)]
    s += [T(236, 320, '水平則止，故可度物', 10, ZHE, 'middle')]
    s += [L(448, 212, 620, 212, 2.0, ZHE)]
    s += [L(448, 212, 448, 176, 1.2, INK), L(620, 212, 620, 176, 1.2, INK)]
    s += [T(534, 162, '繩', 10, INK, 'middle')]
    s += [T(392, 246, '均也　平也　度也', 9, FADE)]
    s += [T(392, 274, '樂器名：狀如瑟，十三弦', 9, FADE)]
    s += [T(392, 300, '隱九尺，以應黄鍾之律', 9, FADE)]
    s += concl(344, '凖者，非平之謂，乃度之謂也')
    s += seal()
    return s

def f81():
    """081 吻：口边曰吻，物相合亦曰吻。"""
    s, _ = title_block('廣韻卷三　吻者合也')
    s += ['<path d="M206,138 q74,62 0,124" fill="none" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M282,138 q-74,62 0,124" fill="none" stroke="%s" stroke-width="2"/>' % INK]
    s += [T(244, 296, '口邊曰吻　物相合亦曰吻', 10, FADE, 'middle')]
    s += [T(448, 132, '吻：口吻，武粉切七', 11, INK)]
    s += [T(448, 160, '憤十四、惲十、忿二', 9, FADE)]
    s += [T(448, 188, '憤者懣也，惲者謀也', 9, FADE)]
    s += [T(448, 216, '氣在口邊，故同入一韻', 9, ZHE)]
    s += [T(448, 244, '八戶四十七字，韻內最小', 9, FADE)]
    s += concl(344, '吻者，非唇之謂，乃合之謂也')
    s += seal()
    return s

def f82():
    """082 隱：藏是形，微是质；櫽者正弓之器。"""
    s, _ = title_block('廣韻卷三　隱者微也')
    s += ['<path d="M150,300 q40,-96 76,-6 q-40,4 -76,6" fill="none" stroke="%s" stroke-width="2"/>' % INK]
    s += [L(150, 300, 150, 258, 1.0, FADE), L(226, 294, 226, 252, 1.0, FADE)]
    s += [L(150, 258, 226, 252, 0.8, FADE)]
    s += [T(188, 240, '弓', 10, ZHE, 'middle')]
    s += ['<path d="M272,236 q22,50 0,86" fill="none" stroke="%s" stroke-width="3"/>' % ZHE]
    s += [T(300, 268, '櫽', 10, ZHE)]
    s += [T(300, 290, '正弓之器', 9, FADE)]
    s += [T(410, 128, '隱：藏也　痛也　私也', 11, INK)]
    s += [T(410, 156, '安也　定也　又微也', 11, INK)]
    s += [T(410, 186, '七训并列，末一训曰微', 9, ZHE)]
    s += [T(410, 214, '微者，有其体而不显', 9, FADE)]
    s += [T(410, 242, '櫽括所以正弓，亦隱之力', 9, FADE)]
    s += concl(344, '隱者，非藏之謂，乃微之謂也')
    s += seal()
    return s

def f83():
    """083 阮：无义训，唯记其姓；音从「远」出。"""
    s, _ = title_block('廣韻卷三　阮者遠也')
    for k, (yy, col, sw) in enumerate([(262, FADE, 1.2), (286, INK, 1.6), (312, ZHE, 1.2)]):
        s += ['<path d="M120,%d q46,-%d 90,0 q50,-%d 96,0 q40,-%d 74,0" fill="none" stroke="%s" stroke-width="%s"/>' % (yy, 34 - k * 8, 26 - k * 6, 18 - k * 4, col, sw)]
    s += [T(210, 330, '山一重　遠一重', 9, FADE, 'middle')]
    s += [T(408, 128, '阮：姓出陳留，虞逺切三', 11, INK)]
    s += [T(408, 156, '底本於「阮」不注義，只注姓', 9, ZHE)]
    s += [T(408, 184, '反切下字曰「遠」，音從遠出', 9, FADE)]
    s += [T(408, 212, '次戶即「遠」，遙逺也', 9, FADE)]
    s += [T(408, 240, '一韻之骨，不在姓而在遠', 9, ZHE)]
    s += [T(408, 266, '婉二十為最大戶，柔順亦遠意', 9, FADE)]
    s += [T(408, 292, '偃十二：偃仰、僵也，亦卧而遠', 9, FADE)]
    s += concl(344, '阮者，非姓之謂，乃遠之謂也')
    s += seal()
    return s

def f84():
    """084 混：混沌者，阴阳未分。"""
    s, _ = title_block('廣韻卷三　混者未分也')
    s += ['<circle cx="214" cy="238" r="76" fill="none" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M214,162 a60,60 0 0,1 0,152 a46,50 0 0,1 0,-152" fill="none" stroke="%s" stroke-width="0.9" stroke-dasharray="5 5"/>' % FADE]
    s += [DOT(196, 218, 8, ZHE), DOT(232, 258, 8, INK)]
    s += [T(214, 334, '一圓之中，二氣未判', 9, FADE, 'middle')]
    s += [T(400, 128, '混：混流，一曰混沌', 11, INK)]
    s += [T(400, 156, '陰陽未分', 11, ZHE)]
    s += [T(400, 184, '未分非雜——雜是既分而亂', 9, FADE)]
    s += [T(400, 212, '未分是一體尚未開口', 9, FADE)]
    s += [T(400, 240, '混户十六，全韻最大', 9, FADE)]
    s += [T(400, 266, '內有鯀十二：治水无功，亦未分', 9, FADE)]
    s += [T(400, 292, '閫十：門限，一界之始', 9, FADE)]
    s += concl(344, '混者，非雜之謂，乃未分之謂也')
    s += seal()
    return s

def f85():
    """085 很：不听从也；非狠之狠。"""
    s, _ = title_block('廣韻卷三　很者違也')
    for k in range(3):
        yy = 200 + k * 34
        s += ['<path d="M140,%d L250,%d" stroke="%s" stroke-width="1.2"/>' % (yy, yy, FADE)]
        s += ['<path d="M250,%d l-12,-5 M250,%d l-12,5" stroke="%s" stroke-width="1.2"/>' % (yy, yy, FADE)]
    s += ['<path d="M140,302 L250,302" stroke="%s" stroke-width="2"/>' % ZHE]
    s += ['<path d="M140,302 l12,-5 M140,302 l12,5" stroke="%s" stroke-width="2"/>' % ZHE]
    s += [T(190, 336, '三行俱順　一行獨逆', 9, FADE, 'middle')]
    s += [T(410, 128, '很：很戻也，俗作狠', 11, INK)]
    s += [T(410, 156, '說文：很，不聽從也', 10, ZHE)]
    s += [T(410, 184, '很非凶狠——狠是後起俗字', 9, FADE)]
    s += [T(410, 212, '本義只在「不從」一處', 9, FADE)]
    s += [T(410, 240, '墾四：力也、耕也、治也', 9, FADE)]
    s += [T(410, 266, '一逆一耕，皆與順違', 9, FADE)]
    s += [T(410, 292, '全韻僅三戶八字', 9, FADE)]
    s += concl(344, '很者，非狠之謂，乃違之謂也')
    s += seal()
    return s

def f86():
    """086 旱：不雨曰旱，而其义在久。"""
    s, _ = title_block('廣韻卷三　旱者久也')
    s += ['<circle cx="180" cy="176" r="34" fill="none" stroke="%s" stroke-width="1.6"/>' % ZHE]
    for a in range(0, 360, 45):
        import math
        s += [L(int(180 + 44 * math.cos(math.radians(a))), int(176 + 44 * math.sin(math.radians(a))),
                int(180 + 54 * math.cos(math.radians(a))), int(176 + 54 * math.sin(math.radians(a))), 0.9, ZHE)]
    s += [L(120, 300, 350, 300, 1.4, INK)]
    for k, x in enumerate([150, 196, 244, 292, 330]):
        s += ['<path d="M%d,300 l-8,20 l12,8" fill="none" stroke="%s" stroke-width="0.9"/>' % (x, FADE)]
    s += [T(432, 128, '旱：不雨　胡笴切五', 11, INK)]
    s += [T(432, 156, '底本只訓「不雨」二字', 9, ZHE)]
    s += [T(432, 184, '不雨是樣子，久不下才是本', 9, FADE)]
    s += [T(432, 212, '䍐七：希也——稀少', 9, FADE)]
    s += [T(432, 240, '嬾五：惰也——遲緩', 9, FADE)]
    s += [T(432, 268, '久、稀、緩，同在一韻', 9, ZHE)]
    s += [T(432, 294, '故與緩同用', 9, FADE)]
    s += concl(344, '旱者，非無雨之謂，乃久之謂也')
    s += seal()
    return s

def f87():
    """087 緩：舒也；弦緩则力舒。"""
    s, _ = title_block('廣韻卷三　緩者舒也')
    s += ['<path d="M140,300 q56,-104 106,-8 q-56,6 -106,8" fill="none" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M140,300 C200,290 246,290 306,292" fill="none" stroke="%s" stroke-width="1.0" stroke-dasharray="6 5"/>' % FADE]
    s += [T(226, 322, '弦緩則力舒', 9, ZHE, 'middle')]
    s += [T(408, 128, '緩：舒也　胡管切十四', 11, INK)]
    s += [T(408, 156, '緩不是慢——慢是遲，舒是寬', 9, ZHE)]
    s += [T(408, 184, '弦張則急，弦弛則緩', 9, FADE)]
    s += [T(408, 212, '韌者張之，緩者弛之', 9, FADE)]
    s += [T(408, 240, '管十二：樂器，主當也', 9, FADE)]
    s += [T(408, 266, '十二律管，一管一音，其氣舒', 9, FADE)]
    s += [T(408, 292, '滿五、纂八：聚而後滿', 9, FADE)]
    s += concl(344, '緩者，非慢之謂，乃舒之謂也')
    s += seal()
    return s

def f88():
    """088 潸：淚下皃；一字而成户，窄韵之极。"""
    s, _ = title_block('廣韻卷三　潸者下也')
    s += [L(150, 210, 196, 210, 1.2, INK), L(226, 236, 272, 236, 1.2, INK), L(302, 210, 348, 210, 1.2, INK)]
    for x, y in [(173, 222), (249, 248), (325, 222)]:
        s += ['<path d="M%d,%d q4,12 0,20 q-4,8 0,16" fill="none" stroke="%s" stroke-width="1.6"/>' % (x, y, ZHE)]
    s += [T(248, 330, '淚下之皃', 10, FADE, 'middle')]
    s += [T(420, 128, '潸：淚下皃，數板切一', 11, INK)]
    s += [T(420, 156, '一戶只一字，全韻十二戶', 9, FADE)]
    s += [T(420, 184, '潸从水从散省：水散而下', 9, FADE)]
    s += [T(420, 212, '淚不落成點，落成線', 9, ZHE)]
    s += [T(420, 240, '睆七：大目也；眅一：目中白', 9, FADE)]
    s += [T(420, 266, '一韻尽是「眼與淚」', 9, FADE)]
    s += [T(420, 292, '赧四：慙而面赤', 9, FADE)]
    s += concl(344, '潸者，非水之謂，乃下之謂也')
    s += seal()
    return s

def f89():
    """089 產：生而见于外者。"""
    s, _ = title_block('廣韻卷三　產者出也')
    s += [L(120, 300, 340, 300, 1.4, INK)]
    for k, x in enumerate([150, 190, 230, 270, 310]):
        s += ['<path d="M%d,300 l-6,8" stroke="%s" stroke-width="0.7"/>' % (x, FADE)]
    s += ['<path d="M214,300 L214,206" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M214,232 q-40,-18 -54,4 q26,20 54,-4" fill="none" stroke="%s" stroke-width="1.6"/>' % ZHE]
    s += ['<path d="M214,214 q40,-20 56,2 q-28,20 -56,-2" fill="none" stroke="%s" stroke-width="1.6"/>' % ZHE]
    s += [T(214, 330, '生而見於外者', 10, FADE, 'middle')]
    s += [T(408, 128, '產：生也　所簡切十', 11, INK)]
    s += [T(408, 156, '又大籥，似笛三孔而短', 9, FADE)]
    s += [T(408, 184, '生是內事，出是外事', 9, ZHE)]
    s += [T(408, 212, '出土而後謂之產', 9, FADE)]
    s += [T(408, 240, '限五：界也——一界之定', 9, FADE)]
    s += [T(408, 266, '剗六：削也——削而後平', 9, FADE)]
    s += [T(408, 292, '出、界、削，同在一韻', 9, FADE)]
    s += concl(344, '產者，非生之謂，乃出之謂也')
    s += seal()
    return s

def f90():
    """090 銑：钟两角谓之铣，其处受光最明。"""
    s, _ = title_block('廣韻卷三　銑者光也')
    s += ['<path d="M196,150 L238,150 L238,196 L262,296 L172,296 L196,196 Z" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += ['<path d="M172,296 q46,14 90,0" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [DOT(196, 196, 6, ZHE), DOT(238, 196, 6, ZHE)]
    s += [L(196, 196, 160, 178, 1.0, ZHE), L(238, 196, 274, 178, 1.0, ZHE)]
    s += [T(217, 330, '兩角受光最明', 9, FADE, 'middle')]
    s += [T(410, 128, '銑：金之澤者　息典切十一', 11, INK)]
    s += [T(410, 156, '一曰小鑿　一曰鐘兩角', 9, ZHE)]
    s += [T(410, 184, '钟之两角，光所聚处', 9, FADE)]
    s += [T(410, 212, '故銑之義在光，不在金', 9, FADE)]
    s += [T(410, 240, '顯五：明也、光也', 9, FADE)]
    s += [T(410, 266, '泫十四：露光，亦涕流之皃', 9, FADE)]
    s += [T(410, 292, '一韻两光：钟角与露华', 9, ZHE)]
    s += concl(344, '銑者，非金之謂，乃光之謂也')
    s += seal()
    return s

def f91():
    """091 獮：秋猎曰獮，獮杀也——杀以时行。"""
    s, _ = title_block('廣韻卷三　獮者時也')
    s += ['<circle cx="216" cy="222" r="74" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [L(216, 148, 216, 296, 0.8, FADE), L(142, 222, 290, 222, 0.8, FADE)]
    s += ['<path d="M216,222 L268,258" stroke="%s" stroke-width="1.0" stroke-dasharray="4 3"/>' % FADE]
    s += ['<path d="M216,296 A74,74 0 0,1 290,222" fill="none" stroke="%s" stroke-width="3.4"/>' % ZHE]
    s += [T(216, 320, '右下者秋，秋主殺', 9, FADE, 'middle')]
    s += [T(410, 128, '獮：秋獵曰獮，獮殺也', 11, INK)]
    s += [T(410, 156, '息淺切十三', 9, FADE)]
    s += [T(410, 184, '猎非好杀，杀以时行', 9, ZHE)]
    s += [T(410, 212, '秋气肃，故其名如此', 9, FADE)]
    s += [T(410, 240, '本韵最大户却是輭（柔也）十七', 9, FADE)]
    s += [T(410, 266, '肃杀之时，亦有柔者', 9, FADE)]
    s += [T(410, 292, '此一韵之两面', 9, ZHE)]
    s += concl(344, '獮者，非殺之謂，乃時之謂也')
    s += seal()
    return s

def f92():
    """092 篠：细竹也——未大而有节。"""
    s, _ = title_block('廣韻卷三　篠者細也')
    for i, x in enumerate([176, 198, 222, 246, 270]):
        top = 128 + (i % 3) * 12
        s += [L(x + (i - 2) * 3, top, x, 300, 1.6, INK)]
        for y in range(top + 34, 292, 44):
            s += [L(x - 4, y, x + 4, y, 1.0, FADE)]
        s += [L(x, top + 10, x + 11, top - 1, 1.2, FADE)]
        s += [L(x, top + 22, x - 11, top + 10, 1.2, FADE)]
    s += [L(166, 300, 282, 300, 1.4, INK)]
    s += ['<circle cx="222" cy="200" r="3.4" fill="%s"/>' % ZHE]
    s += [T(222, 322, '一竿之上，节节相属', 9, FADE, 'middle')]
    s += [T(410, 128, '篠：細竹也　先鳥切七', 11, INK)]
    s += [T(410, 158, '竹以「細」名，不以其長', 9, ZHE)]
    s += [T(410, 186, '細者未成材，而節已具', 9, FADE)]
    s += [T(410, 214, '故少年之德，在先有節', 9, FADE)]
    s += [T(410, 242, '本韵最大户杳（冥也、深也）十五', 9, FADE)]
    s += [T(410, 268, '细则入微，微则能深', 9, ZHE)]
    s += concl(344, '篠者，非竹之謂，乃細之謂也')
    s += seal()
    return s

def f93():
    """093 小：微也——小在末梢，不在数量。"""
    s, _ = title_block('廣韻卷三　小者末也')
    s += [L(150, 232, 300, 208, 2.0, INK)]
    s += [L(232, 220, 262, 190, 1.6, INK)]
    s += [L(266, 213, 292, 182, 1.4, INK)]
    s += [L(196, 222, 206, 254, 1.2, FADE)]
    s += ['<circle cx="300" cy="208" r="4.4" fill="%s"/>' % ZHE]
    s += [T(300, 188, '末', 9, ZHE, 'middle')]
    s += [T(222, 322, '木末曰杪，禾芒曰秒', 9, FADE, 'middle')]
    s += [T(410, 128, '小：微也　思兆切二', 11, INK)]
    s += [T(410, 158, '不小其数，小其位', 9, ZHE)]
    s += [T(410, 186, '杪者木之末，秒者禾之芒', 9, FADE)]
    s += [T(410, 214, '眇者一目之小，篠者一竹之细', 9, FADE)]
    s += [T(410, 242, '皆在端，不在量', 9, FADE)]
    s += [T(410, 268, '故最小之字，能状至微之物', 9, ZHE)]
    s += concl(344, '小者，非少之謂，乃末之謂也')
    s += seal()
    return s

def f94():
    """094 巧：巧不在心，在手——绞、抓、搅、挠、拗。"""
    s, _ = title_block('廣韻卷三　巧者手也')
    for k in range(5):
        x0 = 150 + k * 28
        s += [L(x0, 208, x0 + 28, 232, 2.0, INK)]
        s += [L(x0, 232, x0 + 28, 208, 2.0, ZHE)]
    s += [L(150, 186, 150, 208, 1.0, FADE), L(290, 208, 290, 230, 1.0, FADE)]
    s += [L(150, 232, 150, 254, 1.0, FADE), L(290, 232, 290, 254, 1.0, FADE)]
    s += [T(220, 300, '两绳相绞，一正一邪', 9, FADE, 'middle')]
    s += [T(410, 128, '巧：好也、能也　苦絞切二', 11, INK)]
    s += [T(410, 158, '又一读：巧偽，苦教切', 9, ZHE)]
    s += [T(410, 186, '同一字，一声之转，褒贬分', 9, FADE)]
    s += [T(410, 214, '本韵诸户多是手上的动作', 9, FADE)]
    s += [T(410, 242, '絞、爪、攪、撓、拗、抓', 9, FADE)]
    s += [T(410, 268, '故巧不在心，而在手', 9, ZHE)]
    s += concl(344, '巧者，非心之謂，乃手之謂也')
    s += seal()
    return s


def f95():
    """095 晧：日将落而光白——晧是久照。"""
    s, _ = title_block('廣韻卷三　晧者久照')
    s += ['<circle cx="216" cy="232" r="52" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += [L(120, 262, 312, 262, 2.2, INK)]
    s += [L(150, 168, 178, 168, 1.2, FADE), L(216, 156, 216, 156.1, 1.0, FADE)]
    s += [L(252, 168, 280, 174, 1.2, FADE), L(140, 196, 164, 202, 1.2, FADE)]
    s += ['<circle cx="216" cy="228" r="3.2" fill="%s"/>' % ZHE]
    s += [T(216, 300, '日没于地，光犹白', 9, FADE, 'middle')]
    s += [T(410, 128, '晧：光也、明也、日出皃　胡老切', 11, INK)]
    s += [T(410, 158, '以「老」切晧，非偶然', 9, ZHE)]
    s += [T(410, 186, '本韵有老、考、早、草、道、宝', 9, FADE)]
    s += [T(410, 214, '皆经时而成、历久乃见', 9, FADE)]
    s += [T(410, 242, '日初出为昕，正午为明', 9, FADE)]
    s += [T(410, 268, '既久照而白，乃谓之晧', 9, ZHE)]
    s += concl(344, '晧者，非明之謂，乃久照之謂也')
    s += seal()
    return s


def f96():
    """096 哿：嘉也——嘉者，口许之也。"""
    s, _ = title_block('廣韻卷三　哿者口也')
    s += [L(158, 210, 268, 210, 1.8, INK)]
    s += ['<path d="M158,210 Q213,266 268,210" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += [L(160, 210, 160, 196, 0.9, FADE), L(266, 210, 266, 196, 0.9, FADE)]
    for k in range(3):
        y = 216 + k * 14
        s += [L(284, y, 306 + k * 6, y - 4, 1.1, FADE)]
    s += ['<circle cx="213" cy="248" r="3.0" fill="%s"/>' % ZHE]
    s += [T(213, 320, '口之所出，曰可曰我', 9, FADE, 'middle')]
    s += [T(410, 128, '哿：嘉也　古我切四', 11, INK)]
    s += [T(410, 158, '嘉者，许之也——许从口出', 9, ZHE)]
    s += [T(410, 186, '本韵尽是口头之字：我、可、叵', 9, FADE)]
    s += [T(410, 214, '爹（人呼父）、爸（父也）、坐、跛', 9, FADE)]
    s += [T(410, 242, '人称、否定、身体——语之最古三者', 9, FADE)]
    s += [T(410, 268, '故嘉不在书，在口', 9, ZHE)]
    s += concl(344, '哿者，非嘉之謂，乃口之謂也')
    s += seal()
    return s


def f97():
    """097 果：果敢在前，木实在后——先决后成。"""
    s, _ = title_block('廣韻卷三　果者決也')
    s += ['<circle cx="216" cy="226" r="48" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += [L(216, 178, 216, 158, 1.6, INK), L(216, 168, 234, 160, 1.2, FADE)]
    s += [L(170, 226, 262, 226, 1.6, ZHE)]
    s += ['<circle cx="216" cy="226" r="3.0" fill="%s"/>' % ZHE]
    s += ['<circle cx="202" cy="248" r="2.4" fill="%s"/>' % FADE]
    s += ['<circle cx="230" cy="248" r="2.4" fill="%s"/>' % FADE]
    s += [T(216, 318, '一果两义：木实与果断', 9, FADE, 'middle')]
    s += [T(410, 128, '果：果敢、勝也、定也、剋也', 11, INK)]
    s += [T(410, 156, '又：木實也，果不熟為荒', 9, ZHE)]
    s += [T(410, 184, '训序先决而后实，非偶然', 9, FADE)]
    s += [T(410, 212, '心中先有必行，树上才有必结', 9, FADE)]
    s += [T(410, 240, '故做成了的事，叫果', 9, FADE)]
    s += [T(410, 266, '果者，事之必至者也', 9, ZHE)]
    s += concl(344, '果者，非實之謂，乃決之謂也')
    s += seal()
    return s


def f98():
    """098 馬：说文曰怒也、武也，象头髦尾四足之形。"""
    s, _ = title_block('廣韻卷三　馬者武也')
    s += [L(196, 226, 272, 222, 2.0, INK)]
    s += [L(196, 226, 176, 202, 1.8, INK)]
    s += [L(176, 202, 186, 190, 1.2, FADE)]
    s += [L(232, 254, 232, 258, 0.1, FADE)]
    for x in [206, 228, 250, 268]:
        s += [L(x, 226, x + (2 if x > 240 else -2), 300, 1.6, INK)]
    s += [L(272, 222, 292, 252, 1.4, INK)]
    s += [L(272, 222, 286, 258, 1.0, FADE)]
    s += ['<circle cx="176" cy="202" r="3.0" fill="%s"/>' % ZHE]
    s += [T(232, 320, '四足、头、髦、尾——象形', 9, FADE, 'middle')]
    s += [T(410, 128, '馬：說文曰怒也、武也', 11, INK)]
    s += [T(410, 156, '又：象頭髦尾四足之形　莫下切', 9, FADE)]
    s += [T(410, 184, '不先训为畜，先训为怒与武', 9, ZHE)]
    s += [T(410, 212, '马之性，在其不驯', 9, FADE)]
    s += [T(410, 240, '故以大司马之官当其名', 9, FADE)]
    s += [T(410, 266, '武之字，从马得气', 9, ZHE)]
    s += concl(344, '馬者，非畜之謂，乃武之謂也')
    s += seal()
    return s


def f99():
    """099 養：育也、樂也、飾也，字从羊食。飼者給之，養者成之。"""
    s, _ = title_block('廣韻卷三　養者成也')
    # 左：飼——小羊低头就食
    s += [L(110, 254, 150, 252, 1.8, INK)]
    for x in [114, 126, 138, 148]:
        s += [L(x, 253, x - 1, 270, 1.3, INK)]
    s += [L(150, 253, 160, 262, 1.5, INK)]
    s += ['<ellipse cx="168" cy="270" rx="8" ry="6.5" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(160, 262, 166, 266, 1.0, FADE)]
    s += [L(110, 254, 102, 248, 1.0, INK)]
    s += [L(102, 248, 108, 252, 0.8, FADE)]
    # 碗在羊首之下
    s += ['<path d="M146,278 Q186,310 226,278" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += [L(146, 278, 226, 278, 1.6, INK)]
    s += [L(164, 300, 208, 300, 1.2, FADE)]
    for x in [180, 188, 198]:
        s += [L(x, 296, x - 1, 268, 1.0, FADE)]
    s += [T(170, 332, '飼', 13, FADE, 'middle')]
    # 右：養——大羊昂首
    s += [L(270, 238, 338, 234, 2.2, INK)]
    for x in [274, 292, 314, 334]:
        s += [L(x, 236, x - 1, 298, 1.4, INK)]
        s += [L(x - 1, 298, x + 3, 296, 0.9, INK)]
    s += [L(336, 234, 344, 212, 1.8, INK)]
    s += ['<ellipse cx="350" cy="206" rx="9" ry="7" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(342, 200, 336, 192, 1.0, FADE)]
    s += [L(272, 236, 262, 246, 1.0, INK)]
    s += [L(262, 246, 268, 252, 0.8, FADE)]
    s += [T(306, 332, '養', 13, FADE, 'middle')]
    # 二者之間一道赭線
    s += [L(242, 264, 256, 260, 1.0, ZHE, '3,3')]
    s += [DOT(244, 264, 2.4)]
    s += [T(410, 128, '養：說文作「育也、樂也、飾也」', 11, INK)]
    s += [T(410, 156, '又：字从羊食　余兩切', 9, FADE)]
    s += [T(410, 184, '从羊从食，字形只说得飼', 9, ZHE)]
    s += [T(410, 212, '训作育、作樂、作飾，才说得出成', 9, FADE)]
    s += [T(410, 240, '飼者給之，一時之事', 9, FADE)]
    s += [T(410, 266, '養者使之長，日後之事', 9, ZHE)]
    s += concl(344, '養者，非飼之謂，乃成之謂也')
    s += seal()
    return s


def f100():
    """100 蕩：大也；一韵多「不明」之字——日无光、月不明、目无睛。"""
    s, _ = title_block('廣韻卷三　蕩者大也')
    # 水大平漫：三道渐宽的弧
    s += ['<path d="M120,262 Q240,250 360,262" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += ['<path d="M104,282 Q240,266 376,282" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += ['<path d="M92,300 Q240,282 388,300" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    # 日轮，下半被一道淡带遮
    s += ['<circle cx="248" cy="150" r="30" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += ['<rect x="212" y="150" width="72" height="22" fill="%s" stroke="none"/>' % PAPER]
    s += [L(212, 150, 284, 150, 1.0, FADE)]
    s += [L(212, 172, 284, 172, 1.0, FADE)]
    s += [DOT(248, 140, 3.0)]
    s += [T(248, 208, '日 不 明', 11, ZHE, 'middle')]
    s += [T(248, 226, '（曭：日不明也）', 8, FADE, 'middle')]
    s += [T(240, 330, '水大平漫，目無所據', 9, FADE, 'middle')]
    s += [T(410, 128, '蕩：大也；又水名，出湯隂；又姓', 11, INK)]
    s += [T(410, 156, '徒朗切　一韻二十三戶', 9, FADE)]
    s += [T(410, 184, '韻內別有「盪」：滌器、摇動', 9, ZHE)]
    s += [T(410, 212, '後世「動蕩」之蕩，本作盪', 9, FADE)]
    s += [T(410, 240, '此蕩之義，在平廣，不在摇', 9, FADE)]
    s += [T(410, 266, '大而無涯，故一韻多「不明」', 9, ZHE)]
    s += concl(344, '蕩者，非動之謂，乃大之謂也')
    s += seal()
    return s


def f101():
    """101 梗：梗直也。直者不曲，横则为阻。"""
    s, _ = title_block('廣韻卷三　梗者直也')
    # 直木为干
    s += [L(238, 140, 238, 302, 2.2, INK)]
    s += [L(246, 140, 246, 302, 1.2, FADE)]
    s += [L(238, 140, 246, 140, 1.6, INK)]
    s += [L(240, 176, 216, 158, 1.2, INK)]
    s += [L(240, 200, 264, 182, 1.2, INK)]
    s += [L(242, 302, 268, 310, 1.0, FADE)]
    s += [L(242, 302, 216, 310, 1.0, FADE)]
    # 横流遇干而止
    s += [L(112, 250, 232, 250, 1.6, ZHE)]
    s += [L(112, 262, 232, 262, 1.0, ZHE)]
    s += [DOT(234, 250, 3.0)]
    s += [T(170, 226, '直', 12, ZHE, 'middle')]
    s += [T(300, 250, '橫則為阻', 10, FADE, 'start')]
    s += [T(240, 330, '一木挺立，不曲者橫而塞之', 9, FADE, 'middle')]
    s += [T(410, 128, '梗：梗直也；又桔梗藥名　古杏切', 11, INK)]
    s += [T(410, 156, '底本不训「塞」，只训「直」', 9, ZHE)]
    s += [T(410, 184, '木之直干为梗，人之刚直亦为梗', 9, FADE)]
    s += [T(410, 212, '硬而不肯曲，横在那里便成阻塞', 9, FADE)]
    s += [T(410, 240, '褒贬二义，只在一「不曲」', 9, ZHE)]
    s += concl(344, '梗者，非塞之謂，乃直之謂也')
    s += seal()
    return s


def f102():
    """102 耿：耿介也、耿耿不安也。微而不灭之光，故为介。"""
    s, _ = title_block('廣韻卷三　耿者介也')
    # 夜色：几道淡横线
    s += [L(96, 292, 384, 292, 1.2, FADE)]
    s += [L(120, 306, 360, 306, 0.8, FADE)]
    # 一点不灭之光
    s += ['<circle cx="240" cy="176" r="5" fill="%s"/>' % ZHE]
    for dx, dy in [(0, -1), (1, 0), (-1, 0), (0, 1), (1, -1), (-1, -1)]:
        s += [L(240 + dx * 16, 176 + dy * 16, 240 + dx * 26, 176 + dy * 26, 0.9, FADE)]
    s += [T(240, 226, '微而不滅', 11, ZHE, 'middle')]
    s += [T(240, 330, '一點在夜，四圍皆暗', 9, FADE, 'middle')]
    s += [T(410, 128, '耿：耿介也；又耿耿不安也　古幸切', 11, INK)]
    s += [T(410, 156, '又姓：晉大夫趙夙滅耿，因封焉', 9, FADE)]
    s += [T(410, 184, '耿介，非大亮，是那點不肯滅的光', 9, ZHE)]
    s += [T(410, 212, '光小而恒，故能介；介者，不隨人轉', 9, FADE)]
    s += [T(410, 240, '耿耿不寐——《詩》以微光写忧', 9, FADE)]
    s += [T(410, 266, '五戶十五字，上聲最小之韻', 9, ZHE)]
    s += concl(344, '耿者，非明之謂，乃介之謂也')
    s += seal()
    return s


def f103():
    """103 靜：安、謀、和、息。止於面，動於下——靜非空。"""
    s, _ = title_block('廣韻卷三　靜者備也')
    # 水面两条平线
    s += [L(104, 216, 384, 216, 1.8, INK)]
    s += [L(104, 226, 384, 226, 1.0, FADE)]
    # 水下三道曲流（赭）
    s += ['<path d="M132,258 Q168,244 204,258" fill="none" stroke="%s" stroke-width="1.6"/>' % ZHE]
    s += ['<path d="M196,286 Q244,268 292,286" fill="none" stroke="%s" stroke-width="1.6"/>' % ZHE]
    s += ['<path d="M252,314 Q296,300 340,314" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [DOT(204, 258, 2.6)]
    s += [T(300, 200, '止於面', 9, FADE, 'start')]
    s += [T(300, 262, '動於下', 9, ZHE, 'start')]
    s += [T(240, 324, '水面不摇，水下不空', 9, FADE, 'middle')]
    s += [T(410, 128, '靜：安也、謀也、和也、息也', 11, INK)]
    s += [T(410, 156, '疾郢切　一韻十六戶', 9, FADE)]
    s += [T(410, 184, '四義并出：身安、心謀、氣和、事息', 9, FADE)]
    s += [T(410, 212, '一无所有，不叫静；四者俱到，才叫静', 9, ZHE)]
    s += [T(410, 240, '韻内有穽、阱、猙、癭、痙', 9, FADE)]
    s += [T(410, 266, '坑、獸、瘤、病皆在，故知静非空', 9, ZHE)]
    s += concl(344, '靜者，非空之謂，乃備之謂也')
    s += seal()
    return s


def f104():
    """104 迥：远也。远不可即，唯余一望——故一韵多光、多顶。"""
    s, _ = title_block('廣韻卷三　迥者望也')
    # 地平线
    s += [L(96, 300, 384, 300, 1.6, INK)]
    # 最远一峰，先画，淡而低
    s += ['<path d="M206,300 L240,214 L274,300" fill="none" stroke="%s" stroke-width="0.7"/>' % FADE]
    # 近山两座，压在其基上
    s += ['<path d="M120,300 L160,262 L200,300" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M262,300 L292,270 L322,300" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [DOT(240, 210, 3.2)]
    s += [T(240, 192, '一 尖', 10, ZHE, 'middle')]
    s += [T(240, 330, '遠者不見其形，只見其光與其頂', 9, FADE, 'middle')]
    s += [T(410, 128, '迥：遠也　户頃切　一韻二十一戶', 11, INK)]
    s += [T(410, 156, '遠不是距離，是不可即', 9, ZHE)]
    s += [T(410, 184, '韻內多光：熲、炯、炅、煛', 9, FADE)]
    s += [T(410, 212, '遠者形不可辨，唯光可達', 9, FADE)]
    s += [T(410, 240, '又多頂：頂、鼎、挺、珽', 9, FADE)]
    s += [T(410, 266, '高者唯見其頂——鼎，禹鑄於荆山', 9, ZHE)]
    s += concl(344, '迥者，非遠之謂，乃望之謂也')
    s += seal()
    return s


def f105():
    """105 拯：救也、助也。无韵切——此韵无字可作切语下字，借「蒸」之音。"""
    s, _ = title_block('廣韻卷三　拯者無韻')
    # 上：蒸（平声大圆）；下：拯（上声小圆），一线下垂
    s += ['<circle cx="220" cy="132" r="26" fill="none" stroke="%s" stroke-width="1.4"/>' % FADE]
    s += [T(220, 138, '蒸', 16, FADE, 'middle')]
    s += [L(220, 158, 220, 236, 1.2, ZHE, '4,4')]
    s += ['<circle cx="220" cy="262" r="12" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += [T(220, 267, '拯', 11, ZHE, 'middle')]
    s += [T(248, 202, '借音', 9, ZHE, 'start')]
    s += [T(220, 310, '音蒸上聲——無字典可切', 9, FADE, 'middle')]
    s += [T(410, 128, '拯：救也、助也　無韻切，音蒸上聲', 11, INK)]
    s += [T(410, 156, '「無韻切」是韵书自认：此韵无下字', 9, ZHE)]
    s += [T(410, 184, '字少至四户八文，无一字可注他字', 9, FADE)]
    s += [T(410, 212, '故借平声「蒸」说自己是「蒸之上声」', 9, FADE)]
    s += [T(410, 240, '救人之字，自身无字可救', 9, ZHE)]
    s += [T(410, 266, '与殑㱡「欲死」同居一韵', 9, FADE)]
    s += concl(344, '拯者，非救之謂，乃無韻之謂也')
    s += seal()
    return s


def f106():
    """106 等：齐也、类也、比也、辈也。等者，横而齐之，非竖以待之。"""
    s, _ = title_block('廣韻卷三　等者齊也')
    # 天平：中柱、横杆、两端等重
    s += [L(240, 208, 240, 300, 1.6, INK)]
    s += [L(196, 300, 284, 300, 1.6, INK)]
    s += [L(160, 206, 320, 206, 1.8, INK)]
    s += [DOT(240, 206, 2.6)]
    s += [L(160, 206, 160, 244, 1.0, FADE)]
    s += [L(320, 206, 320, 244, 1.0, FADE)]
    s += ['<rect x="146" y="244" width="28" height="16" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += ['<rect x="306" y="244" width="28" height="16" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += [T(240, 330, '兩端齊，則謂之等', 9, FADE, 'middle')]
    s += [T(410, 128, '等：齊也、類也、比也、輩也　多肯切', 11, INK)]
    s += [T(410, 156, '四训皆横比，无一是竖着等待', 9, ZHE)]
    s += [T(410, 184, '齊之、類之、比之、輩之——摆平了看', 9, FADE)]
    s += [T(410, 212, '今言「等一下」，是从齐等转出的待', 9, FADE)]
    s += [T(410, 240, '肯：說文作肎，骨间肉肎肎著也', 9, FADE)]
    s += [T(410, 266, '四户六字，全书字数最少之韵', 9, ZHE)]
    s += concl(344, '等者，非待之謂，乃齊之謂也')
    s += seal()
    return s


def f107():
    """107 有：有、右、友皆从又，又即手。手持肉，斯谓之有。"""
    s, _ = title_block('廣韻卷三　有者手也')
    # 手：掌一方，四指一张，拇指外撇
    s += ['<rect x="188" y="248" width="48" height="36" rx="6" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    for x in [194, 205, 216, 227]:
        s += [L(x, 248, x, 236, 3.0, INK)]
    s += [L(188, 264, 174, 252, 3.0, INK)]
    # 肉：一块方肰，压在四指上
    s += ['<rect x="192" y="208" width="40" height="26" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [L(198, 220, 226, 220, 0.8, ZHE, '3,3')]
    s += [DOT(232, 208, 2.4)]
    s += [T(240, 330, '手持肉，斯謂之有', 9, FADE, 'middle')]
    s += [T(410, 128, '有：有無、又果也、取也、質也、又也　云久切', 11, INK)]
    s += [T(410, 156, '有、右、友同居一韻之首', 9, ZHE)]
    s += [T(410, 184, '三字皆从「又」，又即手', 9, FADE)]
    s += [T(410, 212, '有者手持月（肉）——祭则献之', 9, FADE)]
    s += [T(410, 240, '右以手助口，友以手握友', 9, FADE)]
    s += [T(410, 266, '故有之义从手上来，不从「無」', 9, ZHE)]
    s += concl(344, '有者，非無之謂，乃手之謂也')
    s += seal()
    return s


def f108():
    """108 厚：厚薄、重也、广也；说文曰山陵之厚。土一层一层，斯谓之厚。"""
    s, _ = title_block('廣韻卷三　厚者積也')
    # 三层土，层层收窄，成陵
    s += ['<path d="M104,296 Q240,286 376,296" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += ['<path d="M128,272 Q240,262 352,272" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += ['<path d="M158,250 Q240,240 322,250" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += ['<path d="M190,230 Q240,220 290,230" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    # 层间的短竖线
    for x in [170, 210, 240, 270, 310]:
        s += [L(x, 286, x, 296, 0.6, FADE, '2,3')]
    s += [DOT(240, 218, 2.8)]
    s += [T(240, 330, '土一層一層，斯謂之厚', 9, FADE, 'middle')]
    s += [T(410, 128, '厚：厚薄、重也、廣也　胡口切', 11, INK)]
    s += [T(410, 156, '說文曰「山陵之厚也」——厚从积来', 9, ZHE)]
    s += [T(410, 184, '不是凭空一块，是一层压一层', 9, FADE)]
    s += [T(410, 212, '故一韻多量器：斗十升、畝二百四十步', 9, FADE)]
    s += [T(410, 240, '又多身体：拇、口——皆一物之厚处', 9, FADE)]
    s += [T(410, 266, '母：蒼頡篇云「其中有兩點象人乳形」', 9, ZHE)]
    s += concl(344, '厚者，非薄之謂，乃積之謂也')
    s += seal()
    return s


def f116b():
    pass


def f130():
    """130 霁：雨止也。雨点只剩三两，最后一滴落地。"""
    s, _ = title_block('廣韻卷四　霽者雨止')
    s += ['<path d="M192,200 Q202,182 222,186 Q236,172 254,182 Q270,176 284,192" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(212, 206, 208, 216, 0.9, FADE), L(240, 208, 236, 218, 0.9, FADE)]
    s += [L(264, 206, 262, 214, 0.9, FADE)]
    s += [L(176, 272, 344, 272, 1.6, INK)]
    s += [DOT(262, 268, 3.2)]
    s += [T(258, 330, '雨止而地濕，天未必晴', 9, FADE, 'middle')]
    s += [T(410, 126, '霽：雨止也', 11, INK)]
    s += [T(410, 154, '濟：渡也、定也、止也', 9, FADE)]
    s += [T(410, 182, '擠：排盪；齊：火齊似雲母', 9, FADE)]
    s += [T(410, 210, '帝：諦也，王天下之號', 9, FADE)]
    s += [T(410, 238, '第：次第，本作弟，韋束之次弟', 9, FADE)]
    s += [T(410, 264, '麗：美也、著也；戾：乖也', 9, FADE)]
    s += concl(344, '霽者，非晴之謂，乃止之謂也')
    s += seal()
    return s



def f129():
    """129 暮：日晚也，冥也。日半入地，光尽而暗。"""
    s, _ = title_block('廣韻卷四　暮者日冥')
    s += [L(166, 292, 374, 292, 1.6, INK)]
    s += ['<path d="M240,292 A30,30 0 0 1 300,292" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [DOT(270, 278, 3.4)]
    s += [L(186, 250, 226, 250, 1.0, FADE), L(314, 250, 354, 250, 1.0, FADE)]
    s += [L(200, 268, 226, 268, 0.9, FADE), L(314, 268, 340, 268, 0.9, FADE)]
    s += [T(270, 330, '日半入地，光盡而冥', 9, FADE, 'middle')]
    s += [T(410, 126, '暮：日晚也，冥也', 11, INK)]
    s += [T(410, 154, '慕，思慕；墓，墳墓', 9, FADE)]
    s += [T(410, 182, '路十三：道路、露、潞州', 9, FADE)]
    s += [T(410, 210, '露者，陰之液也', 9, ZHE)]
    s += [T(410, 238, '顧，迴視也；雇，本音户', 9, FADE)]
    s += [T(410, 264, '誤十四：寤、悟、晤、迕', 9, FADE)]
    s += concl(344, '暮者，非晚之謂，乃冥之謂也')
    s += seal()
    return s



def f128():
    """128 遇：不期而会。两路各自来，无意之间交于一点。"""
    s, _ = title_block('廣韻卷四　遇者不期')
    s += ['<path d="M150,214 Q206,236 250,252" stroke="%s" stroke-width="0.9" stroke-dasharray="5 5" fill="none"/>' % FADE]
    s += ['<path d="M356,214 Q300,238 250,252" stroke="%s" stroke-width="0.9" stroke-dasharray="5 5" fill="none"/>' % FADE]
    s += [DOT(250, 252, 4.2)]
    s += [T(250, 214, '一', 9, FADE, 'middle'), T(250, 296, '交', 9, FADE, 'middle')]
    s += [T(250, 330, '兩路自來，交於一點', 9, FADE, 'middle')]
    s += [T(410, 126, '遇：不期而會', 11, INK)]
    s += [T(410, 154, '又姓，漢有遇冲為河内太守', 9, FADE)]
    s += [T(410, 182, '寓，寄也；住，止也', 9, FADE)]
    s += [T(410, 210, '霧：地氣發，天不應曰霧', 9, FADE)]
    s += [T(410, 238, '鑄：鎔鑄；註：註射', 9, FADE)]
    s += [T(410, 264, '付，與也；賦，斂也、量也', 9, FADE)]
    s += concl(344, '遇者，不期而會也——求則非遇')
    s += seal()
    return s



def f127():
    """127 御：理也、侍也、進也、使也；驭，使马也。近而使之。"""
    s, _ = title_block('廣韻卷四　御者近之')
    # 马口勒
    s += [L(196, 186, 218, 186, 1.6, INK), L(196, 194, 218, 194, 1.6, INK)]
    # 两缰
    s += ['<path d="M218,186 Q280,214 330,248" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M218,194 Q286,226 330,248" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    # 手握处
    s += [L(322, 258, 338, 258, 2.0, INK)]
    s += [DOT(330, 268, 3.4)]
    s += [T(258, 330, '缰在手，馬在口', 9, FADE, 'middle')]
    s += [T(410, 126, '御：理也，侍也，進也', 10, INK)]
    s += [T(410, 154, '又使也——馭，使馬也', 9, ZHE)]
    s += [T(410, 182, '近君曰侍，近馬曰馭', 9, FADE)]
    s += [T(410, 210, '據：依也、持也、引也', 9, FADE)]
    s += [T(410, 238, '豫：安也、備先也、逸也', 9, FADE)]
    s += [T(410, 264, '鑢，錯也；鐻，削木為鐘', 9, FADE)]
    s += concl(344, '御者，非使馬之謂，乃近而使之謂也')
    s += seal()
    return s



def f126():
    """126 未：辰名，又味也。五味具，则时未至而味已具。"""
    s, _ = title_block('廣韻卷四　未者味也')
    # 盂
    s += ['<path d="M200,252 Q210,300 255,300 Q300,300 310,252" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(196, 252, 314, 252, 1.5, INK)]
    # 五味五点：中一赭
    for i, x in enumerate((206, 228, 250, 272, 294)):
        if i == 2:
            s += [DOT(x, 222, 3.6)]
        else:
            s += ['<circle cx="%d" cy="222" r="2.4" fill="%s"/>' % (x, FADE)]
    s += ['<path d="M196,232 Q226,220 250,228 Q276,236 314,226" fill="none" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(255, 330, '五味在口，時猶未至', 9, FADE, 'middle')]
    s += [T(410, 126, '未：辰名，太歲在未曰協洽', 10, INK)]
    s += [T(410, 154, '味：酸、鹹、甘、苦、辛', 9, ZHE)]
    s += [T(410, 182, '周禮：酸飬骨、辛飬筋', 9, FADE)]
    s += [T(410, 210, '鹹飬脈、苦飬氣、甘飬肉', 9, FADE)]
    s += [T(410, 238, '滑飬竅——五味各有所養', 9, FADE)]
    s += [T(410, 264, '尉：从上案下，持火熨繒', 9, FADE)]
    s += concl(344, '未者，味也；時未至而味已具')
    s += seal()
    return s



def f125():
    """125 志：意慕也，在心为志；骨镞不翦羽谓之志。心向与矢向同字。"""
    s, _ = title_block('廣韻卷四　志者所之')
    # 弓
    s += ['<path d="M182,206 Q152,250 182,294" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(182, 206, 182, 294, 1.1, INK)]
    # 矢
    s += [L(178, 250, 302, 250, 1.5, INK)]
    s += [L(294, 244, 303, 250, 1.2, INK), L(294, 256, 303, 250, 1.2, INK)]
    # 所之之向：虚线至远，一点赭
    s += ['<path d="M310,250 L360,250" stroke="%s" stroke-width="0.9" stroke-dasharray="5 5" fill="none"/>' % FADE]
    s += [DOT(368, 250, 3.8)]
    s += [T(250, 330, '一志在弦，一志在心', 9, FADE, 'middle')]
    s += [T(410, 126, '志：意慕也，在心為志', 10, INK)]
    s += [T(410, 154, '爾雅：骨鏃不翦羽謂之志', 9, FADE)]
    s += [T(410, 182, '心所向，與矢所向，一字', 9, ZHE)]
    s += [T(410, 210, '寺：官之所止，有九寺', 9, FADE)]
    s += [T(410, 238, '字：説文乳也，又愛也', 9, FADE)]
    s += [T(410, 264, '餌：粉餅也；衈：割牲耳血', 9, FADE)]
    s += concl(344, '志者，心之所之，亦矢之所之')
    s += seal()
    return s



def f124():
    """124 至：到也，鸟飞从高下至地。落地而止。"""
    s, _ = title_block('廣韻卷四　至者鳥落')
    s += [L(150, 300, 380, 300, 1.5, INK)]
    # 高处一鸟：两点翼一脊
    s += ['<path d="M246,196 L266,206 L286,196" fill="none" stroke="%s" stroke-width="1.5"/>' % INK]
    s += [L(266, 206, 262, 214, 1.1, INK), L(266, 206, 270, 214, 1.1, INK)]
    # 落线：虚弧下至地
    s += ['<path d="M300,214 Q332,258 318,296" stroke="%s" stroke-width="0.9" stroke-dasharray="5 5" fill="none"/>' % FADE]
    s += [DOT(318, 294, 3.8)]
    s += [T(266, 330, '鳥自高下，落而後止', 9, FADE, 'middle')]
    s += [T(410, 126, '至：到也，鳥飛從高下至地', 10, INK)]
    s += [T(410, 154, '篆文象形——一只鸟落地', 9, ZHE)]
    s += [T(410, 182, '地：重濁為地，地者易也', 9, FADE)]
    s += [T(410, 210, '遂廿四：達也、進也、成也', 9, FADE)]
    s += [T(410, 238, '墜，落也；萃，聚也', 9, FADE)]
    s += [T(410, 264, '劓：割鼻，文帝除肉刑', 9, FADE)]
    s += concl(344, '至者，非到之謂，乃落而止之謂也')
    s += seal()
    return s



def f123():
    """123 寘：止也、置也、廢也。置则止，止则废。"""
    s, _ = title_block('廣韻卷四　寘者置之')
    # 台与物
    s += [L(178, 270, 342, 270, 1.6, INK)]
    s += [L(196, 270, 196, 292, 1.1, INK), L(324, 270, 324, 292, 1.1, INK)]
    s += ['<path d="M238,214 L282,214 L282,270 L238,270 Z" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [DOT(260, 242, 3.8)]
    # 置后一线出外，虚而成空
    s += ['<path d="M292,250 L344,250" stroke="%s" stroke-width="0.9" stroke-dasharray="4 4" fill="none"/>' % FADE]
    s += [L(344, 244, 344, 256, 1.0, FADE)]
    s += [T(260, 330, '一物置于台，置定而止', 9, FADE, 'middle')]
    s += [T(410, 126, '寘：止也，置也，廢也', 11, INK)]
    s += [T(410, 154, '置則止，止則廢——三訓一線', 9, ZHE)]
    s += [T(410, 182, '至・志同用，百八十字', 9, FADE)]
    s += [T(410, 210, '刺：針刺也，亦刺史', 9, FADE)]
    s += [T(410, 238, '義：宜也，裁制使合宜', 9, FADE)]
    s += [T(410, 264, '漬，浸也；胔，骨有肉', 9, FADE)]
    s += concl(344, '寘者，置之而止，止之而廢')
    s += seal()
    return s



def f122():
    """122 絳：赤色，又晋之旧都。赤之深者，聚而成都；降者下也。"""
    s, _ = title_block('廣韻卷四　絳者赤深')
    # 城墙带垛口
    s += [L(160, 300, 380, 300, 1.6, INK)]
    s += [L(196, 258, 344, 258, 1.5, INK)]
    for x in (196, 226, 256, 314, 344):
        s += [L(x, 258, x, 272, 1.2, INK)]
    s += [L(196, 258, 196, 300, 1.3, INK)]
    s += [L(344, 258, 344, 300, 1.3, INK)]
    # 门与城内一色赭
    s += [L(262, 300, 262, 282, 1.2, INK), L(286, 300, 286, 282, 1.2, INK), L(262, 282, 286, 282, 1.2, INK)]
    s += [DOT(274, 291, 3.4)]
    # 降：一线下垂
    s += [L(384, 262, 384, 292, 1.0, FADE), L(378, 286, 384, 294, 0.9, FADE), L(390, 286, 384, 294, 0.9, FADE)]
    s += [T(272, 330, '一城之色，赤之深者', 9, FADE, 'middle')]
    s += [T(410, 126, '絳：赤色，又晉之舊都', 10, INK)]
    s += [T(410, 154, '晉穆侯遷都於絳', 9, FADE)]
    s += [T(410, 182, '孝侯改為翼，獻公復為絳邑', 9, FADE)]
    s += [T(410, 210, '秦為河東郡，周置絳州', 9, ZHE)]
    s += [T(410, 238, '降：下也、歸也、落也', 9, FADE)]
    s += [T(410, 264, '巷，街巷；閧，鬬也', 9, FADE)]
    s += concl(344, '絳者，色之深者也；深則聚，聚則成都')
    s += seal()
    return s



def f121():
    """121 用：使也、貨也、通也、以也、庸也。有器而未用，则不成用。"""
    s, _ = title_block('廣韻卷四　用者行之也')
    s += [L(150, 196, 366, 196, 1.6, INK)]
    s += [L(256, 196, 256, 214, 1.0, FADE)]
    s += ['<path d="M226,214 L288,214 L300,286 L256,298 L212,286 Z" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [DOT(256, 258, 4.0)]
    s += [T(238, 330, '器懸而不用，則器中空', 9, FADE, 'middle')]
    s += [T(410, 126, '用：使也，貨也，通也', 11, INK)]
    s += [T(410, 154, '又以也、庸也——五訓一義', 9, FADE)]
    s += [T(410, 182, '用之，即可施行', 9, ZHE)]
    s += [T(410, 210, '頌誦訟吅：争財曰訟', 9, FADE)]
    s += [T(410, 238, '湩，乳汁；縱，緩也', 9, FADE)]
    s += [T(410, 264, '恐，疑也', 9, FADE)]
    s += concl(344, '用者，非有之謂，乃行之謂也')
    s += seal()
    return s



def f120():
    """120 宋：州也，微子之封。一封而起姓。"""
    s, _ = title_block('廣韻卷四　宋者封也')
    # 封土：梯形一丘，丘上一树
    s += ['<path d="M170,300 L196,238 L268,238 L294,300" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [L(232, 238, 232, 214, 1.3, INK)]
    s += [L(222, 214, 242, 214, 1.3, INK)]
    s += [L(140, 300, 322, 300, 1.4, FADE)]
    # 姓出封外：一点赭，虚线相连
    s += ['<path d="M300,288 L344,278" stroke="%s" stroke-width="0.8" stroke-dasharray="4 4" fill="none"/>' % FADE]
    s += [DOT(350, 276, 4.0)]
    s += [T(210, 330, '一封之土，丘在其上，姓出其外', 9, FADE, 'middle')]
    s += [T(410, 126, '宋：州也，即閼伯之商丘', 11, INK)]
    s += [T(410, 154, '微子封宋，二十餘世而滅', 9, FADE)]
    s += [T(410, 182, '姓，取微子所封為氏', 9, ZHE)]
    s += [T(410, 210, '統，總也紀也；綜，織縷', 9, FADE)]
    s += [T(410, 238, '雺，天氣下地不應', 9, FADE)]
    s += [T(410, 264, '䃔，石聲；㗢，大聲', 9, FADE)]
    s += concl(344, '宋者，非姓之謂，乃封之謂也')
    s += seal()
    return s



def f119():
    """119 送：遣也。遣是打发走；送者止于界，行者入于远。"""
    s, _ = title_block('廣韻卷四　送者遣也')
    # 一条远路：两缘渐收
    s += ['<path d="M100,300 L296,182" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += ['<path d="M168,300 L314,192" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += [L(96, 300, 172, 300, 1.8, INK)]
    # 行者一点赭
    s += [DOT(322, 198, 4.0)]
    s += [T(206, 330, '送者止於此，行者入於遠', 9, FADE, 'middle')]
    s += [T(410, 126, '送：遣也　蘇㺯切　三', 11, INK)]
    s += [T(410, 154, '遣是打發走，不是贈與', 9, ZHE)]
    s += [T(410, 182, '貢，獻也；贛，賜也——上下相對', 9, FADE)]
    s += [T(410, 210, '洞，空也；慟，哀過也', 9, FADE)]
    s += [T(410, 238, '㝱，寐中神遊；周禮六夢', 9, FADE)]
    s += [T(410, 264, '糉，蘆葉裹米', 9, FADE)]
    s += concl(344, '送者，非贈之謂，乃遣之謂也')
    s += seal()
    return s



def f118():
    """118 范：姓也；而同韵範、笵皆训法。一韵三法，法与犯并置。"""
    s, _ = title_block('廣韻卷三　范者範也')
    # 一範：方模，中有凹腔
    s += [R(150, 156, 120, 120, 1.8, INK)]
    s += ['<circle cx="210" cy="216" r="32" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += [L(178, 216, 242, 216, 0.8, FADE), L(210, 184, 210, 248, 0.8, FADE)]
    # 出範者：一点赭在外
    s += ['<path d="M272,214 Q292,206 306,196" fill="none" stroke="%s" stroke-width="1.0" stroke-dasharray="4,4"/>' % ZHE]
    s += [DOT(310, 192, 3.6)]
    s += [T(212, 330, '出範者，謂之犯', 9, FADE, 'middle')]
    s += [T(410, 126, '范：姓也　防鋄切　六', 11, INK)]
    s += [T(410, 154, '一韻三法：範、笵、范同音', 9, ZHE)]
    s += [T(410, 182, '範：法也、常也、式也、前也', 9, FADE)]
    s += [T(410, 210, '笵：說文法也，从竹，竹簡書也', 9, FADE)]
    s += [T(410, 238, '犯：干也、侵也、僭也、勝也', 9, FADE)]
    s += [T(410, 264, '蜂也：案禮云范則冠而蟬有緌', 9, FADE)]
    s += concl(344, '范者，非姓之謂，乃範之謂也')
    s += seal()
    return s



def f117():
    """117 檻：闌也，一曰圈。阑是隔，圈是关；一韵皆关住后的声音。"""
    s, _ = title_block('廣韻卷三　檻者圈也')
    # 一槛：两横五竖
    s += [L(140, 196, 288, 196, 1.6, INK), L(140, 286, 288, 286, 1.6, INK)]
    for x in (148, 180, 212, 244, 276):
        s += [L(x, 188, x, 294, 1.2, INK)]
    # 槛中一点赭
    s += [DOT(212, 238, 4.4)]
    # 声撞栏：栏外两道短弧
    s += ['<path d="M300,226 q14,-2 18,8" fill="none" stroke="%s" stroke-width="0.9"/>' % FADE]
    s += ['<path d="M302,250 q16,-2 20,10" fill="none" stroke="%s" stroke-width="0.9"/>' % FADE]
    s += [T(214, 330, '闌是隔，圈是關', 9, FADE, 'middle')]
    s += [T(410, 126, '檻：闌也，一曰圈　胡黤切　十', 10, INK)]
    s += [T(410, 154, '阑只隔開，圈才關住', 9, ZHE)]
    s += [T(410, 182, '艦：四方施板以禦矢，如牢', 9, FADE)]
    s += [T(410, 210, '轞，車聲；㺝㺖㺑，三犬吠', 9, FADE)]
    s += [T(410, 238, '濫，泉正出也（非泛濫）', 9, FADE)]
    s += [T(410, 264, '醶，酢漿（116作醋味）', 9, FADE)]
    s += concl(344, '檻者，非闌之謂，乃圈之謂也')
    s += seal()
    return s



def f116():
    """116 豏：豆半生也。半熟之豆，即「未到位」；一韵皆未熟未足之事。"""
    s, _ = title_block('廣韻卷三　豏者半也')
    # 一器：半熟之豆
    s += ['<path d="M150,236 Q152,286 200,292 Q248,286 250,236" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [L(146, 236, 254, 236, 1.2, INK)]
    # 四豆：二熟二生
    s += [DOT(172, 226, 7)]
    s += [DOT(228, 226, 7)]
    for x in (200, 200):
        pass
    s += ['<circle cx="200" cy="238" r="7" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<circle cx="214" cy="212" r="7" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<circle cx="186" cy="212" r="7" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += [T(200, 330, '豆煮到半生，是這一韻的起點', 9, FADE, 'middle')]
    s += [T(410, 126, '豏：豆半生也　下斬切　八', 11, INK)]
    s += [T(410, 154, '半熟者未到位：一韻皆未足之事', 9, ZHE)]
    s += [T(410, 182, '減耗、歉「食不飽」、意不安、撖危', 9, FADE)]
    s += [T(410, 210, '醶、䤘、醦——三字皆醋味', 9, FADE)]
    s += [T(410, 238, '黯：深黑，又「傷別」', 9, FADE)]
    s += [T(410, 264, '臉：臉䑎，羮屬也（非面）', 9, FADE)]
    s += concl(344, '豏者，非豆之謂，乃半之謂也')
    s += seal()
    return s



def f115():
    """115 儼：敬也，說文昂頭也。敬不在屈，在正首；一韵皆岩下仰首之事。"""
    s, _ = title_block('廣韻卷三　儼者昂頭')
    # 一崖：起伏折线
    rock = [(86, 298), (94, 234), (110, 198), (104, 168), (126, 142), (142, 152), (152, 198), (164, 232), (158, 298)]
    s += ['<path d="M%s" fill="none" stroke="%s" stroke-width="1.8"/>' % (' '.join('%d,%d' % p for p in rock), INK)]
    s += [L(90, 262, 126, 256, 0.8, FADE), L(96, 216, 130, 210, 0.8, FADE)]
    s += [L(78, 298, 292, 298, 1.2, FADE)]
    # 因岩为屋
    s += ['<path d="M240,178 L196,222 M240,178 L284,222" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [L(196, 222, 284, 222, 1.2, INK)]
    s += [R(204, 222, 72, 74, 1.3, INK)]
    s += [L(240, 244, 240, 296, 1.0, FADE)]
    # 一日，与日行
    s += [DOT(312, 152, 4.0)]
    s += ['<path d="M288,168 Q312,132 340,146" fill="none" stroke="%s" stroke-width="1.0" stroke-dasharray="4,4"/>' % FADE]
    s += [T(212, 330, '昂頭則見日行', 9, FADE, 'middle')]
    s += [T(410, 126, '儼：敬也　說文曰昂頭也　魚掩切', 10, INK)]
    s += [T(410, 154, '敬不在屈，在正首：低頭是畏，仰頭是敬', 9, ZHE)]
    s += [T(410, 182, '广，因巖為屋（琰韻作因巖為室）', 9, FADE)]
    s += [T(410, 210, '礹、㢂、欦（欠崖）——一韻皆巖下', 9, FADE)]
    s += [T(410, 238, '曮，日行；昂頭則見', 9, FADE)]
    s += [T(410, 264, '埯：敢韻為坑，此為土覆', 9, FADE)]
    s += concl(344, '儼者，非敬之謂，乃昂頭之謂也')
    s += seal()
    return s



def f114():
    """114 忝：辱也。辱之至小者，一点而已；一点落玉上，玉不复为完玉。"""
    s, _ = title_block('廣韻卷三　忝者一點')
    # 一璧：外缘留一小缺
    s += ['<circle cx="205" cy="212" r="62" fill="none" stroke="%s" stroke-width="1.8" stroke-dasharray="379 11"/>' % INK]
    s += ['<circle cx="205" cy="212" r="20" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    # 缘上一点赭：玉瑕
    s += [DOT(253, 170, 3.4)]
    s += [L(240, 178, 250, 172, 0.8, ZHE)]
    s += [T(205, 320, '完璧上一點，玉不復為完玉', 9, FADE, 'middle')]
    s += [T(410, 126, '忝：辱也　他玷切　五', 11, INK)]
    s += [T(410, 154, '辱之至小者，一點而已', 9, ZHE)]
    s += [T(410, 182, '點，點畫；玷，玉瑕', 9, FADE)]
    s += [T(410, 210, '老人面黒子、䍄缺也、㓠斫', 9, FADE)]
    s += [T(410, 238, '嗛，猿藏食處；歉，食不飽', 9, FADE)]
    s += [T(410, 264, '淰、姌、憯皆跨韻互見', 9, FADE)]
    s += concl(344, '忝者，非慚之謂，乃一點之謂也')
    s += seal()
    return s



def f113():
    """113 琰：玉名。玉之光在含；一韵奄掩揜弇罨晻渰，皆覆而敛之。"""
    s, _ = title_block('廣韻卷三　琰者斂光')
    # 一枚圭：直身，素纹
    s += [R(196, 172, 28, 120, 1.6, INK)]
    s += [L(200, 206, 220, 206, 0.8, FADE), L(200, 240, 220, 240, 0.8, FADE)]
    # 一盖覆其上
    s += [R(160, 148, 100, 58, 1.8, INK)]
    s += [L(152, 206, 268, 206, 1.2, INK)]
    s += [L(184, 292, 240, 292, 1.2, FADE)]
    # 盖下一线赭光
    for x in range(176, 244, 12):
        s += [L(x, 212, x + 7, 212, 1.2, ZHE)]
    s += [T(210, 330, '光在內而不外燿', 9, FADE, 'middle')]
    s += [T(410, 126, '琰：玉名　周禮曰琰圭九寸　以冉切', 10, INK)]
    s += [T(410, 154, '玉不燿於外，其光在含', 9, ZHE)]
    s += [T(410, 182, '奄：忽也止也藏也取也，覆也', 9, FADE)]
    s += [T(410, 210, '掩、揜、弇、罨——皆覆也', 9, FADE)]
    s += [T(410, 238, '晻、渰、嵫山日没處——光藏', 9, FADE)]
    s += [T(410, 264, '漸：事之端，先覩之始', 9, FADE)]
    s += concl(344, '琰者，非玉之謂，乃斂光之謂也')
    s += seal()
    return s



def f112():
    """112 敢：勇也犯也，說文作進取也。勇是气，進取是行。"""
    s, _ = title_block('廣韻卷三　敢者進也')
    # 一界：上下一段，中开一口
    s += [L(252, 148, 252, 208, 1.8, INK), L(252, 250, 252, 302, 1.8, INK)]
    s += [L(244, 206, 260, 214, 1.0, FADE), L(244, 252, 260, 244, 1.0, FADE)]
    # 一条路穿过断处
    s += ['<path d="M150,282 Q196,262 232,240 Q272,218 332,208" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="5,4"/>' % ZHE]
    s += [DOT(340, 206, 3.2)]
    s += [T(246, 330, '界已破，人已過，是謂進取', 9, FADE, 'middle')]
    s += [T(410, 126, '敢：勇也，犯也　古覽切　七', 11, INK)]
    s += [T(410, 154, '說文作「進取也」：勇是气，進取是行', 9, ZHE)]
    s += [T(410, 182, '膽、㶒（果决勇也）——勇之所自', 9, FADE)]
    s += [T(410, 210, '覽、擥、攬——視而後取', 9, FADE)]
    s += [T(410, 238, '淡、澹、憺——敢之反，安緩', 9, FADE)]
    s += [T(410, 264, '埯，今之窊埯；黲，日暗色', 9, FADE)]
    s += concl(344, '敢者，非勇之謂，乃進取之謂也')
    s += seal()
    return s



def f111():
    """111 感：動也。情由動生；一韵又有含而未发之形。"""
    s, _ = title_block('廣韻卷三　感者動也')
    # 一枚未开之苞：两外瓣相合
    s += ['<path d="M176,292 Q170,214 208,182 Q212,178 214,182 Q248,216 242,292" fill="none" stroke="%s" stroke-width="1.8"/>' % INK]
    s += ['<path d="M176,292 Q196,286 210,286 Q224,286 242,292" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    # 内一弧：欲出未出
    s += ['<path d="M192,274 Q210,238 228,274" fill="none" stroke="%s" stroke-width="1.0" stroke-dasharray="3,3"/>' % FADE]
    # 頂一点赭：动之始
    s += [DOT(210, 176, 3.0)]
    s += [L(176, 292, 242, 292, 1.6, INK)]
    s += [T(209, 316, '此苞未開，而中有欲出', 9, FADE, 'middle')]
    s += [T(410, 126, '感：動也　古禫切　十一', 11, INK)]
    s += [T(410, 154, '先有動，後有情：情由動生', 9, ZHE)]
    s += [T(410, 182, '撼、㧲、撍——身與手之動', 9, FADE)]
    s += [T(410, 210, '坎、窞、埳、臽——動而致陷', 9, FADE)]
    s += [T(410, 238, '萏、函、嘾——含而未發', 9, FADE)]
    s += [T(410, 264, '黮、黭、黤、黲、黕——一韻五黑', 9, FADE)]
    s += concl(344, '感者，非情之謂，乃動之謂也')
    s += seal()
    return s



def f110():
    """110 寑：室也，臥也。室是体，卧是用；一韵所收皆室中之物。"""
    s, _ = title_block('廣韻卷三　寑者室也')
    # 室：三壁，上不闭
    s += [L(96, 132, 96, 306, 1.6, INK), L(350, 132, 350, 306, 1.6, INK), L(96, 306, 350, 306, 1.6, INK)]
    s += [L(96, 132, 106, 122, 1.2, FADE), L(350, 132, 340, 122, 1.2, FADE)]
    # 一室之食：碗与汽
    s += ['<path d="M112,188 Q144,214 176,188" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [L(112, 188, 176, 188, 1.2, INK)]
    for x in (128, 144, 160):
        s += ['<path d="M%d,176 q-4,-9 0,-18" fill="none" stroke="%s" stroke-width="0.7"/>' % (x, FADE)]
    # 錦：方织与金点
    s += [R(236, 148, 46, 46, 1.3, INK)]
    for gx in (252, 266):
        for gy in (164, 178):
            s += [DOT(gx, gy, 2.0)]
    # 席与枕
    for yy in (258, 266, 274):
        s += [L(116, yy, 206, yy, 1.0, FADE)]
    s += ['<rect x="118" y="222" width="74" height="18" rx="8" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    # 廩：仓之有屋者
    s += ['<path d="M224,232 L268,212 L312,232" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += [L(224, 232, 312, 232, 1.2, INK)]
    s += [R(230, 232, 76, 62, 1.3, INK)]
    s += [L(252, 246, 252, 290, 0.9, FADE), L(284, 246, 284, 290, 0.9, FADE)]
    s += [T(410, 126, '寑：室也，臥也　七稔切　九', 11, INK)]
    s += [T(410, 154, '室是体，卧是用：先有室，后有卧', 9, ZHE)]
    s += [T(410, 182, '枕、袵、䇮——一室之席', 9, FADE)]
    s += [T(410, 210, '飪、餁、䭃——一室之熟食', 9, FADE)]
    s += [T(410, 238, '廩，倉有屋曰廩；稟，供穀也', 9, FADE)]
    s += [T(410, 266, '稔，年也，歲熟也', 9, FADE)]
    s += concl(344, '寑者，非臥之謂，乃室之謂也')
    s += seal()
    return s



def f109():
    """109 黝：黑也。黑是色，幽是有物而不可见。"""
    s, _ = title_block('廣韻卷三　黝者幽也')
    # 暗中之物：一条极淡的蜿蜒龙身
    s += ['<path d="M118,272 Q150,238 186,268 Q222,298 258,262 Q292,232 326,258" fill="none" stroke="%s" stroke-width="1.6"/>' % FADE]
    # 头与一目
    s += ['<path d="M326,258 Q344,246 356,258" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [DOT(348, 252, 2.6)]
    # 三两点鳞
    for x, y in [(176, 268), (216, 288), (256, 266), (292, 242)]:
        s += [L(x, y - 5, x + 4, y + 3, 0.8, FADE)]
    s += [T(240, 330, '有物而不可見，是謂幽', 9, FADE, 'middle')]
    s += [T(410, 128, '黝：黑也　於糾切　又於夷切', 11, INK)]
    s += [T(410, 156, '黑是颜色，幽是有而不可见', 9, ZHE)]
    s += [T(410, 184, '蚴蟉，龙貌——龙在暗处', 9, FADE)]
    s += [T(410, 212, '泑，昆仑山下泽——泽在山影里', 9, FADE)]
    s += [T(410, 240, '眑，幽静之貌；怮，忧貌', 9, FADE)]
    s += [T(410, 266, '三户十二字，尽是暗处之物', 9, ZHE)]
    s += concl(344, '黝者，非黑之謂，乃幽之謂也')
    s += seal()
    return s


def f131():
    """131 祭：一界之際，薦上而察下。"""
    s, _ = title_block('廣韻卷四　一界之會')
    s += [T(240, 120, '煙上', 10, FADE, 'middle')]
    s += [L(200, 206, 200, 172, 0.9, FADE), L(240, 206, 240, 160, 0.9, FADE), L(282, 206, 282, 148, 0.9, FADE)]
    s += [L(96, 210, 384, 210, 1.8, ZHE, '6 5')]
    s += [T(74, 198, '際', 11, ZHE, 'middle')]
    s += [L(96, 200, 96, 210, 0.8, FADE), L(384, 200, 384, 210, 0.8, FADE)]
    s += [DOT(240, 254, 5), T(240, 274, '薦之物', 9, FADE, 'middle')]
    s += [T(120, 300, '界上者不可至，界下者唯其薦', 9, FADE)]
    s += [T(410, 128, '祭：享也　祀也　薦也　至也　察也', 11, INK)]
    s += [T(410, 156, '際：邊也、畔也、會也——界亦一會', 9, ZHE)]
    s += [T(410, 184, '薦是遞上去，至是走到，察是看清', 9, FADE)]
    s += [T(410, 212, '制：説文作裁，从刀从未', 9, FADE)]
    s += [T(410, 240, '歲：越也，越故限也', 9, FADE)]
    s += [T(410, 266, '曳：牽也、引也；裔，衣裾也', 9, FADE)]
    s += concl(344, '祭者，非薦之謂，乃際之謂也')
    s += seal()
    return s


def f132():
    """132 泰：两墙一缝，一道之通。"""
    s, _ = title_block('廣韻卷四　一縫之通')
    s += [L(150, 160, 150, 250, 2.0, INK), L(330, 160, 330, 250, 2.0, INK)]
    s += [L(150, 160, 200, 160, 2.0, INK), L(280, 160, 330, 160, 2.0, INK)]
    s += [L(60, 205, 420, 205, 1.2, ZHE, '7 5')]
    s += [DOT(240, 205, 3.2), T(240, 182, '縫', 9, ZHE, 'middle')]
    s += [T(150, 272, '墻', 10, FADE, 'middle'), T(330, 272, '墻', 10, FADE, 'middle')]
    s += [T(240, 296, '不由門而入，由縫而過', 9, FADE, 'middle')]
    s += [T(410, 128, '泰：大也　通也　古作太', 11, INK)]
    s += [T(410, 156, '天地交而萬物通，是謂泰', 9, ZHE)]
    s += [T(410, 184, '蓋：覆也、掩也；又發語端', 9, FADE)]
    s += [T(410, 212, '貝：居陸名贆，在水名蜬', 9, FADE)]
    s += [T(410, 240, '儈：合市也，著巾白帖頟', 9, FADE)]
    s += [T(410, 266, '酹：以酒沃地　軷：祭道神', 9, FADE)]
    s += concl(344, '泰者，非大之謂，乃通之謂也')
    s += seal()
    return s


def f133():
    """133 卦：一梁三悬，万象挂其上。"""
    s, _ = title_block('廣韻卷四　一梁之懸')
    s += [L(120, 128, 372, 128, 2.2, INK)]
    hooks = [(176, 182, 10), (240, 214, 14), (304, 158, 7)]
    for (x, y, w) in hooks:
        s += [L(x, 128, x, y, 0.9, FADE)]
        s += [R(x - w, y, w * 2, w * 2, 0.8, FADE)]
    s += [DOT(120, 128, 2.6)]
    s += [T(246, 300, '象挂于上，爻在其下', 9, FADE, 'middle')]
    s += [T(410, 128, '卦：説文曰筮也', 11, INK)]
    s += [T(410, 154, '易疏云：挂也，懸挂萬象於其上', 9, ZHE)]
    s += [T(410, 182, '畫：釋名曰畫，挂也', 9, ZHE)]
    s += [T(410, 208, '以五色挂物象也', 9, FADE)]
    s += [T(410, 236, '派：分流也；水之衺流别也', 9, FADE)]
    s += [T(410, 262, '粺精米、稗稗草，一田两米', 9, FADE)]
    s += concl(344, '卦者，非筮之謂，乃挂之謂也')
    s += seal()
    return s


def f134():
    """134 怪：一条界，界外之物即怪。"""
    s, _ = title_block('廣韻卷四　界外之物')
    s += [L(240, 96, 240, 282, 1.8, ZHE)]
    s += [DOT(196, 140, 2.6, FADE), DOT(196, 190, 2.6, FADE), DOT(196, 240, 2.6, FADE)]
    s += [DOT(300, 196, 4.6)]
    s += [L(246, 196, 292, 196, 0.7, FADE, '4 4')]
    s += [T(196, 130, '界内', 9, FADE, 'middle')]
    s += [T(306, 182, '界外', 9, ZHE, 'middle')]
    s += [T(240, 306, '界内者常，界外者怪', 9, FADE, 'middle')]
    s += [T(410, 128, '怪：怪異也　古壊切', 11, INK)]
    s += [T(410, 156, '界：境也、垂也　介：甲也、閲也', 9, ZHE)]
    s += [T(410, 184, '戒：慎也、備也、防患曰戒', 9, FADE)]
    s += [T(410, 212, '拜：大祝辯九拜，一稽首至九肅拜', 9, FADE)]
    s += [T(410, 240, '壞：自破也；與毁（他破）別', 9, FADE)]
    s += [T(410, 266, '祭：周邑名，周公第五子祭伯之後', 9, FADE)]
    s += concl(344, '怪者，非妖之謂，乃界之謂也')
    s += seal()
    return s


def f135():
    """135 夬：自破与破他，一韵两户。"""
    s, _ = title_block('廣韻卷四　自破與破他')
    s += [T(140, 132, '自破', 10, FADE, 'middle')]
    s += [L(112, 150, 168, 150, 1.4, INK), L(112, 150, 112, 206, 1.4, INK), L(112, 206, 168, 206, 1.4, INK)]
    s += [L(168, 150, 168, 180, 1.4, INK)]
    s += [DOT(140, 178, 3.2)]
    s += [DOT(176, 190, 1.6, FADE), DOT(182, 201, 1.4, FADE)]
    s += [T(300, 132, '破他', 10, FADE, 'middle')]
    s += [R(272, 150, 56, 56, 1.4, INK)]
    s += [arrow(372, 178, 334, 178, ZHE, 1.4), DOT(300, 178, 3.2)]
    s += [T(232, 276, '一破自内，一破自外　一韵两户，同一字', 9, FADE, 'middle')]
    s += [T(410, 128, '夬：决也　亦卦名　古賣切', 11, INK)]
    s += [T(410, 156, '五陽决一陰，水自開為决', 9, ZHE)]
    s += [T(410, 184, '敗（薄邁切四）：自破曰敗', 9, FADE)]
    s += [T(410, 212, '敗（補邁切一）：破他曰敗', 9, FADE)]
    s += [T(410, 240, '快：稱心也、喜也、可也', 9, FADE)]
    s += [T(410, 266, '蠆：毒蟲　喝：嘶聲　寨：羊栖宿處', 9, FADE)]
    s += concl(344, '夬者，非斷之謂，乃決之謂也')
    s += seal()
    return s


def f136():
    """136 隊：坠者落，列者止。"""
    s, _ = title_block('廣韻卷四　一墜之列')
    s += [DOT(240, 112, 3.6)]
    s += [L(240, 120, 240, 202, 0.8, FADE, '5 5')]
    s += [L(206, 150, 206, 208, 0.7, FADE, '4 6'), L(274, 150, 274, 196, 0.7, FADE, '4 6')]
    s += [L(96, 214, 384, 214, 1.8, INK)]
    s += [DOT(206, 224, 2.4, FADE), DOT(240, 228, 2.4, FADE), DOT(274, 224, 2.4, FADE)]
    s += [T(76, 112, '上', 9, FADE, 'middle')]
    s += [T(240, 256, '坠者落，落者止，止者成列', 9, FADE, 'middle')]
    s += [T(410, 128, '隊：羣隊也　徒對切十二', 11, INK)]
    s += [T(410, 156, '䃍：礧䃍，物墜也——队本作坠', 9, ZHE)]
    s += [T(410, 184, '佩：大帶佩也，佩必有巾', 9, FADE)]
    s += [T(410, 212, '妹与昧同户：姐妹与暗昧', 9, FADE)]
    s += [T(410, 240, '誨、悔、晦同户：教、改、暗', 9, FADE)]
    s += [T(410, 266, '背：脊背（補妹切）／弃背（蒲昧切）', 9, FADE)]
    s += concl(344, '隊者，非列之謂，乃墜之謂也')
    s += seal()
    return s


def f137():
    """137 代：一往一还，更之谓代。"""
    s, _ = title_block('廣韻卷四　一往一還')
    s += [R(126, 158, 46, 46, 1.4, INK), R(252, 158, 46, 46, 1.4, INK)]
    s += [arrow(182, 170, 244, 170, ZHE, 1.5)]
    s += [arrow(244, 192, 182, 192, FADE, 1.2)]
    s += [T(149, 148, '此', 10, FADE, 'middle'), T(275, 148, '彼', 10, FADE, 'middle')]
    s += [T(210, 246, '此往彼来，一次一换', 9, FADE, 'middle')]
    s += [T(410, 128, '代：更代、年代　徒耐切十三', 11, INK)]
    s += [T(410, 154, '趙襄子以銅斗擊殺代王，取其地', 9, ZHE)]
    s += [T(410, 182, '賽：報也——報神曰賽', 9, FADE)]
    s += [T(410, 210, '貸：借也、施也　賚：與也、賜也', 9, FADE)]
    s += [T(410, 238, '載（作代切）：年也、乘也、始也', 9, FADE)]
    s += [T(410, 264, '載（昨代切）：運也　一形两读', 9, FADE)]
    s += concl(344, '代者，非世之謂，乃更之謂也')
    s += seal()
    return s


def f138():
    """138 廢：一石遏水，水止不行。"""
    s, _ = title_block('廣韻卷四　一石之遏')
    for y in (172, 194, 216):
        s += [L(104, y, 232, y, 0.8, FADE, '6 4')]
    s += [R(234, 166, 46, 56, 1.4, INK)]
    s += [T(257, 240, '石', 11, FADE, 'middle')]
    s += [T(257, 262, '遏', 10, ZHE, 'middle')]
    s += [T(300, 210, '止', 9, FADE, 'middle')]
    s += [T(410, 128, '廢：止也、大也　方胏切九', 11, INK)]
    s += [T(410, 156, '癈：固病　橃：木似柚', 9, FADE)]
    s += [T(410, 184, '祓：福也，除惡祭也', 9, ZHE)]
    s += [T(410, 212, '砩：以石遏水曰砩', 9, ZHE)]
    s += [T(410, 240, '刈：刈穫　乂：才也', 9, FADE)]
    s += [T(410, 266, '廢户兼「止」与「大」，一韵之骨', 9, FADE)]
    s += concl(344, '廢者，非棄之謂，乃止之謂也')
    s += seal()
    return s


def f139():
    """139 震：一动而三环，动者非雷。"""
    s, _ = title_block('廣韻卷四　一動之環')
    s += ['<circle cx="230" cy="196" r="20" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<circle cx="230" cy="196" r="44" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="5 5"/>' % INK]
    s += ['<circle cx="230" cy="196" r="68" fill="none" stroke="%s" stroke-width="0.8" stroke-dasharray="3 7"/>' % FADE]
    s += [DOT(230, 196, 3.2)]
    s += [T(230, 118, '雷', 10, FADE, 'middle'), T(230, 284, '動', 10, ZHE, 'middle')]
    s += [T(410, 128, '震：雷震也，又動也、懼也、起也、威也', 11, INK)]
    s += [T(410, 158, '振：奮也——雷之動，與人之奮同字', 9, ZHE)]
    s += [T(410, 186, '遴户廿八最宽：吝、磷、粦「鬼火」', 9, FADE)]
    s += [T(410, 214, '鎮：周禮四鎮，會稽·沂山·醫無閶·霍山', 9, FADE)]
    s += [T(410, 242, '饉：無榖曰飢，無菜曰饉', 9, FADE)]
    s += [T(410, 268, '印：漢官儀黄金橐駝鈕、龜鈕、紫綬', 9, FADE)]
    s += concl(344, '震者，非雷之謂，乃動之謂也')
    s += seal()
    return s


def f140():
    """140 稕：一束禾、一朵华，束而后成。"""
    s, _ = title_block('廣韻卷四　一束之華')
    for k in range(5):
        s += [L(206 + k * 7, 152, 194 + k * 8, 268, 1.0, FADE)]
    s += ['<rect x="190" y="212" width="46" height="7" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [T(212, 290, '束', 10, ZHE, 'middle')]
    for ang in (0, 72, 144, 216, 288):
        import math as _m
        s += ['<circle cx="%.1f" cy="%.1f" r="7" fill="none" stroke="%s" stroke-width="0.8"/>' % (
            328 + 13 * _m.cos(_m.radians(ang)), 186 + 13 * _m.sin(_m.radians(ang)), INK)]
    s += [DOT(328, 186, 2.4), T(328, 218, '華', 10, INK, 'middle')]
    s += [T(410, 118, '稕：束稗也——束之而后成把', 11, INK)]
    s += [T(410, 148, '諄：告之丁寧——束人也以言', 9, FADE)]
    s += [T(410, 176, '訰訰：亂也——同户束与乱并置', 9, ZHE)]
    s += [T(410, 204, '舜：説文作䑞，艸也，蔓地連華', 9, ZHE)]
    s += [T(410, 232, '蕣：木槿——詩所謂顔如舜華', 9, FADE)]
    s += [T(410, 260, '閏：五嵗再閏，黄帝起消息正閏餘', 9, FADE)]
    s += [T(410, 286, '殉：以人送死——束之極', 9, FADE)]
    s += concl(344, '稕者，非束之謂，乃束而成文之謂也')
    s += seal()
    return s


def f141():
    """141 問：器破而未離，問而後有聞。"""
    s, _ = title_block('廣韻卷四　破而未離')
    s += ['<rect x="182" y="128" width="86" height="122" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    pts = [(230, 128), (222, 158), (240, 180), (226, 206), (236, 226)]
    s += ['<polyline points="%s" fill="none" stroke="%s" stroke-width="1.4"/>' % (
        ' '.join('%d,%d' % q for q in pts), ZHE)]
    s += [T(230, 118, '器', 9, FADE, 'middle'), T(230, 264, '破而未離', 10, ZHE, 'middle')]
    s += [T(410, 118, '問：訊也——問之始', 11, INK)]
    s += [T(410, 148, '聞：名達，詩曰令聞令望——問之終', 9, ZHE)]
    s += [T(410, 176, '璺：秦晉器破而未離謂之璺', 9, ZHE)]
    s += [T(410, 204, '運：東西為廣，南北為運', 9, FADE)]
    s += [T(410, 232, '訓：男曰教，女曰訓', 9, FADE)]
    s += [T(410, 260, '郡：人所羣聚也，秦置三十六郡', 9, FADE)]
    s += [T(410, 286, '糞與奮同户：穢也／揚也', 9, FADE)]
    s += concl(344, '問者，非訊之謂，乃訊而致聞之謂也')
    s += seal()
    return s


def f142():
    """142 焮：火在上，气在上上。"""
    s, _ = title_block('廣韻卷四　火氣上行')
    s += ['<path d="M230,252 C212,240 216,212 232,190 C248,212 250,240 230,252 Z" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    for k, dx in enumerate((-26, 0, 26)):
        s += ['<path d="M%d,178 C%d,168 %d,164 %d,152" fill="none" stroke="%s" stroke-width="0.9"/>' % (
            230 + dx, 222 + dx, 238 + dx, 230 + dx, FADE)]
    s += [T(230, 272, '火', 10, ZHE, 'middle'), T(230, 300, '氣', 10, FADE, 'middle')]
    s += [T(410, 118, '焮：火氣——火之形外，尚有火之氣', 11, INK)]
    s += [T(410, 148, '同户㾙「瘡中冷」、脪「瘡肉反出」', 9, ZHE)]
    s += [T(410, 176, '火氣所發，即人身之瘡', 9, FADE)]
    s += [T(410, 204, '靳：靳固——火之氣，亦人之固', 9, ZHE)]
    s += [T(410, 232, '斤：明明斤斤察也——斧斤借为明察', 9, FADE)]
    s += [T(410, 260, '垽：爾雅澱謂之垽，水底之沉', 9, FADE)]
    s += [T(410, 286, '隱·近·㒚：三字皆依附而居', 9, FADE)]
    s += concl(344, '焮者，非火之謂，乃火之氣之謂也')
    s += seal()
    return s


def f143():
    """143 願：水抵堰而止，欲有节。"""
    s, _ = title_block('廣韻卷四　水抵堰而止')
    for k, y in enumerate((168, 200, 232)):
        s += [L(140, y, 244, y, 1.0, FADE)]
    s += ['<rect x="248" y="152" width="9" height="96" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [T(184, 152, '水', 10, FADE, 'middle'), T(258, 268, '堰', 10, ZHE, 'middle')]
    s += [T(410, 118, '願：欲也、念也、思也；説文云大頭也', 11, INK)]
    s += [T(410, 148, '怨：恨也，説文恚也——二户相邻', 9, ZHE)]
    s += [T(410, 176, '愿：敬也、善也、謹也——欲而有节者', 9, ZHE)]
    s += [T(410, 204, '劵：釋名劵，綣也，相約束繾綣為限', 9, FADE)]
    s += [T(410, 232, '建：木名在弱水，直上百仞無枝', 9, FADE)]
    s += [T(410, 260, '健：易曰天行健', 9, FADE)]
    s += [T(410, 286, '万十八户：万紐于氏、萬舞、萬蟲名', 9, FADE)]
    s += concl(344, '願者，非欲之謂，乃欲而有節之謂也')
    s += seal()
    return s


def f144():
    """144 慁：一盂水，水中有杂。"""
    s, _ = title_block('廣韻卷四　一盂之雜')
    s += ['<ellipse cx="230" cy="198" rx="54" ry="60" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [L(176, 190, 284, 190, 0.9, FADE)]
    for dx, dy in ((-26, 210), (-6, 224), (18, 206), (30, 228), (-34, 236), (8, 244)):
        s += [DOT(230 + dx, dy, 1.8)]
    s += [T(230, 280, '溷，濁也', 10, ZHE, 'middle')]
    s += [T(410, 118, '慁：悶亂也、憂也、擾也、辱也', 11, INK)]
    s += [T(410, 148, '溷：濁也／圂：厠也，豕所居', 9, ZHE)]
    s += [T(410, 176, '一韵之味：水杂、人畜杂、耻杂', 9, ZHE)]
    s += [T(410, 204, '巽：顨卦為長女為風——杂而后有順', 9, FADE)]
    s += [T(410, 232, '困：亂也、逃也、病之甚也、極也', 9, FADE)]
    s += [T(410, 260, '鐏：柲下銅也，進戈者前其鐏', 9, FADE)]
    s += [T(410, 286, '寸：十粟為分，十分一寸，十寸一尺', 9, FADE)]
    s += concl(344, '慁者，非悶之謂，乃雜之謂也')
    s += seal()
    return s


def f145():
    """145 恨：艮为山为止为限。"""
    s, _ = title_block('廣韻卷四　止与限')
    s += [L(166, 148, 234, 148, 2.0, INK)]
    for y in (178, 208):
        s += [L(166, y, 194, y, 2.0, INK), L(206, y, 234, y, 2.0, INK)]
    s += [T(200, 240, '艮', 12, ZHE, 'middle'), T(200, 262, '艮為山，上陽下二陰', 8, FADE, 'middle')]
    s += [T(410, 118, '恨：怨也——一户只一字', 11, INK)]
    s += [T(410, 148, '艮：卦名也、止也、説文限也', 9, ZHE)]
    s += [T(410, 176, '止者，限也：愿不得则怨，怨到止处', 9, ZHE)]
    s += [T(410, 204, '茛：草名　珢：石次玉　詪：語也', 9, FADE)]
    s += [T(410, 232, '䭓·䭡：䭓䭡，飽也——二字为连语', 9, FADE)]
    s += [T(410, 260, '四户七字，全书最小之韵', 9, FADE)]
    s += [T(410, 286, '小而两字说飽：最小之韵亦不空', 9, FADE)]
    s += concl(344, '恨者，非怨之謂，乃限之謂也')
    s += seal()
    return s


def f146():
    """146 翰：一羽一日，皆出于干。"""
    s, _ = title_block('廣韻卷四　羽与日')
    s += [L(196, 262, 226, 158, 1.4, ZHE)]
    for k in range(6):
        y = 250 - k * 16
        s += [L(200 + k * 4, y, 214 + k * 4, y - 10, 0.8, FADE)]
        s += [L(200 + k * 4, y, 186 + k * 4, y - 10, 0.8, FADE)]
    s += [T(200, 286, '翰，鳥羽也', 10, ZHE, 'middle')]
    s += ['<circle cx="316" cy="186" r="20" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    for dx, dy in ((0, -30), (0, 30), (-30, 0), (30, 0)):
        s += [L(316 + dx * 0.9, 186 + dy * 0.9, 316 + dx * 1.3, 186 + dy * 1.3, 0.8, FADE)]
    s += [T(316, 232, '倝，日始出', 10, INK, 'middle')]
    s += [T(410, 118, '翰：鳥羽也、髙飛也、亦詞翰', 11, INK)]
    s += [T(410, 148, '説文曰天雞赤羽也——羽而后有筆', 9, ZHE)]
    s += [T(410, 176, '倝：日始出，光倝倝也，俗作翰', 9, ZHE)]
    s += [T(410, 204, '扞衛、垾小堤、榦垣板、幹莖幹', 9, FADE)]
    s += [T(410, 232, '暵、熯、旱：干者，亦枯也', 9, FADE)]
    s += [T(410, 260, '釬：釬金銀令相著——焊之古字', 9, FADE)]
    s += [T(410, 286, '案：趙王自持案進食，曹公欹案視書', 9, FADE)]
    s += concl(344, '翰者，非筆之謂，乃羽之謂也')
    s += seal()
    return s


def f147():
    """147 換：两物相易，双向之箭。"""
    s, _ = title_block('廣韻卷四　兩物相易')
    s += ['<rect x="152" y="176" width="52" height="44" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += ['<rect x="262" y="176" width="52" height="44" fill="none" stroke="%s" stroke-width="1.2"/>' % FADE]
    s += [L(210, 190, 258, 190, 1.2, ZHE), L(256, 190, 247, 186, 1.0, ZHE), L(256, 190, 247, 194, 1.0, ZHE)]
    s += [L(258, 210, 210, 210, 1.2, ZHE), L(212, 210, 221, 206, 1.0, ZHE), L(212, 210, 221, 214, 1.0, ZHE)]
    s += [T(178, 246, '彼', 10, FADE, 'middle'), T(288, 246, '此', 10, FADE, 'middle')]
    s += [T(410, 118, '換：易也——两物相易，各得其所无', 11, INK)]
    s += [T(410, 146, '亂：理也，又兵冦也、不理也', 9, ZHE)]
    s += [T(410, 172, '一韵之内，亂字先训理：反训之例', 9, ZHE)]
    s += [T(410, 198, '半·判·叛·畔四户相邻，皆言分', 9, FADE)]
    s += [T(410, 224, '貫户：祼灌祭、館待朝聘、冠笄、盥', 9, FADE)]
    s += [T(410, 250, '算：隷首作數，九章術，算長六寸', 9, FADE)]
    s += [T(410, 276, '縵：漢律賜衣，縵表白裏', 9, FADE)]
    s += [T(410, 302, '竄：从鼠在穴中——字形自白', 9, FADE)]
    s += concl(344, '換者，非易之謂，乃分而相易之謂也')
    s += seal()
    return s


def f148():
    """148 諫：直言穿阻而抵于心。"""
    s, _ = title_block('廣韻卷四　直言以悟人')
    s += [L(126, 204, 236, 204, 1.6, ZHE)]
    s += [L(228, 204, 219, 199, 1.1, ZHE), L(228, 204, 219, 209, 1.1, ZHE)]
    s += ['<rect x="186" y="150" width="10" height="108" fill="none" stroke="%s" stroke-width="0.9" stroke-dasharray="4 4"/>' % FADE]
    s += ['<circle cx="266" cy="204" r="17" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += [T(266, 244, '心', 10, INK, 'middle'), T(150, 244, '直言', 10, ZHE, 'middle')]
    s += [T(410, 118, '諫：諫諍直言以悟人也——不在阻，在悟', 11, INK)]
    s += [T(410, 146, '鴈：禮曰孟春鴻鴈來賔，贄用鴈，取其隨時', 9, ZHE)]
    s += [T(410, 172, '患：病·禍·憂·惡·苦，六义一戶', 9, ZHE)]
    s += [T(410, 198, '豢：牛馬曰芻，犬豕曰豢', 9, FADE)]
    s += [T(410, 224, '宦：仕宦亦閹宦，又學也，宦三年矣', 9, FADE)]
    s += [T(410, 250, '奻：訟也——二女同居而爭', 9, FADE)]
    s += [T(410, 276, '襻：衣襻——一枚衣扣自成一家', 9, FADE)]
    s += [T(410, 302, '㝈：雙生子，亦作孿', 9, FADE)]
    s += concl(344, '諫者，非諍之謂，乃直言以悟人之謂也')
    s += seal()
    return s


def f149():
    """149 襇：两幅之间一道缝，缝上有针脚。"""
    s, _ = title_block('廣韻卷四　一縫之間')
    s += ['<rect x="156" y="152" width="46" height="112" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += ['<rect x="204" y="152" width="46" height="112" fill="none" stroke="%s" stroke-width="1.0"/>' % FADE]
    s += [L(203, 152, 203, 264, 0.9, ZHE)]
    for k in range(4):
        y = 176 + k * 26
        s += [L(194, y, 212, y + 10, 0.9, ZHE), L(212, y, 194, y + 10, 0.9, ZHE)]
    s += [T(203, 290, '縫', 10, ZHE, 'middle')]
    s += [T(410, 118, '襇：裙也——裙以褶縫立形', 11, INK)]
    s += [T(410, 146, '袒：衣縫解；綻同上；䋎：補縫', 9, ZHE)]
    s += [T(410, 172, '一缝之解、之补，皆在此韵', 9, ZHE)]
    s += [T(410, 198, '間：厠也·瘳也·代也·送也·隔也', 9, FADE)]
    s += [T(410, 224, '瓣：瓜瓠瓣也；辨：以辨民器', 9, FADE)]
    s += [T(410, 250, '釆：象獸指爪分別也——字形自白', 9, FADE)]
    s += [T(410, 276, '盼：美目——詩所謂美目盼兮', 9, FADE)]
    s += [T(410, 302, '幻：幻化；蔄：人姓；扮：打扮', 9, FADE)]
    s += concl(344, '襇者，非裙之謂，乃縫之謂也')
    s += seal()
    return s


def f150():
    """150 霰：一点在中，八点散出。"""
    s, _ = title_block('廣韻卷四　如星而散')
    s += [DOT(214, 202, 4.0)]
    for k in range(8):
        import math as _m
        a = _m.radians(k * 45)
        s += [L(214 + 18 * _m.cos(a), 202 + 18 * _m.sin(a),
                214 + 46 * _m.cos(a), 202 + 46 * _m.sin(a), 0.8, FADE)]
        s += [DOT(214 + 52 * _m.cos(a), 202 + 52 * _m.sin(a), 1.6)]
    s += [T(214, 292, '霰', 11, ZHE, 'middle')]
    s += [T(410, 118, '霰：雨雪雜，釋名曰霰，星也', 11, INK)]
    s += [T(410, 146, '冰雪相搏，如星而散——散字是眼', 9, ZHE)]
    s += [T(410, 172, '縣：縣懸也，懸於郡也，楚莊王滅陳為縣', 9, ZHE)]
    s += [T(410, 198, '殿：軍後曰殿；上功曰最，下功曰殿', 9, FADE)]
    s += [T(410, 224, '甸：五百里甸服；湅：熟絲，周禮㡛氏涑絲', 9, FADE)]
    s += [T(410, 250, '片：丰也、判也，析木也', 9, FADE)]
    s += [T(410, 276, '薦：神人以薦遺黄帝，食薦，冬處松柏', 9, FADE)]
    s += [T(410, 302, '蜆：縊女——小黒蟲赤頭，喜自經', 9, FADE)]
    s += concl(344, '霰者，非雪之謂，乃散之謂也')
    s += seal()
    return s


def f151():
    """151 線：一线长连，线上有结。"""
    s, _ = title_block('廣韻卷四　一線之連')
    s += ['<path d="M124,206 C168,186 200,226 244,206 C288,186 320,226 350,206" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    for x, y in ((168, 196), (244, 206), (316, 214)):
        s += ['<circle cx="%d" cy="%d" r="5" fill="none" stroke="%s" stroke-width="1.0"/>' % (x, y, INK)]
    s += [T(152, 250, '一線', 10, ZHE, 'middle')]
    s += [T(410, 116, '線：線縷也；周禮縫人掌王宫縫線之事', 11, INK)]
    s += [T(410, 144, '繕：補也——線斷則補；禪讓·嬗傳同户', 9, ZHE)]
    s += [T(410, 170, '傳：釋名傳，傳也，以傳示後人；郵馬無常人', 9, ZHE)]
    s += [T(410, 196, '衍：水也、溢也、豐也，蔓延不㫁', 9, FADE)]
    s += [T(410, 222, '絭：連弩三十秦共一臂——线之张', 9, FADE)]
    s += [T(410, 248, '戀、孌、纏、邅：皆牽而不斷', 9, FADE)]
    s += [T(410, 274, '扇：舜作五明扇；箭：會稽竹箭可為矢', 9, FADE)]
    s += [T(410, 300, '釧：孫程十九人立順帝，各賜金釧指鐶', 9, FADE)]
    s += concl(344, '線者，非縷之謂，乃連之謂也')
    s += seal()
    return s


def f152():
    """152 嘯：撮口而吹，声自口出。"""
    s, _ = title_block('廣韻卷四　吹聲')
    s += ['<path d="M168,196 C186,176 206,176 214,196 C206,216 186,216 168,196 Z" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    for k in range(3):
        r = 22 + k * 16
        s += ['<path d="M%d,178 A%d,%d 0 0 1 %d,214" fill="none" stroke="%s" stroke-width="0.9"/>' % (
            226 + k * 10, 226 + k * 10, r, 226 + k * 10, FADE)]
    s += [T(186, 246, '口', 10, INK, 'middle')]
    s += [T(410, 118, '嘯：説文曰吹聲也——无詞而吹者', 11, INK)]
    s += [T(410, 146, '弔：弔死曰弔，弔生曰唁；覜：衆來曰覜，寡來曰聘', 9, ZHE)]
    s += [T(410, 172, '一韵之内，两两相对，各分生死众寡', 9, ZHE)]
    s += [T(410, 198, '叫：呼也；訆大呼、嘂髙聲、噭深聲', 9, FADE)]
    s += [T(410, 224, '釣：詹公釣十歳之鯉，太公釣兹泉遇文王', 9, FADE)]
    s += [T(410, 250, '料：料度量也；調：選也、韻調也', 9, FADE)]
    s += [T(410, 276, '窔：東南隅謂之窔——室之隅皆有名', 9, FADE)]
    s += [T(410, 302, '嬈与娎同户：一悲意，一喜貌', 9, FADE)]
    s += concl(344, '嘯者，非呼之謂，乃吹而自舒之謂也')
    s += seal()
    return s


def f153():
    """153 笑：喜见于外，眉目皆开。"""
    s, _ = title_block('廣韻卷四　欣也喜也')
    s += ['<path d="M158,206 C186,240 226,240 254,206" fill="none" stroke="%s" stroke-width="1.6"/>' % INK]
    s += ['<path d="M174,196 C190,190 206,190 218,196" fill="none" stroke="%s" stroke-width="1.0"/>' % INK]
    s += ['<path d="M224,196 C240,190 256,190 272,196" fill="none" stroke="%s" stroke-width="1.0"/>' % INK]
    for k in range(4):
        x = 160 + k * 34
        s += ['<path d="M%d,166 L%d,152" stroke="%s" stroke-width="0.8"/>' % (x, x + 6, FADE)]
    s += [T(206, 276, '笑', 14, ZHE, 'middle')]
    s += [T(410, 112, '笑：欣也，喜也——喜之見於外者', 11, INK)]
    s += [T(410, 140, '照：明也；詔：釋名曰詔，照也，照人暗不見事', 9, ZHE)]
    s += [T(410, 164, '燿十七字：耀、曜、覞並視、鷂為鸇變', 9, ZHE)]
    s += [T(410, 188, '要：約也；約与要同户——約束即是腰', 9, FADE)]
    s += [T(410, 212, '漂：韓信寄食於漂母（水中打絮曰漂）', 9, FADE)]
    s += [T(410, 236, '妙：好也；篎：小管也', 9, FADE)]
    s += [T(410, 260, '醮：祭也；釂：飲酒盡也；廟：守祧之官', 9, FADE)]
    s += [T(410, 284, '少：少府掌山海池澤之稅，少正夘孔子所誅', 9, FADE)]
    s += [T(410, 308, '一韵之中，喜与光并：笑在口，照在日', 9, ZHE)]
    s += concl(344, '笑者，非喜之謂，乃喜之見於外之謂也')
    s += seal()
    return s


def f154():
    """154 效：学而像之，影随形。"""
    s, _ = title_block('廣韻卷四　學也象也')
    for dx, col, sw in ((0, INK, 1.2), (34, FADE, 0.9)):
        x = 176 + dx
        s += ['<circle cx="%d" cy="168" r="11" fill="none" stroke="%s" stroke-width="%s"/>' % (x, col, sw)]
        s += ['<path d="M%d,180 L%d,214 M%d,214 L%d,240 M%d,214 L%d,240 M%d,196 L%d,196" stroke="%s" stroke-width="%s"/>' % (
            x, x, x, x - 12, x, x + 12, x - 16, x + 16, col, sw)]
    s += [T(196, 274, '效', 14, ZHE, 'middle')]
    s += [T(410, 112, '效：其也，學也，象也，又效力、效驗也', 11, INK)]
    s += [T(410, 140, '斆：學也，書曰惟斆學半——教即學之半', 9, ZHE)]
    s += [T(410, 164, '傚：教也，詩曰是則是傚，毛萇云言可法傚也', 9, ZHE)]
    s += [T(410, 188, '教：元命包云天垂文象，人行其事謂之教，教之為言傚也', 9, ZHE)]
    s += [T(410, 214, '孝：爾雅曰善父母為孝；孝經左契曰元氣混沌孝在其中', 9, FADE)]
    s += [T(410, 240, '豹：豹尾車象君子豹變；狐死首丘，豹死首山', 9, FADE)]
    s += [T(410, 264, '稍：出物有漸也；樂：好也；巢：棧閣也', 9, FADE)]
    s += [T(410, 288, '皃：儀皃也，籀文作貌——外見者為貌', 9, FADE)]
    s += [T(410, 310, '学、像、教：三字一线，皆在胡教·古孝之间', 9, ZHE)]
    s += concl(344, '效者，非學之謂，乃學而能像之謂也')
    s += seal()
    return s


def f155():
    """155 号：一号出而四达。"""
    s, _ = title_block('廣韻卷四　号令呼謚')
    s += ['<circle cx="206" cy="204" r="6" fill="%s"/>' % ZHE]
    for k in range(4):
        r = 18 + k * 17
        s += ['<path d="M206,%d A%d,%d 0 0 1 206,%d" fill="none" stroke="%s" stroke-width="0.9"/>' % (
            204 - r, r, r, 204 + r, FADE)]
        s += ['<path d="M206,%d A%d,%d 0 0 0 206,%d" fill="none" stroke="%s" stroke-width="0.9"/>' % (
            204 - r, r, r, 204 + r, FADE)]
    s += [T(206, 302, '号', 14, ZHE, 'middle')]
    s += [T(410, 112, '号：号令，又名也、呼也、謚也，亦作號', 11, INK)]
    s += [T(410, 140, '導：引也；纛：左纛以犛牛尾為之，繫左騑馬軛', 9, ZHE)]
    s += [T(410, 164, '奥：爾雅曰西南隅謂之奥——与嘯韵「窔（東南隅）」成对', 9, ZHE)]
    s += [T(410, 188, '冃：説文曰小兒蠻夷頭衣也——帽之祖', 9, FADE)]
    s += [T(410, 212, '瑁：圭名天子所執；冒：覆也；耄：老也', 9, FADE)]
    s += [T(410, 236, '奡：陸地行舟人也；驁：馬名；傲：慢也倨也', 9, FADE)]
    s += [T(410, 260, '竈：淮南子曰炎帝作火，死而為竈', 9, FADE)]
    s += [T(410, 284, '秏：减也，俗作耗；好：愛好，亦璧孔也', 9, FADE)]
    s += [T(410, 306, '到为姓：楚令尹屈到之後；喿：羣鳥聲也', 9, ZHE)]
    s += concl(344, '号者，非名之謂，乃呼而使聞之之謂也')
    s += seal()
    return s


def f156():
    """156 箇：明堂五室，左个右个。"""
    s, _ = title_block('廣韻卷四　枚也凡也')
    cx, cy, b, g = 206, 200, 26, 14
    for dx, dy in ((0, 0), (0, -1), (0, 1), (-1, 0), (1, 0)):
        x = cx + dx * (b + g)
        y = cy + dy * (b + g)
        s += ['<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.1"/>' % (
            x - b // 2, y - b // 2, b, b, INK)]
    s += [T(206, 302, '个', 14, ZHE, 'middle')]
    s += [T(166, 174, '左个', 8, ZHE, 'middle')]
    s += [T(410, 112, '箇：箇數，又枚也，凡也；個：偏也', 11, INK)]
    s += [T(410, 140, '个：明堂四靣偏室曰左个——「个」本是屋，後借為數', 9, ZHE)]
    s += [T(410, 164, '賀：慶也、擔也、勞也、加也；本齊慶封之後，避諱改賀', 9, ZHE)]
    s += [T(410, 190, '賀若·賀蘭·賀拔·賀賴·賀葛·賀婁·賀遂·賀悦：八门胡姓', 9, FADE)]
    s += [T(410, 214, '佐：助也；左：左右；作：造也——助手即左手', 9, FADE)]
    s += [T(410, 238, '軻：孟子居貧轗軻，故名軻字子輿——名與字皆從困來', 9, FADE)]
    s += [T(410, 262, '餓：不飽也——飢是穀不熟，餓是不飽', 9, FADE)]
    s += [T(410, 286, '些：楚語辭；那·哆：語助；呵：嘘氣；㰤：大笑', 9, FADE)]
    s += [T(410, 308, '邏：游兵也；拖：牽車也；大：唐佐切，又唐盖切', 9, ZHE)]
    s += concl(344, '箇者，非枚之謂，乃分而可數之謂也')
    s += seal()
    return s


def f157():
    """157 過：一条线越过尺端。"""
    s, _ = title_block('廣韻卷四　越也度也')
    s += ['<path d="M150,208 L268,208" stroke="%s" stroke-width="1.4"/>' % INK]
    for k in range(6):
        x = 150 + k * 22
        s += ['<path d="M%d,208 L%d,196" stroke="%s" stroke-width="0.8"/>' % (x, x, INK)]
    s += ['<path d="M132,236 L286,180" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += ['<path d="M278,176 L290,172 M286,186 L292,182" stroke="%s" stroke-width="0.7"/>' % ZHE]
    s += [T(206, 288, '過', 14, ZHE, 'middle')]
    s += [T(410, 112, '過：誤也、越也、責也、度也——四义一线', 11, INK)]
    s += [T(410, 138, '課：稅也、試也、第也——收稅、考核、名次同字', 9, ZHE)]
    s += [T(410, 162, '臥：釋名曰臥，化也，精氣變化不與覺時同也', 9, ZHE)]
    s += [T(410, 186, '貨：蔡氏化清經曰貨者化也，變化反易之物', 9, ZHE)]
    s += [T(410, 212, '唾·毻鳥易毛·蛻蛇去皮·毤落毛：一蜕字线', 9, FADE)]
    s += [T(410, 236, '播：揚也、放也、弃也，又種也、布也——两向', 9, FADE)]
    s += [T(410, 260, '磋：磨磋治象牙——詩曰如切如磋', 9, FADE)]
    s += [T(410, 284, '和：聲相應；盉：調味；磨：磑也；摩：按摩', 9, FADE)]
    s += [T(410, 306, '破为姓：破六韓常、破多羅氏後改潘', 9, ZHE)]
    s += concl(344, '過者，非越之謂，乃越其度之謂也')
    s += seal()
    return s


def f158():
    """158 禡：师止之地，立旗而祭。"""
    s, _ = title_block('廣韻卷四　師旅所止')
    s += ['<path d="M150,252 L272,252" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M206,252 L206,158" stroke="%s" stroke-width="1.6"/>' % INK]
    s += ['<path d="M206,158 C226,150 244,166 262,156 L262,196 C244,206 226,190 206,198 Z" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += [T(206, 290, '禡', 14, ZHE, 'middle')]
    s += [T(410, 112, '禡：師旅所止地祭名——行而止，止而祭', 11, INK)]
    s += [T(410, 138, '駕·稼·嫁同户：馬在軶中、種曰稼、女歸曰嫁，三字一「加」', 9, ZHE)]
    s += [T(410, 162, '亞：次也、就也、醜也；婭：兩壻相謂為亞', 9, ZHE)]
    s += [T(410, 188, '䄍：夏曰清祀，殷曰嘉平，周曰大䄍，秦曰臘——一祭四名', 9, ZHE)]
    s += [T(410, 212, '夜：君子有四時，朝聽政、晝訪問、夕修令、夜安身', 9, FADE)]
    s += [T(410, 236, '射：周禮五射——白矢·參連·剡注·襄尺·井儀', 9, FADE)]
    s += [T(410, 260, '霸：國語曰霸，把也，把持諸侯之權', 9, FADE)]
    s += [T(410, 284, '化：變也，匕从到人——倒着的人，才是化', 9, FADE)]
    s += [T(410, 306, '䖳：水母無目，以蝦為目；瓦：泥瓦屋', 9, ZHE)]
    s += concl(344, '禡者，非祭之謂，乃止而祭之之謂也')
    s += seal()
    return s


def f159():
    """159 漾：水溢而犹循其岸。"""
    s, _ = title_block('廣韻卷四　水溢蕩皃')
    for k in range(4):
        y = 168 + k * 22
        s += ['<path d="M144,%d C164,%d 184,%d 204,%d C224,%d 244,%d 264,%d" fill="none" stroke="%s" stroke-width="1.0"/>' % (
            y, y - 8, y + 8, y, y - 8, y + 8, y, INK if k == 0 else FADE)]
    s += ['<path d="M286,150 L300,250" stroke="%s" stroke-width="1.2"/>' % ZHE]
    s += ['<path d="M264,158 C276,152 288,162 300,154" fill="none" stroke="%s" stroke-width="1.0"/>' % ZHE]
    s += [T(206, 288, '漾', 14, ZHE, 'middle')]
    s += [T(410, 112, '漾：水名在隴西；瀁：水溢蕩皃', 11, INK)]
    s += [T(410, 138, '讓：交讓木名，兩樹相對，一枮則一生，岷山有之', 9, ZHE)]
    s += [T(410, 162, '障：王君夫絲布步障三十里，石崇錦障五十里以敵之', 9, ZHE)]
    s += [T(410, 186, '向：説文曰北出牖也，从宀口，詩云塞向墐户', 9, ZHE)]
    s += [T(410, 212, '量：合斗斛；尚：凡主天子之物皆曰尚，尚醫尚食', 9, FADE)]
    s += [T(410, 236, '妄：望，説文曰出亡在外望其還也；朢：月滿與日相朢', 9, FADE)]
    s += [T(410, 260, '醤：南越食唐蒙蜀蒟醬；匠：巫卜陶匠皆以事為氏', 9, FADE)]
    s += [T(410, 284, '恙：噬蟲善食人心也；養：供養；帳：小帳曰斗帳', 9, FADE)]
    s += [T(410, 306, '相：相國丞相皆秦官，金印紫綬，掌丞天子', 9, ZHE)]
    s += concl(344, '漾者，非溢之謂，乃溢而猶循其岸之謂也')
    s += seal()
    return s


def f160():
    """160 宕：洞屋，中空可容。"""
    s, _ = title_block('廣韻卷四　洞屋也')
    s += ['<path d="M150,206 L206,158 L262,206" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
    s += ['<path d="M150,206 L150,262 M262,206 L262,262" stroke="%s" stroke-width="1.4"/>' % INK]
    s += ['<path d="M150,262 L262,262" stroke="%s" stroke-width="1.2"/>' % INK]
    for k in range(3):
        y = 220 + k * 12
        s += ['<path d="M172,%d L240,%d" stroke="%s" stroke-width="0.7" stroke-dasharray="5 7"/>' % (y, y, FADE)]
    s += [T(206, 300, '宕', 14, ZHE, 'middle')]
    s += [T(410, 112, '宕：洞屋，一曰過也；逿：過也——屋与过同训', 11, INK)]
    s += [T(410, 138, '曠：空明也、逺也、大也、乆也；壙：墓穴；喪：亡也', 9, ZHE)]
    s += [T(410, 162, '譡：言中理；儅：不中——中与不中，两字对门', 9, ZHE)]
    s += [T(410, 186, '抗：以手抗舉也，縣也，拒也；伉儷，敵也', 9, ZHE)]
    txt_note = '纊：細緜也，禹貢豫州厥貢厥篚纎纊'
    s += [T(410, 212, txt_note, 9, FADE)]
    s += [T(410, 236, '浪：謔浪、游浪；漭：漭浪大野；汪：水臭也', 9, FADE)]
    s += [T(410, 260, '吭：鳥咽也；頏：咽頏；笐：衣架；葬：葬蔵也', 9, FADE)]
    s += [T(410, 284, '藏：庫蔵曰帑；奘：駔大也；譡之闣：閃闣人也', 9, FADE)]
    s += [T(410, 306, '蕩·盪·湯同户：水之名、行之荡、热之汤', 9, ZHE)]
    s += concl(344, '宕者，非過之謂，乃空而能容之謂也')
    s += seal()
    return s


def f161():
    """161 映：一物受光，影自其侧出。"""
    s, _ = title_block('廣韻卷四　明也隐也')
    s += ['<circle cx="150" cy="150" r="9" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    for k in range(4):
        s += ['<path d="M162,%d L236,%d" stroke="%s" stroke-width="0.7"/>' % (156 + k * 6, 180 + k * 4, FADE)]
    s += ['<rect x="206" y="196" width="26" height="46" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    for k in range(4):
        y = 236 + k * 4
        s += ['<path d="M232,%d L300,%d" stroke="%s" stroke-width="0.8"/>' % (y, y + 10, FADE)]
    s += [T(206, 300, '映', 14, ZHE, 'middle')]
    s += [T(410, 112, '映：明也，隐也——一物受光，其影自侧而出', 11, INK)]
    s += [T(410, 138, '鏡：穆王時渠胥國貢火齊鏡，廣三尺六寸，暗中視如畫', 9, ZHE)]
    s += [T(410, 162, '甘卓照鏡不覩其頭，視庭樹而頭在樹上——照而失其形', 9, ZHE)]
    s += [T(410, 186, '命：使也、教也、道也、信也、計也、召也——六义一字', 9, ZHE)]
    s += [T(410, 212, '孟：仲孫為三桓之孟，故曰孟氏；長也、勉也、始也', 9, FADE)]
    s += [T(410, 236, '慶为州：義渠戎國之城，魏置朔州，隋立慶州；姓出齊慶封', 9, FADE)]
    s += [T(410, 260, '詠·泳·禜同户：歌、潛行、祭名（周禮縈門用瓢齎）', 9, FADE)]
    s += [T(410, 284, '生（所敬切）：鼪鼬䑕、貹財富；牚：邪柱也；榜：榜人', 9, FADE)]
    s += [T(410, 306, '競训争·强·逐·髙·遽——五义一路向上', 9, ZHE)]
    s += concl(344, '映者，非明之謂，乃受光而見其形之謂也')
    s += seal()
    return s


def f162():
    """162 諍：两言相向，一横止之。"""
    s, _ = title_block('廣韻卷四　諌諍也止也')
    s += ['<path d="M196,158 L196,166" stroke="%s" stroke-width="2.0"/>' % INK]
    s += ['<path d="M212,158 L212,166" stroke="%s" stroke-width="2.0"/>' % INK]
    s += ['<path d="M180,196 L180,204 M196,196 L196,204 M212,196 L212,204" stroke="%s" stroke-width="2.0"/>' % INK]
    s += ['<path d="M180,222 L212,222" stroke="%s" stroke-width="2.0"/>' % INK]
    s += ['<path d="M164,266 L228,266" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [T(196, 302, '諍', 14, ZHE, 'middle')]
    s += [T(410, 112, '諍：諌諍也，止也，亦作争——争而以言止之', 11, INK)]
    s += [T(410, 140, '迸：散也；北諍切——散是争的结局', 9, ZHE)]
    s += [T(410, 164, '䨻：雷䨻䨻聲；皆也、俱也——一齐响，一齐到', 9, FADE)]
    s += [T(410, 188, '鞕·硬：堅牢也——争到极处，剩下的是硬', 9, FADE)]
    s += [T(410, 212, '轟·輷：衆車聲也——一车之声与众车之声', 9, FADE)]
    s += [T(410, 236, '䙬：郭璞江賦云䙬以蘭紅；嫈：小心態', 9, FADE)]
    s += [T(410, 262, '六户十字，全卷最小；字少而声多：诤、雷、车', 9, ZHE)]
    s += concl(344, '諍者，非争之謂，乃以言止争之謂也')
    s += seal()
    return s


def f163():
    """163 勁：正而立，立而健。"""
    s, _ = title_block('廣韻卷四　勁健也')
    s += ['<path d="M170,166 L242,166" stroke="%s" stroke-width="1.5"/>' % INK]
    s += ['<path d="M170,240 L242,240" stroke="%s" stroke-width="1.5"/>' % INK]
    s += ['<path d="M170,206 L206,206" stroke="%s" stroke-width="1.5"/>' % INK]
    s += ['<path d="M206,166 L206,240" stroke="%s" stroke-width="2.0"/>' % ZHE]
    s += [T(206, 292, '正', 14, ZHE, 'middle')]
    s += [T(410, 112, '勁：勁健也；政：釋名曰政，正也，下所取正也', 11, INK)]
    s += [T(410, 138, '聖：生也、通也、聲也；風俗通云聖者聲也，聞聲知情', 9, ZHE)]
    s += [T(410, 162, '姓：説文云姓，人所生也，从女生聲——姓从女始', 9, ZHE)]
    s += [T(410, 186, '令：善也、命也、律也、法也；詅：自衒賣也', 9, FADE)]
    s += [T(410, 210, '聘：聘問也、訪也；娉：娶也；俜：伶俜也', 9, FADE)]
    s += [T(410, 234, '浄：無垢也；請：延請，亦朝請，漢官名，張禹首為之', 9, FADE)]
    s += [T(410, 258, '盛：姓出北海太守盛苞，其先姓爽，避元帝諱改盛', 9, FADE)]
    s += [T(410, 282, '鄭：周宣王封母弟友於鄭，滎陽等五望；呈：自媒衒', 9, FADE)]
    s += [T(410, 306, '正：正當也、長也、定也、平也、是也、君也', 9, ZHE)]
    s += concl(344, '勁者，非强之謂，乃正而能立之謂也')
    s += seal()
    return s


def f164():
    """164 徑：两点之间，一条直道。"""
    s, _ = title_block('廣韻卷四　步道也')
    s += ['<path d="M150,236 L262,164" stroke="%s" stroke-width="0.9"/>' % FADE]
    s += ['<path d="M150,252 L262,180" stroke="%s" stroke-width="0.9"/>' % FADE]
    s += ['<circle cx="150" cy="244" r="4" fill="%s"/>' % INK]
    s += ['<circle cx="262" cy="172" r="4" fill="%s"/>' % ZHE]
    s += ['<path d="M152,238 L260,168" stroke="%s" stroke-width="1.2" stroke-dasharray="6 6"/>' % ZHE]
    s += [T(206, 300, '徑', 14, ZHE, 'middle')]
    s += [T(410, 112, '徑：步道也；逕：「近也」；俓：「直也」——径是直而近', 11, INK)]
    s += [T(410, 138, '脛：釋名曰脛，莖也，直而長似物莖也；桱：木似杉而硬', 9, ZHE)]
    s += [T(410, 162, '定：州名，帝堯始封唐國之城，後魏置安州，改定州，以安定天下為名', 9, ZHE)]
    s += [T(410, 186, '定之方中：詩云「定之方中」，定，營室也——星名与室名同字', 9, ZHE)]
    s += [T(410, 212, '錠：豆有足曰錠，無足曰鐙——礼器之名，以足分', 9, FADE)]
    s += [T(410, 236, '罄：説文曰器中空也；磬、殸、鑋：空器、石乐、金声', 9, FADE)]
    s += [T(410, 260, '佞：諂也，一曰才也——一训两向，才与谄同字', 9, FADE)]
    s += [T(410, 284, '腥：豕息肉，肉中似米；醒：酒醒；睲：目睲', 9, FADE)]
    s += [T(410, 306, '聽：侍也、聆也、謀也；零：零落；令：令支縣在遼西', 9, ZHE)]
    s += concl(344, '徑者，非路之謂，乃直而近之謂也')
    s += seal()
    return s


def f165():
    """165 證：两半合符，合则缝消。"""
    s, _ = title_block('廣韻卷四　驗也')
    # 左半符
    s += ['<path d="M150,150 L246,150 L246,168 L232,168 L232,186 L246,186 L246,204 L150,204 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    # 右半符（互补）
    s += ['<path d="M254,150 L350,150 L350,204 L254,204 L254,186 L268,186 L268,168 L254,168 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += ['<path d="M246,118 L246,236" stroke="%s" stroke-width="0.8" stroke-dasharray="4 5"/>' % FADE]
    s += ['<path d="M254,118 L254,236" stroke="%s" stroke-width="0.8" stroke-dasharray="4 5"/>' % FADE]
    s += [T(250, 268, '兩半相合，縫乃不見', 10, FADE, 'middle')]
    s += [T(410, 112, '證：驗也；烝：熱也。一驗一熱，同在一韵', 11, INK)]
    s += [T(410, 138, '應：「物相應也」＋譍「以言對也」——相应、以言对', 9, ZHE)]
    s += [T(410, 162, '認：認物，而證切又而振切；瞪·覴：皆「直視皃」', 9, ZHE)]
    s += [T(410, 186, '孕·媵·賸：懷孕、送女從嫁、物相贈——送与受', 9, ZHE)]
    s += [T(410, 210, '甑：古史考曰黃帝始作甑；䰝、籀文、䙢：一器三名', 9, FADE)]
    s += [T(410, 234, '勝州：春秋戎狄地，戰國晉趙地，漢雲中五原，唐改勝州', 9, FADE)]
    s += [T(410, 258, '稱：「愜意，又是也、等也、銓也、度也」，俗作秤', 9, FADE)]
    s += [T(410, 282, '丞：縣名在沂州，匡衡所居；殑伽：釋典殑伽，即恒河', 9, ZHE)]
    s += concl(344, '證者，非知之謂，乃對而後知之之謂也')
    s += seal()
    return s


def f166():
    """166 嶝：一阶一阶上去，与葬下土相对。"""
    s, _ = title_block('廣韻卷四　小坂也')
    # 阶梯自左下升至右上
    pts = [(140, 210), (170, 210), (170, 192), (200, 192), (200, 174), (230, 174), (230, 156), (260, 156)]
    path = 'M' + ' L'.join('%d,%d' % p for p in pts)
    s += ['<path d="%s" stroke="%s" stroke-width="1.3" fill="none"/>' % (path, ZHE)]
    for i in range(3):
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.7"/>' % (140 + i * 30, 226, 170 + i * 30, 226, FADE)]
    # 墓坑（堋：丧葬下土）
    s += ['<path d="M300,214 L300,238 L344,238 L344,214" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<path d="M300,214 L344,214" stroke="%s" stroke-width="0.7" stroke-dasharray="4 4"/>' % FADE]
    s += [T(322, 258, '堋：下土', 9, INK, 'middle')]
    s += [T(196, 292, '嶝：一階一階', 10, ZHE, 'middle')]
    s += [T(410, 112, '嶝：小坂；鐙：鞍鐙；隥：梯隥；橙：几橙；凳：牀凳；磴：巖磴', 10, INK)]
    s += [T(410, 138, '一戶七字，全是「墊腳使登高」之物：馬鐙、梯級、几凳、石階', 9, ZHE)]
    s += [T(410, 162, '亘：通也、遍也、竟也，出方言；堩：路也；搄·縆：急張', 9, ZHE)]
    s += [T(410, 186, '鄧：周為申國，平王母申后之家；秦置南陽郡；隋改鄧州', 9, ZHE)]
    s += [T(410, 210, '鄧姓：武丁封叔父于河北為鄧侯，後因氏焉，出南陽安定二望', 9, ZHE)]
    s += [T(410, 234, '贈：玩也、好也、相送也；蹭蹬：失路之貌', 9, FADE)]
    s += [T(410, 258, '堋：束棺下之，説文作堋，喪葬下土也——與登高正相反', 9, FADE)]
    s += [T(410, 282, '懜：不明；㱥磴：困病；䮴：行欲倒；幐：囊屬', 9, FADE)]
    s += concl(344, '嶝者，非高之謂，乃一階一階而高之謂也')
    s += seal()
    return s


def f167():
    """167 宥：口宽底窄，有余乃与人。"""
    s, _ = title_block('廣韻卷四　寬也')
    # 敞口大器
    s += ['<path d="M120,160 L300,160 L268,252 L152,252 Z" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    # 内中水线（有余）
    s += ['<path d="M132,196 L288,196" stroke="%s" stroke-width="0.9" stroke-dasharray="7 5"/>' % ZHE]
    s += ['<path d="M120,160 L300,160" stroke="%s" stroke-width="1.6"/>' % ZHE]
    # 溢出与人：右侧短弧与虚线递出
    s += ['<path d="M300,178 Q330,186 356,206" stroke="%s" stroke-width="0.9" stroke-dasharray="5 5" fill="none"/>' % FADE]
    s += ['<circle cx="362" cy="212" r="6" fill="none" stroke="%s" stroke-width="1"/>' % ZHE]
    s += [T(210, 282, '口寬底窄，故有餘', 10, ZHE, 'middle')]
    s += [T(410, 112, '宥：寬也；又：又猶更也；佑：佐也助也；祐：神助；侑：勸食', 10, INK)]
    s += [T(410, 138, '一韵之骨曰「與」：佐、助、勸食、付、售、貳、倅——有余乃与人', 9, ZHE)]
    s += [T(410, 162, '救：護也止也，兼姓（漢諌議大夫救仁）；廐：釋名曰廐，聚也', 9, ZHE)]
    s += [T(410, 186, '籀：史籀，周宣王太史，造大篆；胄：説文曰兠鍪也', 9, ZHE)]
    s += [T(410, 210, '狩：冬獵；獸：字林云兩足曰禽，四足曰獸；守：太守；首：自首前罪', 9, ZHE)]
    s += [T(410, 234, '繡：尚書大傳曰未命為士不得衣繡——一针线见爵秩', 9, FADE)]
    s += [T(410, 258, '蜼：似獮猴鼻露向上，雨則自懸於樹，以尾塞鼻', 9, FADE)]
    s += [T(410, 282, '復：又·返·往來·安·白·告六训；覆：伏兵曰覆；售：賣物出手', 9, FADE)]
    s += concl(344, '宥者，非寬之謂，乃有餘而與人之謂也')
    s += seal()
    return s


def f168():
    """168 候：漏刻与土堠，候者知时知地。"""
    s, _ = title_block('廣韻卷四　伺候也')
    # 漏壶
    s += ['<path d="M140,170 Q140,150 160,150 L196,150 Q216,150 216,170 L216,222 L140,222 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M140,196 L216,196" stroke="%s" stroke-width="0.8" stroke-dasharray="6 5"/>' % ZHE]
    s += ['<path d="M178,222 L178,248" stroke="%s" stroke-width="0.9"/>' % INK]
    s += ['<circle cx="178" cy="254" r="3" fill="%s"/>' % ZHE]
    for i in range(6):
        s += ['<path d="M232,%d L244,%d" stroke="%s" stroke-width="0.7"/>' % (158 + i * 11, 158 + i * 11, FADE)]
    s += [T(178, 290, '漏刻：晝夜百刻', 9, ZHE, 'middle')]
    # 土堠
    s += ['<path d="M300,222 L332,222 Q352,222 348,196 L336,166 Q334,160 322,160 L314,160 Q316,168 316,196 Z" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<path d="M312,204 L342,204" stroke="%s" stroke-width="0.7" stroke-dasharray="4 4"/>' % FADE]
    s += [T(328, 268, '堠：封堠', 9, INK, 'middle')]
    s += [T(410, 112, '候：伺候，又姓，周禮有候人，其後氏焉；堠：今封堠也', 10, INK)]
    s += [T(410, 138, '漏：説文曰以銅受水刻節，晝夜百刻；又禹耳三漏', 9, ZHE)]
    s += [T(410, 162, '后：君也、皇后也；後：方言云先後猶娣姒', 9, ZHE)]
    s += [T(410, 186, '鱟：形如叀文，青黒色，十二足，長五六尺，似蠏，雌常負雄，必得其雙', 9, FADE)]
    s += [T(410, 210, '竇：夏帝相遭有窮氏之難，其妃方娠，逃出自竇而生少康', 9, ZHE)]
    s += [T(410, 234, '寇：蘇忿生為武王司宼，後以官為氏；鬭：楚大夫鬭伯比', 9, ZHE)]
    s += [T(410, 258, '槈：薅器，柄長三尺，刃廣二寸，以刺地除草', 9, FADE)]
    s += [T(410, 282, '袤：東西曰廣，南北曰袤；鬥：兩士相對，兵仗在後', 9, FADE)]
    s += concl(344, '候者，非待之謂，乃先期而知之之謂也')
    s += seal()
    return s


def f169():
    """169 幼：一株未及长成的苗。"""
    s, _ = title_block('廣韻卷四　少也')
    s += ['<path d="M196,236 L196,206" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M196,204 Q172,176 158,188 Q176,200 196,204 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += ['<path d="M196,204 Q220,176 234,188 Q216,200 196,204 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += ['<path d="M196,206 L196,232" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M148,236 L254,236" stroke="%s" stroke-width="0.9"/>' % FADE]
    s += ['<path d="M210,206 Q232,178 214,160" stroke="%s" stroke-width="0.8" stroke-dasharray="4 5" fill="none"/>' % FADE]
    s += [T(196, 264, '未及長，故曰幼', 10, ZHE, 'middle')]
    s += [T(410, 118, '幼：少也；一韵四户五字，全卷最小之韵', 11, INK)]
    s += [T(410, 144, '謬：誤也、詐也、差也、欺也——一训四向，皆「不对」', 9, ZHE)]
    s += [T(410, 168, '繆：紕繆，又姓，漢書儒林傳有申公弟子繆生', 9, ZHE)]
    s += [T(410, 192, '䠗：䠗蹌，行貌；巨幼切户：䠗醜行之貌', 9, FADE)]
    s += [T(410, 216, '「幼」与「謬」同在一韵：未成者常差，差者亦未成', 9, FADE)]
    s += [T(410, 240, '伊謬·靡幼·丘繆·巨幼：四切语皆收「幼」音', 9, FADE)]
    s += concl(344, '幼者，非小之謂，乃未及長之謂也')
    s += seal()
    return s


def f170():
    """170 沁：水渗入土。"""
    s, _ = title_block('廣韻卷四　水名　亦州名')
    s += ['<path d="M132,168 L300,168" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<path d="M136,168 L136,244 M292,168 L292,244" stroke="%s" stroke-width="0.7"/>' % FADE]
    for i, x in enumerate((168, 214, 260)):
        s += ['<path d="M%d,150 L%d,176 L%d,196 L%d,220" stroke="%s" stroke-width="0.9" stroke-dasharray="4 4" fill="none"/>' % (x, x - 6, x + 6, x, ZHE)]
        s += ['<circle cx="%d" cy="228" r="2.6" fill="%s"/>' % (x, ZHE)]
    s += [T(214, 272, '渗而入之，谓沁', 10, ZHE, 'middle')]
    s += [T(410, 112, '沁：水名在上黨，亦州名', 10, INK)]
    s += [T(410, 138, '本漢榖遠縣，後魏置沁源縣，武德初置州，因沁水以名之', 9, ZHE)]
    s += [T(410, 162, '一韵之骨曰「渗入」：浸·滲·蔭·窨，皆水气入也', 9, ZHE)]
    s += [T(410, 186, '鴆：大如鴞，紫緑色，有毒，頸長七八寸，食蛇蝮', 9, ZHE)]
    s += [T(410, 210, '名運目，雌名陰諧，以其毛歷飲食則殺人', 9, ZHE)]
    s += [T(410, 234, '禁：制也、謹也、止也，避王莽家諱改曰省', 9, FADE)]
    s += [T(410, 258, '讖：釋名曰讖，纖也，其義纖微——秘在其纖', 9, FADE)]
    s += [T(410, 282, '罧：聚柴水中，魚得寒入其裏藏隐，因以簿圍取', 9, FADE)]
    s += [T(410, 306, '枕：飲水曲肱而枕之；揕：右手揕其胸；賃：傭借', 9, FADE)]
    s += concl(344, '沁者，非水名之謂，乃水渗而入之之謂也')
    s += seal()
    return s


def f171():
    """171 勘：两本对校，一朱点出异。"""
    s, _ = title_block('廣韻卷四　校也')
    for i in range(5):
        y = 170 + i * 20
        s += ['<path d="M150,%d L248,%d" stroke="%s" stroke-width="0.9"/>' % (y, y, INK)]
        s += ['<path d="M300,%d L398,%d" stroke="%s" stroke-width="0.9"/>' % (y, y, INK)]
        if i > 0:
            s += ['<path d="M248,%d L300,%d" stroke="%s" stroke-width="0.6" stroke-dasharray="3 4"/>' % (y, y, FADE)]
    s += ['<path d="M136,158 L410,158" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += ['<circle cx="274" cy="210" r="4.5" fill="%s"/>' % ZHE]
    s += [T(273, 264, '兩本相校，朱點其異', 9, ZHE, 'middle')]
    s += [T(410, 112, '勘：校也；一韵之骨曰「較」', 10, INK)]
    s += [T(410, 138, '紺：青赤色也；淦：新淦縣；灨：章貢二水合流立縣', 9, ZHE)]
    s += [T(410, 162, '憾：恨也；琀：送死口中玉，亦作含——含玉之礼', 9, ZHE)]
    s += [T(410, 186, '暗：日無光，又黙也、深也、貪也、不明也', 9, ZHE)]
    s += [T(410, 210, '僋：僋俕癡貌；憛：憛㤾懷憂；誩：競言也', 9, FADE)]
    s += [T(410, 234, '醰：酒味不長；篸：以針篸物；撍：手撼', 9, FADE)]
    s += [T(410, 258, '轗軻：坎壈也；磡：巖崖之下；竷：擊也', 9, FADE)]
    s += concl(344, '勘者，非看之謂，乃兩本相較而後定之謂也')
    s += seal()
    return s


def f172():
    """172 闞：高处向下瞰。"""
    s, _ = title_block('廣韻卷四　視也　魯邑')
    # 高台
    s += ['<path d="M140,150 L300,150 L300,158 L140,158 Z" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<path d="M140,158 L140,232 L300,232" stroke="%s" stroke-width="0.7" stroke-dasharray="6 5" fill="none"/>' % FADE]
    # 眼
    s += ['<path d="M186,190 Q220,168 254,190 Q220,212 186,190 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += ['<circle cx="220" cy="190" r="7" fill="none" stroke="%s" stroke-width="0.9"/>' % INK]
    s += ['<circle cx="220" cy="190" r="2.6" fill="%s"/>' % INK]
    s += ['<path d="M220,200 L232,240" stroke="%s" stroke-width="0.7" stroke-dasharray="3 4"/>' % FADE]
    s += [T(220, 258, '居高而視下，曰瞰', 9, ZHE, 'middle')]
    s += [T(410, 112, '闞：魯邑，亦視也，又姓，左傳齊大夫闞止', 10, INK)]
    s += [T(410, 138, '瞰：視也；睒：候視——一高一低，皆在「看」', 9, ZHE)]
    s += [T(410, 162, '濫：叨濫、汎濫；㜮：貪也、失禮也、過差也', 9, ZHE)]
    s += [T(410, 186, '䌫：維舟，吳書曰甘寧常以繒錦維舟，去輙割弃以示奢', 9, ZHE)]
    s += [T(410, 210, '賧：夷人以財贖罪——一条异族之法', 9, FADE)]
    s += [T(410, 234, '憨：害也、果決也；憺：恬静；倓：安也、静也', 9, FADE)]
    s += [T(410, 258, '澹·淡·啗·啖：水摇、水味、食也、誑也', 9, FADE)]
    s += [T(410, 282, '暫：左傳云婦人暫而免諸國，暫猶卒也', 9, FADE)]
    s += concl(344, '闞者，非視之謂，乃居髙而瞰下之之謂也')
    s += seal()
    return s


def f173():
    """173 豔：色盛而溢出其框。"""
    s, _ = title_block('廣韻卷四　美色也')
    s += ['<path d="M186,150 L300,150 L300,232 L186,232 Z" fill="none" stroke="%s" stroke-width="1"/>' % FADE]
    s += ['<circle cx="243" cy="191" r="22" fill="none" stroke="%s" stroke-width="1.2"/>' % ZHE]
    for i, (x1, y1, x2, y2) in enumerate([(300,191,338,191),(186,191,148,191),(243,150,243,118),(243,232,243,262),(286,160,314,138),(200,222,172,244)]):
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (x1, y1, x2, y2, ZHE)]
    s += [T(243, 292, '色盛则溢，故曰豔', 10, ZHE, 'middle')]
    s += [T(410, 112, '豔：美色也；爓：光也；焰：上同；焱：火華；灩：水波動貌', 10, INK)]
    s += [T(410, 138, '一韵之骨曰「盛而溢」：火、水、色，三者皆溢', 9, ZHE)]
    s += [T(410, 162, '鹽：以塩醃也，本音平聲——一个名词借作动词', 9, ZHE)]
    s += [T(410, 186, '驗：證也、徵也、效也；説文云馬名也', 9, ZHE)]
    s += [T(410, 210, '窆：下棺；砭：石針，以石刺病——一棺一针', 9, FADE)]
    s += [T(410, 234, '壍：坑也，遶城水也——护城河之名', 9, FADE)]
    s += [T(410, 258, '槧：釋名曰槧版長三尺者也，槧漸也，言漸漸然長也', 9, FADE)]
    s += [T(410, 282, '覘：候也、闚視也；襜·韂：鞍小障泥；殮：殯殮', 9, FADE)]
    s += concl(344, '豔者，非色之謂，乃色之盛而溢者之謂也')
    s += seal()
    return s


def f174():
    """174 㮇：一杖拨火，火乃明。"""
    s, _ = title_block('廣韻卷四　火杖')
    s += ['<path d="M216,258 Q204,230 216,196 Q228,230 216,258 Z" fill="none" stroke="%s" stroke-width="1.3"/>' % ZHE]
    s += ['<path d="M188,258 Q180,240 188,222 Q196,240 188,258 Z" fill="none" stroke="%s" stroke-width="0.9"/>' % FADE]
    s += ['<path d="M244,258 Q236,240 244,222 Q252,240 244,258 Z" fill="none" stroke="%s" stroke-width="0.9"/>' % FADE]
    s += ['<path d="M216,258 L216,272" stroke="%s" stroke-width="0.8"/>' % INK]
    s += ['<path d="M150,258 L206,224" stroke="%s" stroke-width="1.4"/>' % INK]
    s += ['<path d="M216,150 L216,176" stroke="%s" stroke-width="0.6" stroke-dasharray="4 4"/>' % FADE]
    s += ['<path d="M198,160 L234,160" stroke="%s" stroke-width="0.6" stroke-dasharray="4 4"/>' % FADE]
    s += [T(216, 288, '撥之則明，不撥則暗', 10, ZHE, 'middle')]
    s += [T(410, 112, '㮇：火杖；煔：火光；舚：舌出貌；忝：辱也', 10, INK)]
    s += [T(410, 138, '店：店舎；崔豹古今注云店置，所以置貨鬻物也', 9, ZHE)]
    s += [T(410, 162, '念：思也，又姓，西魏太傅念賢', 9, ZHE)]
    s += [T(410, 186, '䃸磹：電光也——一字言闪，一字言雷之后', 9, ZHE)]
    s += [T(410, 210, '坫：墇也、屏也；墊：下也，又墊江在巴郡', 9, FADE)]
    s += [T(410, 234, '㝪：説文曰屋傾下也；埝：下也；沾：水名在上黨', 9, FADE)]
    s += [T(410, 258, '僭：擬也、差也；䁮：閉目思也；酓：苦味', 9, FADE)]
    s += [T(410, 282, '兼：古念切；傔：傔從；稴䆎：禾草不實之貌', 9, FADE)]
    s += concl(344, '㮇者，非火之謂，乃以杖撥火而使之明之謂也')
    s += seal()
    return s


def f175():
    """175 釅：味厚而不散。"""
    s, _ = title_block('廣韻卷四　酒醋味厚')
    s += ['<path d="M168,168 Q168,156 180,156 L232,156 Q244,156 244,168 L244,236 L168,236 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M168,196 L244,196" stroke="%s" stroke-width="0.8" stroke-dasharray="6 5"/>' % ZHE]
    s += ['<path d="M206,156 L206,142" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<path d="M206,240 L206,268" stroke="%s" stroke-width="5.5"/>' % ZHE]
    s += ['<path d="M206,272 L206,280" stroke="%s" stroke-width="2.5"/>' % ZHE]
    s += [T(206, 292, '厚而不散，故曰釅', 9, ZHE, 'middle')]
    s += [T(410, 118, '釅：酒醋味厚；一韵四户七字', 11, INK)]
    s += [T(410, 144, '脅：妨也；姭：好貌——妨与好，一户之外', 9, ZHE)]
    s += [T(410, 168, '㪁：厓下也；同户字阙「似瓶有耳」——崖下与瓶耳', 9, ZHE)]
    s += [T(410, 192, '亡劒切户：草木無蔓也——无蔓者，其长亦厚', 9, FADE)]
    s += [T(410, 216, '鱼欠·许欠·丘釅·亡劒：四切语皆收「欠」类韵尾', 9, FADE)]
    s += [T(410, 240, '味厚则滴不成线，此釅之形', 9, FADE)]
    s += concl(344, '釅者，非味之謂，乃味之厚而不散之謂也')
    s += seal()
    return s


def f176():
    """176 陷：地先凹，物乃入。"""
    s, _ = title_block('廣韻卷四　入地隤也')
    s += ['<path d="M132,196 L200,196 Q216,196 226,214 Q236,232 252,232 Q268,232 278,214 Q288,196 300,196 L336,196" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="252" cy="160" r="9" fill="none" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += ['<path d="M252,172 L252,204" stroke="%s" stroke-width="0.7" stroke-dasharray="4 4"/>' % FADE]
    s += ['<path d="M200,196 L216,220 L252,220 L278,214" stroke="%s" stroke-width="0.6" stroke-dasharray="3 4" fill="none"/>' % FADE]
    s += [T(252, 268, '臽：小坑　陷：入其中', 9, ZHE, 'middle')]
    s += [T(410, 112, '陷：入地隤也；臽：小坑——先有坑，才有陷', 10, INK)]
    s += [T(410, 138, '蘸：以物内水；淊：水没；揞：吳人云抛也', 9, ZHE)]
    s += [T(410, 162, '韽：下入聲，俗作韽；錎：車鐶；䐄：食肉不猒', 9, ZHE)]
    s += [T(410, 186, '站：俗言獨立，江岸上地名也，出括州記——驿站之站', 9, ZHE)]
    s += [T(410, 210, '歉：歉喙；䫡：䫡顑，靣長貌；顑：頗長靣也', 9, FADE)]
    s += [T(410, 234, '詀：被誑；儳：輕言；諵：尼䁠切', 9, FADE)]
    s += [T(410, 258, '一韵之骨曰「凹而后入」：坑、没、蘸、抛，皆向下去', 9, FADE)]
    s += concl(344, '陷者，非落之謂，乃地先凹而後物入之之謂也')
    s += seal()
    return s


def f177():
    """177 鑑：一镜照人，故能诫。"""
    s, _ = title_block('廣韻卷四　鏡也　誡也')
    s += ['<circle cx="216" cy="196" r="52" fill="none" stroke="%s" stroke-width="1.3"/>' % INK]
    s += ['<circle cx="216" cy="196" r="44" fill="none" stroke="%s" stroke-width="0.6"/>' % FADE]
    s += ['<circle cx="216" cy="196" r="8" fill="none" stroke="%s" stroke-width="1"/>' % ZHE]
    s += ['<path d="M216,204 L216,236" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M198,236 L234,236" stroke="%s" stroke-width="1.1"/>' % INK]
    for x1, y1, x2, y2 in [(272, 176, 300, 168), (272, 206, 300, 208), (250, 144, 262, 124)]:
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.7"/>' % (x1, y1, x2, y2, FADE)]
    s += [T(216, 274, '照見其形，乃可以誡', 9, ZHE, 'middle')]
    s += [T(410, 112, '鑑：鏡也、誡也、照也，亦作監；鑒：上同', 10, INK)]
    s += [T(410, 138, '監：領也，亦姓，風俗通云衛康叔為連屬之監，其後氏焉', 9, ZHE)]
    s += [T(410, 162, '懺：自陳悔也——照见则悔，悔则改', 9, ZHE)]
    s += [T(410, 186, '㽉：大瓮似盆，續漢書云盜伏於㽉下——藏人之器', 9, ZHE)]
    s += [T(410, 210, '鑱：鑱土；釤：大鎌；皆破土之器', 9, FADE)]
    s += [T(410, 234, '埿：深泥也；讒：譖也；闞：犬聲', 9, FADE)]
    s += [T(410, 258, '覱㒈：髙危貌；嚵：試人食；摲：投也', 9, FADE)]
    s += concl(344, '鑑者，非照之謂，乃照而能見其失之謂也')
    s += seal()
    return s


def f178():
    """178 梵：一柄剑，所以防检非常。"""
    s, _ = title_block('廣韻卷四　梵聲　卷四末韵')
    s += ['<path d="M212,120 L212,238" stroke="%s" stroke-width="3"/>' % INK]
    s += ['<path d="M212,120 L212,166" stroke="%s" stroke-width="0.7"/>' % ZHE]
    s += ['<path d="M190,238 L234,238" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M212,238 L212,268" stroke="%s" stroke-width="2.6"/>' % ZHE]
    s += ['<circle cx="212" cy="274" r="6" fill="none" stroke="%s" stroke-width="1"/>' % ZHE]
    s += ['<path d="M260,130 Q276,150 260,170 Q244,190 260,210" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += [T(212, 300, '劍者，檢也', 10, ZHE, 'middle')]
    s += [T(410, 112, '梵：梵聲；帆：船使風；颿：馬疾步也', 10, INK)]
    s += [T(410, 138, '汎：浮貌；泛：上同；汜：濫也；䒦：草浮水貌；姂：好貌', 9, ZHE)]
    s += [T(410, 162, '劒：釋名曰劒，檢也，所以防檢非常也', 9, ZHE)]
    s += [T(410, 186, '吳太皇帝有寶劒六：白虹、紫電、辟邪、流星、青冥、百里', 9, ZHE)]
    s += [T(410, 210, '孔周三劒：含光、承影、霄；周穆王錕鋙劒，切玉如泥', 9, FADE)]
    s += [T(410, 234, '龍泉、太阿、干將、鏌鋣、斷蛇、魚腸、純鋼、燕支…', 9, FADE)]
    s += [T(410, 258, '欠：欠伸，説文曰張口气悟也，今借為欠少字', 9, FADE)]
    s += [T(410, 282, '淹：没也，又繅絲一淹也；覎口：墟名在富春渚上', 9, FADE)]
    s += concl(344, '梵者，非聲之謂，乃聲之出於清淨者之謂也')
    s += seal()
    return s


def f179():
    """179 屋：一间屋，脊、坡、门、塾、阶。"""
    s, _ = title_block('廣韻卷五　屋第一　入聲開卷')
    # 屋脊与两坡
    s += ['<path d="M160,150 L250,104 L340,150" stroke="%s" stroke-width="2.4" fill="none"/>' % INK]
    s += ['<path d="M250,104 L250,150" stroke="%s" stroke-width="1"/>' % INK]
    # 墙体
    s += ['<path d="M176,150 L176,252 L324,252 L324,150" stroke="%s" stroke-width="1.6" fill="none"/>' % INK]
    # 门
    s += ['<path d="M230,252 L230,196 L270,196 L270,252" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M250,196 L250,252" stroke="%s" stroke-width="0.7" stroke-dasharray="4,4"/>' % FADE]
    # 门侧之塾
    s += ['<path d="M282,200 L282,252 L322,252" stroke="%s" stroke-width="0.8" stroke-dasharray="3,3" fill="none"/>' % ZHE]
    s += [T(302, 232, '塾', 10, ZHE, 'middle')]
    # 阶
    s += ['<path d="M226,262 L274,262 M220,270 L280,270" stroke="%s" stroke-width="1"/>' % INK]
    # 屋面瓦纹（随两坡收进，不越檐）
    for x0, x1, yy in ((196, 304, 132), (212, 288, 124), (227, 273, 116)):
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.5"/>' % (x0, yy, x1, yy, FADE)]
    s += [T(250, 292, '屋：舍也，具也，止也', 10, ZHE, 'middle')]
    s += [T(410, 100, '屋：舍也、具也、止也；剭：鄭玄注周禮云剭誅', 9, INK)]
    s += [T(410, 124, '獨：犬相得而鬬也，犬為獨；瀆：江河淮濟為四瀆', 9, ZHE)]
    s += [T(410, 148, '禄：俸也、善也、福也、錄也；麓：林屬於山曰麓', 9, ZHE)]
    s += [T(410, 172, '木，冒也，冒地而生；目，默也，默而內識也', 9, ZHE)]
    s += [T(410, 196, '伏：釋名曰伏者何，金氣伏藏之日，金畏火故三伏皆庚', 9, FADE)]
    s += [T(410, 220, '鞠：蹋鞠以革為之，今通謂之毬子', 9, FADE)]
    s += [T(410, 244, '宿：止也；左傳一宿為舍，再宿為信', 9, FADE)]
    s += [T(410, 268, '竹：冬生草，象葉下垂；塾：門側堂', 9, FADE)]
    s += concl(344, '屋者，非室之謂，乃所止而覆焉者之謂也')
    s += seal()
    return s


def f180():
    """180 沃：三畦田与一道水，旁一小梏。"""
    s, _ = title_block('廣韻卷五　沃第二　與燭同用')
    # 三畦
    for x in (150, 216, 282):
        s += [R(x, 168, 60, 72, 1.2, INK)]
        for k in (1, 2):
            s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.5"/>' % (x + 4, 168 + k * 24, x + 56, 168 + k * 24, FADE)]
    # 水自上来，入畦
    s += ['<path d="M120,120 C150,124 190,132 196,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M196,168 L196,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += ['<path d="M212,120 C240,128 268,140 276,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M276,168 L276,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += [T(158, 132, '水', 9, ZHE)]
    s += [T(190, 256, '沃：灌也', 10, ZHE, 'middle')]
    # 小梏：两环一杠（手械）
    s += ['<circle cx="196" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="214" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<path d="M202,290 L208,290" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [T(236, 292, '梏，紂所作也', 9, INK)]
    s += [T(410, 100, '沃：灌也，説文作沃之正體；鋈：白金', 9, INK)]
    s += [T(410, 124, '毒：痛也、害也、苦也、憎也、厚也；害人之草，往往而生', 9, ZHE)]
    s += [T(410, 148, '酷：虐也，説文酒味厚也；嚳：帝嚳高辛氏，急告之甚也', 9, ZHE)]
    s += [T(410, 172, '篤：説文曰馬行頓遲；竺：厚也；督：率也、正也、勸也、察也', 9, ZHE)]
    s += [T(410, 196, '梏：手械，紂所作也；牿：牛馬牢也', 9, FADE)]
    s += [T(410, 220, '告：告上曰告，發下曰誥；郜：國名', 9, FADE)]
    s += [T(410, 244, '褥：小兒衣；耨：釋典云阿耨；傉：庫傉官氏', 9, FADE)]
    s += [T(410, 268, '鵠：鳥名；㿥：鳥白也；翯：鳥肥澤；隺：高也', 9, FADE)]
    s += concl(344, '沃者，非灌之謂，乃灌之而使肥厚之謂也')
    s += seal()
    return s


def f181():
    """181 燭：一支烛，焰外三弧；旁一玉璧、一点铜屑。"""
    s, _ = title_block('廣韻卷五　燭第三　與沃同用')
    # 铜盘座
    s += ['<path d="M206,250 L294,250 L286,264 L214,264 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    # 柱
    s += ['<path d="M250,250 L250,206" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M236,206 L264,206 L264,198 L236,198 Z" stroke="%s" stroke-width="1"/>' % ZHE]
    # 焰
    s += ['<path d="M250,198 C238,182 244,166 250,158 C256,166 262,182 250,198 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    # 光：八道放射短线（自焰心向外）
    for k, (dx, dy) in enumerate(((1, -1), (-1, -1), (1, 1), (-1, 1), (0, -1), (0, 1), (1, 0), (-1, 0))):
        d = ((dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / d, dy / d
        x0, y0 = 250 + ux * 30, 172 + uy * 30
        x1, y1 = 250 + ux * 44, 172 + uy * 44
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (x0, y0, x1, y1, FADE)]
    s += [T(250, 288, '燭：燈燭也', 10, ZHE, 'middle')]
    # 玉璧（中孔）
    s += ['<circle cx="150" cy="212" r="16" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<circle cx="150" cy="212" r="5" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(150, 250, '玉', 9, INK, 'middle')]
    # 铜屑一点
    s += [DOT(330, 236, 2)]
    s += [T(346, 240, '鋊', 9, FADE)]
    s += [T(410, 100, '燭：燈燭也；屬：付也、足也、會也；矚：視也；囑：託也', 9, INK)]
    s += [T(410, 124, '玉：燥不輕、濕不重，君子寶之；烈火燒之不熱者，真玉也', 9, ZHE)]
    s += [T(410, 148, '獄：从㹜从言，二犬所以守也，臯陶所造', 9, ZHE)]
    s += [T(410, 172, '蜀：説文葵中蟲也；蠶與蜀相類，而愛憎異', 9, ZHE)]
    s += [T(410, 196, '輂：禹所乘直轅車；拲：兩手共梏', 9, FADE)]
    s += [T(410, 220, '谷：水注谿曰谷，泉出通川為谷', 9, FADE)]
    s += [T(410, 244, '鋊：銅屑，漢書曰磨錢取鋊；束：縛也，晉有束晳', 9, FADE)]
    s += [T(410, 268, '俗：説文習也；蓐：陳草復生；䪁：絡牛頭', 9, FADE)]
    s += concl(344, '燭者，非火之謂，乃以火照人之所不見者之謂也')
    s += seal()
    return s


def f182():
    """182 覺：一只睁开的眼，下土一墣，左二玉相合为珏。"""
    s, _ = title_block('廣韻卷五　覺第四　獨用')
    # 眼形
    s += ['<path d="M168,176 C196,148 236,148 264,176 C236,204 196,204 168,176 Z" stroke="%s" stroke-width="1.8" fill="none"/>' % INK]
    s += ['<circle cx="216" cy="176" r="11" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [DOT(216, 176, 3)]
    # 上下睫
    s += ['<path d="M170,172 C196,144 236,144 262,172" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M170,180 C196,208 236,208 262,180" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    # 三方射光
    for dx, dy in ((-1, -1.6), (0, -2.0), (1, -1.6)):
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (216 + dx * 22, 176 + dy * 12, 216 + dx * 32, 176 + dy * 18, FADE)]
    s += [T(216, 240, '覺：寤也，明也', 10, ZHE, 'middle')]
    # 一墣之土
    s += ['<path d="M176,278 L196,266 L236,266 L256,278" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(216, 292, '墣', 9, INK, 'middle')]
    # 二玉相合为珏
    s += ['<circle cx="318" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="342" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(330, 292, '珏', 9, ZHE, 'middle')]
    s += [T(410, 100, '覺：曉也、大也、明也、寤也、知也', 9, INK)]
    s += [T(410, 124, '角：獸角也，又角抵戲，亦大角軍器；徐廣曰角出羌胡，以驚中國之馬', 9, ZHE)]
    s += [T(410, 148, '學：説文與斆同，覺悟也；斆今音效', 9, ZHE)]
    s += [T(410, 172, '鷽：山鵲，赤喙長尾，知來而不知往', 9, ZHE)]
    s += [T(410, 196, '朔：月一日，又幽朔也；命和叔宅朔方', 9, FADE)]
    s += [T(410, 220, '墣：塊也；淮南子曰水勝土也，非以一墣塞江', 9, FADE)]
    s += [T(410, 244, '珏：二玉相合為一珏；梏：直也；剭：刑也', 9, FADE)]
    s += [T(410, 268, '雹：説文曰雨冰也；汋：井一有水一無水為瀱汋', 9, FADE)]
    s += concl(344, '覺者，非知之謂，乃自寐而寤之謂也')
    s += seal()
    return s


def f183():
    """183 質：一券剖为二（长曰劕短曰劑），下桎一双环，右一小室。"""
    s, _ = title_block('廣韻卷五　質第五　術櫛通用')
    # 左半券（长）
    s += ['<path d="M148,146 L228,146 L228,232 L148,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M148,168 L164,168 M148,190 L164,190 M148,212 L164,212" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(188, 254, '劕', 9, ZHE, 'middle')]
    # 右半券（短）
    s += ['<path d="M244,164 L300,164 L300,232 L244,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M244,186 L260,186 M244,208 L260,208" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(272, 254, '劑', 9, ZHE, 'middle')]
    s += [T(224, 126, '長曰劕　短曰劑', 9, FADE, 'middle')]
    # 桎：二环相贯
    s += ['<circle cx="188" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="204" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(226, 292, '桎，在足', 9, INK)]
    # 小室
    s += ['<path d="M296,240 L336,218 L376,240" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M304,240 L304,284 L368,284 L368,240" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M328,284 L328,262" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(336, 302, '室，實也', 9, ZHE, 'middle')]
    s += [T(410, 100, '質：朴也、主也、信也、平也、謹也、正也', 9, INK)]
    s += [T(410, 124, '劕：劕劑，劵也；長曰劕，短曰劑，禮作質劑', 9, ZHE)]
    s += [T(410, 148, '桎：桎梏，在足曰桎；櫍：椹，行刑用斧櫍', 9, ZHE)]
    s += [T(410, 172, '日：説文實也，太陽精不虧；實：滿也，誠也', 9, ZHE)]
    s += [T(410, 196, '室：釋名云室，實也，人物實滿其中', 9, ZHE)]
    s += [T(410, 220, '筆：秦蒙恬所造；爾雅云不律謂之筆', 9, FADE)]
    s += [T(410, 244, '嫉：楚詞注云害賢曰嫉，害色曰妬', 9, FADE)]
    s += [T(410, 268, '蹕：出稱警，入言䟆，止行人；韠：其頸五寸', 9, FADE)]
    s += concl(344, '質者，非樸之謂，乃有物以為信之謂也')
    s += seal()
    return s


def f184():
    """184 術：一片邑（两列庐舍，中一道直贯），右一枝笔、一支律管。"""
    s, _ = title_block('廣韻卷五　術第六　與質通')
    # 邑：左右两列庐舍
    for yy in (140, 172, 204):
        s += [R(150, yy, 34, 22, 1.0, INK)]
        s += [R(216, yy, 34, 22, 1.0, INK)]
    # 邑中道
    s += ['<path d="M196,132 L196,246" stroke="%s" stroke-width="2"/>' % ZHE]
    s += ['<path d="M196,246 L200,254 M196,246 L192,254" stroke="%s" stroke-width="0.8"/>' % ZHE]
    s += [T(196, 268, '術：邑中道也', 10, ZHE, 'middle')]
    # 笔（聿）
    s += ['<path d="M268,140 L268,208" stroke="%s" stroke-width="2.4"/>' % INK]
    s += ['<path d="M268,208 L268,224" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M264,224 L272,224 L270,236 L266,236 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(268, 252, '聿', 9, INK, 'middle')]
    # 律管六孔（竹管轮廓＋六孔）
    s += [R(310, 178, 14, 62, 1.2, FADE)]
    for k in range(6):
        s += ['<circle cx="317" cy="%d" r="2.2" fill="none" stroke="%s" stroke-width="0.8"/>' % (188 + k * 9, INK)]
    s += [T(317, 256, '律', 9, INK, 'middle')]
    s += [T(410, 100, '術：技術；説文邑中道也，又姓', 9, INK)]
    s += [T(410, 124, '述：著述也，説文循也；秫：穀名', 9, ZHE)]
    s += [T(410, 148, '聿：説文曰所以書也；楚謂之聿，吳謂之不律，秦謂之筆', 9, ZHE)]
    s += [T(410, 172, '律：律吕，又律法也；膟：腸間脂，血祭肉也', 9, ZHE)]
    s += [T(410, 196, '戌：爾雅太歲在戌曰閹茂，又滅也；恤：憂也', 9, FADE)]
    s += [T(410, 220, '黜：貶下也，亦作絀；怵：怵惕；㤕：憂心', 9, FADE)]
    s += [T(410, 244, '潏：小沚曰坻，人所為潏，謂人力所作', 9, FADE)]
    s += [T(410, 268, '焌：火燒，亦火滅也；出：進也、見也、遠也', 9, FADE)]
    s += concl(344, '術者，非技之謂，乃邑中之道、人之所以由之者也')
    s += seal()
    return s


def f185():
    """185 櫛：一柄梳十六齿，右一瑟五弦，下一点碧玉。"""
    s, _ = title_block('廣韻卷五　櫛第七　與質通')
    # 梳：横背＋竖齿
    s += ['<path d="M112,164 L192,164" stroke="%s" stroke-width="5"/>' % INK]
    for k in range(16):
        s += [L(116 + k * 5, 164, 116 + k * 5, 196, 0.9, INK)]
    s += [T(152, 236, '櫛：梳也', 10, ZHE, 'middle')]
    # 瑟：身＋五弦
    s += [R(242, 140, 70, 62, 1.4, INK)]
    for k in range(5):
        s += [L(248, 146 + k * 12, 306, 146 + k * 12, 0.8, ZHE)]
    s += [T(277, 236, '瑟：庖犧作', 10, ZHE, 'middle')]
    # 碧玉
    s += ['<path d="M368,160 L390,178 L368,196 L346,178 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M348,178 L388,178 M368,162 L368,194" stroke="%s" stroke-width="0.7"/>' % ZHE]
    s += [T(368, 236, '璱：其色碧', 10, ZHE, 'middle')]
    s += [T(410, 100, '櫛：梳也；楖：上同', 9, INK)]
    s += [T(410, 124, '瀄：瀄汨，水聲；䄶：禾重生', 9, ZHE)]
    s += [T(410, 148, '瑟：樂器；世本庖犧作瑟', 9, ZHE)]
    s += [T(410, 172, '璱：玉鮮絜皃，其色碧也', 9, ZHE)]
    s += [T(410, 196, '蝨：蟣蝨，俗作虱；飋䫻，風也', 9, FADE)]
    s += [T(410, 220, '蟋：蟋蟀，又音悉；擳：挃擳', 9, FADE)]
    s += [T(410, 244, '崱瑟切戶一字，訓齒聲', 9, FADE)]
    s += concl(344, '櫛者，非器之謂，乃以齒相比、使亂者就理之謂也')
    s += seal()
    return s


def f186():
    """186 物：杂帛旗、牵牛、木丛。"""
    s, _ = title_block('廣韻卷五　物第八　獨用')
    # 旗：杆＋三色幅
    s += ['<path d="M150,120 L150,232" stroke="%s" stroke-width="2.2"/>' % INK]
    s += ['<path d="M150,124 L150,158 L206,158 L206,124 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M150,158 L150,192 L206,192 L206,158 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += ['<path d="M150,192 L150,226 L206,226 L206,192 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(178, 246, '物：雜帛為物', 9, ZHE, 'middle')]
    # 牛（侧视：身、头、角、四足）
    s += ['<path d="M252,202 A12,9 0 1,0 252,220 A12,9 0 1,0 252,202 Z" stroke="%s" stroke-width="0" fill="none"/>' % INK]
    s += [R(242, 200, 34, 18, 1.2, INK)]
    s += [R(234, 198, 10, 12, 1.2, INK)]
    s += ['<path d="M236,198 L230,188 M240,198 L244,186" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M246,218 L246,234 M256,218 L256,234 M266,218 L266,234 M274,216 L274,232" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(256, 252, '天地之數起於牽牛', 9, INK, 'middle')]
    # 木丛（鬱）
    s += ['<path d="M330,232 L330,196 M330,210 L318,198 M330,210 L342,198" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M330,196 L322,180 M330,196 L338,180 M330,196 L330,176" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += [T(330, 252, '鬱：木叢生者', 9, ZHE, 'middle')]
    s += [T(410, 100, '物：萬物也，又旗名；周禮雜帛為物', 9, INK)]
    s += [T(410, 124, '説文：牛為大物，天地之數起於牽牛', 9, ZHE)]
    s += [T(410, 148, '勿：州里所建旗也，故遽稱勿勿', 9, ZHE)]
    s += [T(410, 172, '弗：説文撟也；巿：天子朱巿，諸侯赤巿', 9, ZHE)]
    s += [T(410, 196, '鬱：香草，又氣也、長也、幽也、滯也', 9, FADE)]
    s += [T(410, 220, '厥：夏曰獯鬻，殷曰鬼方，周曰獫狁，漢曰匈奴', 9, FADE)]
    s += [T(410, 244, '佛：漢明帝夢神人，身有日光，飛在殿前', 9, FADE)]
    s += concl(344, '物者，非器之謂，乃以色別之旗、以牛計之數者也')
    s += seal()
    return s


def f187():
    """187 迄：径到门（至），门下干涸河床，右一香草。"""
    s, _ = title_block('廣韻卷五　迄第九　獨用')
    # 径（几条短横线往门）
    for k in range(4):
        s += [L(120 + k * 22, 232, 130 + k * 22, 232, 1.2, FADE)]
    # 门（至）
    s += ['<path d="M228,140 L228,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M228,140 L286,140 L286,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M240,160 L274,160 L274,232" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += [T(257, 250, '迄：至也', 10, ZHE, 'middle')]
    # 干涸河床
    s += ['<path d="M120,276 L300,276 L300,292 L120,292 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M140,284 L170,282 M200,286 L232,283 M256,285 L284,283" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(300, 268, '汔：水涸盡', 9, INK, 'end')]
    # 香草
    s += ['<path d="M346,250 L346,206 M346,222 L336,212 M346,222 L356,212 M346,206 L346,194" stroke="%s" stroke-width="1.3"/>' % ZHE]
    s += [T(346, 268, '䒗：藒車，香草', 9, ZHE, 'middle')]
    s += [T(410, 100, '迄：爾雅云，至也；汔：水涸盡', 9, INK)]
    s += [T(410, 124, '訖：止也；吃：語難；扢：摩也', 9, ZHE)]
    s += [T(410, 148, '釳：乘輿馬上插翟尾曰防釳，廣三寸', 9, ZHE)]
    s += [T(410, 172, '肸：肸蠁；忔：喜也；䛥：語瞋聲', 9, ZHE)]
    s += [T(410, 196, '疙：癡皃；屹：屹崪，山皃；圪：高土', 9, FADE)]
    s += [T(410, 220, '乞：說文本作气，通為乞取之乞', 9, FADE)]
    s += [T(410, 244, '契：契丹夷名，出字林', 9, FADE)]
    s += concl(344, '迄者，非行之所止，乃至之謂也')
    s += seal()
    return s


def f188():
    """188 月：月、阙（中空为道）、尺。"""
    s, _ = title_block('廣韻卷五　月第十　與沒同用')
    # 月（弦月）
    s += ['<path d="M150,138 A34,34 0 1,0 150,206 A26,26 0 1,1 150,138 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(150, 232, '水精為月', 9, ZHE, 'middle')]
    # 阙：两柱中空
    s += ['<path d="M226,140 L226,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M300,140 L300,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M226,140 L300,140" stroke="%s" stroke-width="1.2" fill="none"/>' % FADE]
    s += [T(263, 248, '闕：中央闕然為道', 9, ZHE, 'middle')]
    # 尺（竖置）
    s += [R(336, 150, 12, 76, 1.2, INK)]
    for k in range(7):
        s += [L(336, 158 + k * 10, 326, 158 + k * 10, 0.9, INK)]
    s += [T(342, 240, '月者，尺也', 9, ZHE, 'middle')]
    s += [T(410, 100, '月：范子計然云月者尺也，尺者紀度而成數', 9, INK)]
    s += [T(410, 124, '刖：斷足刑也；抈：折也；軏：車轅端曲木', 9, ZHE)]
    s += [T(410, 148, '伐：征也，斬木也，自矜曰伐；閥閱自序', 9, ZHE)]
    s += [T(410, 172, '罰：网言為詈，刀詈為罰，罚之言网陷于害', 9, ZHE)]
    s += [T(410, 196, '越：説文度也，亦吳越；戉：大斧，又作鉞', 9, FADE)]
    s += [T(410, 220, '蟨：為蛩蛩取食，蛩蛩負之而走', 9, FADE)]
    s += [T(410, 244, '碣：碣石海中山名，今為碑碣字，李斯造', 9, FADE)]
    s += concl(344, '月者，尺也、紀度而成數者也')
    s += seal()
    return s


def f189():
    """189 沒：石沉水、笏板、穴口。"""
    s, _ = title_block('廣韻卷五　沒第十一　與月同用')
    # 水线与沉石
    s += ['<path d="M110,168 L206,168" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += ['<path d="M116,180 L200,180 M126,192 L190,192" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M148,186 L164,186 L170,198 L148,206 L138,196 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(158, 232, '沒：沈也', 9, ZHE, 'middle')]
    # 笏板（窄长条）
    s += [R(226, 138, 26, 86, 1.4, INK)]
    s += ['<path d="M231,152 L247,152 M231,166 L247,166 M231,212 L247,212" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(241, 240, '笏：手板', 9, ZHE, 'middle')]
    # 穴口
    s += ['<path d="M290,152 L368,152" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += ['<path d="M300,152 A26,15 0 0,0 352,152" stroke="%s" stroke-width="1.6" fill="none"/>' % INK]
    s += ['<path d="M306,152 L306,161 M316,152 L316,163 M336,152 L336,163 M346,152 L346,161" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += [T(326, 240, '突：犬从穴中暫出', 9, ZHE, 'middle')]
    s += [T(410, 100, '沒：沈也；殁：死也，説文終也', 9, INK)]
    s += [T(410, 124, '骨：説文肉之覈也；滑：滑稽，謂俳諧也', 9, ZHE)]
    s += [T(410, 148, '勃：卒也，又姓；浡：浡然興作', 9, ZHE)]
    s += [T(410, 172, '突：犬从穴中暫出也，一曰滑也', 9, ZHE)]
    s += [T(410, 196, '鼵：鳥鼠同穴，其鳥曰䳜，其鼠曰鼵', 9, FADE)]
    s += [T(410, 220, '忽：十蠶為一忽，十忽為一絲', 9, FADE)]
    s += [T(410, 244, '紇：絲下也，又孔子父名', 9, FADE)]
    s += concl(344, '沒者，非死之謂，乃沉而入焉之謂也')
    s += seal()
    return s


def f190():
    """190 曷：葛藤、短褐、鶡鸟。"""
    s, _ = title_block('廣韻卷五　曷第十二　與末同用')
    # 葛：藤蔓缠木
    s += ['<path d="M136,232 L136,150" stroke="%s" stroke-width="3" fill="none"/>' % FADE]
    s += ['<path d="M136,180 C160,168 166,200 188,188" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M136,206 C158,196 164,224 184,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M160,172 L156,164 M166,190 L172,182 M158,214 L152,206 M170,222 L176,232" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(160, 246, '葛：葛藟', 9, ZHE, 'middle')]
    # 短褐
    s += ['<path d="M232,166 L232,232 L276,232 L276,166 L262,158 L246,158 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M246,158 L254,174 L262,158" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M232,166 L222,190 M276,166 L286,190" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(254, 246, '褐：編枲為衣', 9, ZHE, 'middle')]
    # 鶡
    s += ['<path d="M320,200 C320,182 348,180 352,196 C355,210 338,220 322,216 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="356" cy="186" r="7" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M363,184 L372,182" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M353,179 L350,172" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M342,216 L342,230 M350,216 L350,230" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(341, 246, '鶡：鬬至死', 9, ZHE, 'middle')]
    s += [T(410, 100, '曷：何也；褐：説文編枲襪也，一曰短衣', 9, INK)]
    s += [T(410, 124, '蝎：蝤蠐蝎，又曰蝎桑蟲；毼：毛布', 9, ZHE)]
    s += [T(410, 148, '鶡：鳥似雞，鬬至死；骱：骨堅', 9, ZHE)]
    s += [T(410, 172, '妲：妲己，紂妃；狚：似狼而赤，出山海經', 9, ZHE)]
    s += [T(410, 196, '遏：遮也、絶也、止也；閼：止也，塞也', 9, FADE)]
    s += [T(410, 220, '歺：説文骨之殘也，凡从歺者今亦作歹', 9, FADE)]
    s += [T(410, 244, '薩：菩，普也；薩，濟也，能普濟衆生', 9, FADE)]
    s += concl(344, '曷者何也；葛可績而為布、編而為褐')
    s += seal()
    return s


def f191():
    """191 末：木上（梢）、撮（一把黍）、无云之日（旱魃）。"""
    s, _ = title_block('廣韻卷五　末第十三　與曷同用')
    # 木：干与梢
    s += ['<path d="M150,240 L150,150" stroke="%s" stroke-width="3" fill="none"/>' % INK]
    s += ['<path d="M150,196 L134,178 M150,196 L166,178" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M150,150 L142,138 M150,150 L158,138 M150,150 L150,132" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += [T(150, 258, '末：木上也', 9, ZHE, 'middle')]
    # 撮：一把黍
    s += ['<path d="M228,214 C236,190 252,190 260,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M228,214 L260,214" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE]
    for k in range(6):
        s += ['<circle cx="%d" cy="%d" r="1.4" stroke="%s" stroke-width="0.7" fill="none"/>' % (236 + (k % 3) * 7, 204 - (k // 3) * 6, INK)]
    s += [T(245, 258, '撮：四圭為撮', 9, ZHE, 'middle')]
    # 日（无云）
    s += ['<circle cx="320" cy="196" r="24" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    for k in range(8):
        pass
    s += ['<path d="M320,164 L320,156 M320,228 L320,236 M288,196 L280,196 M352,196 L360,196" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(320, 258, '魃：所居天不雨', 9, ZHE, 'middle')]
    s += [T(410, 100, '末：木上也，無也，弱也，遠也，端也', 9, INK)]
    s += [T(410, 124, '撥：理也，絶也，除也；鉢：亦作盋，食器', 9, ZHE)]
    s += [T(410, 148, '括：檢也，結也，至也；闊：廣也，遠也，疏也', 9, ZHE)]
    s += [T(410, 172, '奪：左傳曰一與一奪；敓：强取，古奪字', 9, ZHE)]
    s += [T(410, 196, '撮：六十四黍為圭，四圭為撮；襊：緇布冠', 9, FADE)]
    s += [T(410, 220, '妭：秃無髮，所居之處天不雨；魃：旱魃', 9, FADE)]
    s += [T(410, 244, '胈：夏禹治水，腓無胈，脛無毛', 9, FADE)]
    s += concl(344, '末者木之上也；撮者六十四黍為圭、四圭為撮')
    s += seal()
    return s


def f192():
    """192 黠：编札、井穴、豽（似狸无前足）。"""
    s, _ = title_block('廣韻卷五　黠第十四　與鎋同用')
    # 编札：数枚竖简以二绳相编
    for k in range(6):
        s += [L(126 + k * 10, 140, 126 + k * 10, 210, 1.2, INK)]
    s += [L(122, 160, 178, 160, 0.9, ZHE)]
    s += [L(122, 192, 178, 192, 0.9, ZHE)]
    s += [T(150, 232, '札：編之如櫛', 9, ZHE, 'middle')]
    # 井穴（地面开口，内有深度线）
    s += [L(200, 190, 258, 190, 1.0, FADE)]
    s += [R(212, 158, 34, 32, 1.4, INK)]
    s += [L(216, 164, 216, 184, 0.7, FADE), L(228, 162, 228, 186, 0.7, FADE), L(240, 164, 240, 184, 0.7, FADE)]
    s += [T(228, 232, '窡：穴中見', 9, ZHE, 'middle')]
    # 豽：小兽
    s += ['<path d="M292,200 C300,194 312,194 314,204 C316,214 300,218 292,210 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="294" cy="195" r="5.5" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M291,192 L287,187 M297,192 L301,187" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M302,216 L302,228 M310,216 L310,228" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(304, 236, '豽：善捕鼠', 9, ZHE, 'middle')]
    s += [T(410, 100, '黠：黠慧也，又堅黑也', 9, INK)]
    s += [T(410, 124, '札：釋名云札，櫛也，編之如櫛齒相比也', 9, ZHE)]
    s += [T(410, 148, '拔：拔擢，又盡也；劼：用力，又固也、慎也', 9, ZHE)]
    s += [T(410, 172, '滑：利也；猾：狡猾，書傳云猾，亂也', 9, ZHE)]
    s += [T(410, 196, '察：説文察，覆也；詧：言微親詧也', 9, FADE)]
    s += [T(410, 220, '劀：刮去惡瘡肉也，周禮劀殺之齊', 9, FADE)]
    s += [T(410, 244, '豽：似狸，蒼黑，無前足，善捕鼠', 9, FADE)]
    s += concl(344, '黠者慧而堅黑；札者編之如櫛、齒齒相比')
    s += seal()
    return s


def f193():
    """193 鎋：轴端销、缺口器、鵽鸟。"""
    s, _ = title_block('廣韻卷五　鎋第十五　與黠同用')
    # 轴与毂、端销
    s += [L(118, 174, 186, 174, 2.0, INK)]              # 轴
    s += [R(140, 146, 26, 56, 1.2, FADE)]                # 毂
    s += ['<path d="M170,160 L182,160 L182,188 L170,188 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += [T(176, 236, '鎋：車軸頭鐵', 9, ZHE, 'middle')]
    # 缺口器（齾）：碗口崩缺
    s += ['<path d="M210,184 L220,184 L226,194 L232,184 L242,184 C242,202 234,208 226,208 C218,208 210,202 210,184" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(228, 236, '齾：器缺', 9, ZHE, 'middle')]
    # 鵽：似鸽而圆，鼠脚无后指
    s += ['<path d="M284,198 C286,186 306,183 311,195 C314,206 296,210 285,203 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="306" cy="188" r="6" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M312,188 L319,190" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M296,209 L296,222 M304,209 L304,222" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(300, 240, '鵽：鼠脚無後指', 9, ZHE, 'middle')]
    s += [T(410, 100, '屋：舍也、具也、止也；剭：鄭玄注周禮云剭誅', 9, INK)]
    s += [T(410, 124, '獨：犬相得而鬬也，犬為獨；瀆：江河淮濟為四瀆', 9, ZHE)]
    s += [T(410, 148, '禄：俸也、善也、福也、錄也；麓：林屬於山曰麓', 9, ZHE)]
    s += [T(410, 172, '木，冒也，冒地而生；目，默也，默而內識也', 9, ZHE)]
    s += [T(410, 196, '伏：釋名曰伏者何，金氣伏藏之日，金畏火故三伏皆庚', 9, FADE)]
    s += [T(410, 220, '鞠：蹋鞠以革為之，今通謂之毬子', 9, FADE)]
    s += [T(410, 244, '宿：止也；左傳一宿為舍，再宿為信', 9, FADE)]
    s += [T(410, 268, '竹：冬生草，象葉下垂；塾：門側堂', 9, FADE)]
    s += concl(344, '屋者，非室之謂，乃所止而覆焉者之謂也')
    s += seal()
    return s


def f180():
    """180 沃：三畦田与一道水，旁一小梏。"""
    s, _ = title_block('廣韻卷五　沃第二　與燭同用')
    # 三畦
    for x in (150, 216, 282):
        s += [R(x, 168, 60, 72, 1.2, INK)]
        for k in (1, 2):
            s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.5"/>' % (x + 4, 168 + k * 24, x + 56, 168 + k * 24, FADE)]
    # 水自上来，入畦
    s += ['<path d="M120,120 C150,124 190,132 196,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M196,168 L196,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += ['<path d="M212,120 C240,128 268,140 276,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M276,168 L276,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += [T(158, 132, '水', 9, ZHE)]
    s += [T(190, 256, '沃：灌也', 10, ZHE, 'middle')]
    # 小梏：两环一杠（手械）
    s += ['<circle cx="196" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="214" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<path d="M202,290 L208,290" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [T(236, 292, '梏，紂所作也', 9, INK)]
    s += [T(410, 100, '沃：灌也，説文作沃之正體；鋈：白金', 9, INK)]
    s += [T(410, 124, '毒：痛也、害也、苦也、憎也、厚也；害人之草，往往而生', 9, ZHE)]
    s += [T(410, 148, '酷：虐也，説文酒味厚也；嚳：帝嚳高辛氏，急告之甚也', 9, ZHE)]
    s += [T(410, 172, '篤：説文曰馬行頓遲；竺：厚也；督：率也、正也、勸也、察也', 9, ZHE)]
    s += [T(410, 196, '梏：手械，紂所作也；牿：牛馬牢也', 9, FADE)]
    s += [T(410, 220, '告：告上曰告，發下曰誥；郜：國名', 9, FADE)]
    s += [T(410, 244, '褥：小兒衣；耨：釋典云阿耨；傉：庫傉官氏', 9, FADE)]
    s += [T(410, 268, '鵠：鳥名；㿥：鳥白也；翯：鳥肥澤；隺：高也', 9, FADE)]
    s += concl(344, '沃者，非灌之謂，乃灌之而使肥厚之謂也')
    s += seal()
    return s


def f181():
    """181 燭：一支烛，焰外三弧；旁一玉璧、一点铜屑。"""
    s, _ = title_block('廣韻卷五　燭第三　與沃同用')
    # 铜盘座
    s += ['<path d="M206,250 L294,250 L286,264 L214,264 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    # 柱
    s += ['<path d="M250,250 L250,206" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M236,206 L264,206 L264,198 L236,198 Z" stroke="%s" stroke-width="1"/>' % ZHE]
    # 焰
    s += ['<path d="M250,198 C238,182 244,166 250,158 C256,166 262,182 250,198 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    # 光：八道放射短线（自焰心向外）
    for k, (dx, dy) in enumerate(((1, -1), (-1, -1), (1, 1), (-1, 1), (0, -1), (0, 1), (1, 0), (-1, 0))):
        d = ((dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / d, dy / d
        x0, y0 = 250 + ux * 30, 172 + uy * 30
        x1, y1 = 250 + ux * 44, 172 + uy * 44
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (x0, y0, x1, y1, FADE)]
    s += [T(250, 288, '燭：燈燭也', 10, ZHE, 'middle')]
    # 玉璧（中孔）
    s += ['<circle cx="150" cy="212" r="16" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<circle cx="150" cy="212" r="5" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(150, 250, '玉', 9, INK, 'middle')]
    # 铜屑一点
    s += [DOT(330, 236, 2)]
    s += [T(346, 240, '鋊', 9, FADE)]
    s += [T(410, 100, '燭：燈燭也；屬：付也、足也、會也；矚：視也；囑：託也', 9, INK)]
    s += [T(410, 124, '玉：燥不輕、濕不重，君子寶之；烈火燒之不熱者，真玉也', 9, ZHE)]
    s += [T(410, 148, '獄：从㹜从言，二犬所以守也，臯陶所造', 9, ZHE)]
    s += [T(410, 172, '蜀：説文葵中蟲也；蠶與蜀相類，而愛憎異', 9, ZHE)]
    s += [T(410, 196, '輂：禹所乘直轅車；拲：兩手共梏', 9, FADE)]
    s += [T(410, 220, '谷：水注谿曰谷，泉出通川為谷', 9, FADE)]
    s += [T(410, 244, '鋊：銅屑，漢書曰磨錢取鋊；束：縛也，晉有束晳', 9, FADE)]
    s += [T(410, 268, '俗：説文習也；蓐：陳草復生；䪁：絡牛頭', 9, FADE)]
    s += concl(344, '燭者，非火之謂，乃以火照人之所不見者之謂也')
    s += seal()
    return s


def f182():
    """182 覺：一只睁开的眼，下土一墣，左二玉相合为珏。"""
    s, _ = title_block('廣韻卷五　覺第四　獨用')
    # 眼形
    s += ['<path d="M168,176 C196,148 236,148 264,176 C236,204 196,204 168,176 Z" stroke="%s" stroke-width="1.8" fill="none"/>' % INK]
    s += ['<circle cx="216" cy="176" r="11" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [DOT(216, 176, 3)]
    # 上下睫
    s += ['<path d="M170,172 C196,144 236,144 262,172" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M170,180 C196,208 236,208 262,180" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    # 三方射光
    for dx, dy in ((-1, -1.6), (0, -2.0), (1, -1.6)):
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (216 + dx * 22, 176 + dy * 12, 216 + dx * 32, 176 + dy * 18, FADE)]
    s += [T(216, 240, '覺：寤也，明也', 10, ZHE, 'middle')]
    # 一墣之土
    s += ['<path d="M176,278 L196,266 L236,266 L256,278" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(216, 292, '墣', 9, INK, 'middle')]
    # 二玉相合为珏
    s += ['<circle cx="318" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="342" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(330, 292, '珏', 9, ZHE, 'middle')]
    s += [T(410, 100, '覺：曉也、大也、明也、寤也、知也', 9, INK)]
    s += [T(410, 124, '角：獸角也，又角抵戲，亦大角軍器；徐廣曰角出羌胡，以驚中國之馬', 9, ZHE)]
    s += [T(410, 148, '學：説文與斆同，覺悟也；斆今音效', 9, ZHE)]
    s += [T(410, 172, '鷽：山鵲，赤喙長尾，知來而不知往', 9, ZHE)]
    s += [T(410, 196, '朔：月一日，又幽朔也；命和叔宅朔方', 9, FADE)]
    s += [T(410, 220, '墣：塊也；淮南子曰水勝土也，非以一墣塞江', 9, FADE)]
    s += [T(410, 244, '珏：二玉相合為一珏；梏：直也；剭：刑也', 9, FADE)]
    s += [T(410, 268, '雹：説文曰雨冰也；汋：井一有水一無水為瀱汋', 9, FADE)]
    s += concl(344, '覺者，非知之謂，乃自寐而寤之謂也')
    s += seal()
    return s


def f183():
    """183 質：一券剖为二（长曰劕短曰劑），下桎一双环，右一小室。"""
    s, _ = title_block('廣韻卷五　質第五　術櫛通用')
    # 左半券（长）
    s += ['<path d="M148,146 L228,146 L228,232 L148,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M148,168 L164,168 M148,190 L164,190 M148,212 L164,212" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(188, 254, '劕', 9, ZHE, 'middle')]
    # 右半券（短）
    s += ['<path d="M244,164 L300,164 L300,232 L244,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M244,186 L260,186 M244,208 L260,208" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(272, 254, '劑', 9, ZHE, 'middle')]
    s += [T(224, 126, '長曰劕　短曰劑', 9, FADE, 'middle')]
    # 桎：二环相贯
    s += ['<circle cx="188" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="204" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(226, 292, '桎，在足', 9, INK)]
    # 小室
    s += ['<path d="M296,240 L336,218 L376,240" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M304,240 L304,284 L368,284 L368,240" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M328,284 L328,262" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(336, 302, '室，實也', 9, ZHE, 'middle')]
    s += [T(410, 100, '質：朴也、主也、信也、平也、謹也、正也', 9, INK)]
    s += [T(410, 124, '劕：劕劑，劵也；長曰劕，短曰劑，禮作質劑', 9, ZHE)]
    s += [T(410, 148, '桎：桎梏，在足曰桎；櫍：椹，行刑用斧櫍', 9, ZHE)]
    s += [T(410, 172, '日：説文實也，太陽精不虧；實：滿也，誠也', 9, ZHE)]
    s += [T(410, 196, '室：釋名云室，實也，人物實滿其中', 9, ZHE)]
    s += [T(410, 220, '筆：秦蒙恬所造；爾雅云不律謂之筆', 9, FADE)]
    s += [T(410, 244, '嫉：楚詞注云害賢曰嫉，害色曰妬', 9, FADE)]
    s += [T(410, 268, '蹕：出稱警，入言䟆，止行人；韠：其頸五寸', 9, FADE)]
    s += concl(344, '質者，非樸之謂，乃有物以為信之謂也')
    s += seal()
    return s


def f184():
    """184 術：一片邑（两列庐舍，中一道直贯），右一枝笔、一支律管。"""
    s, _ = title_block('廣韻卷五　術第六　與質通')
    # 邑：左右两列庐舍
    for yy in (140, 172, 204):
        s += [R(150, yy, 34, 22, 1.0, INK)]
        s += [R(216, yy, 34, 22, 1.0, INK)]
    # 邑中道
    s += ['<path d="M196,132 L196,246" stroke="%s" stroke-width="2"/>' % ZHE]
    s += ['<path d="M196,246 L200,254 M196,246 L192,254" stroke="%s" stroke-width="0.8"/>' % ZHE]
    s += [T(196, 268, '術：邑中道也', 10, ZHE, 'middle')]
    # 笔（聿）
    s += ['<path d="M268,140 L268,208" stroke="%s" stroke-width="2.4"/>' % INK]
    s += ['<path d="M268,208 L268,224" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M264,224 L272,224 L270,236 L266,236 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(268, 252, '聿', 9, INK, 'middle')]
    # 律管六孔（竹管轮廓＋六孔）
    s += [R(310, 178, 14, 62, 1.2, FADE)]
    for k in range(6):
        s += ['<circle cx="317" cy="%d" r="2.2" fill="none" stroke="%s" stroke-width="0.8"/>' % (188 + k * 9, INK)]
    s += [T(317, 256, '律', 9, INK, 'middle')]
    s += [T(410, 100, '術：技術；説文邑中道也，又姓', 9, INK)]
    s += [T(410, 124, '述：著述也，説文循也；秫：穀名', 9, ZHE)]
    s += [T(410, 148, '聿：説文曰所以書也；楚謂之聿，吳謂之不律，秦謂之筆', 9, ZHE)]
    s += [T(410, 172, '律：律吕，又律法也；膟：腸間脂，血祭肉也', 9, ZHE)]
    s += [T(410, 196, '戌：爾雅太歲在戌曰閹茂，又滅也；恤：憂也', 9, FADE)]
    s += [T(410, 220, '黜：貶下也，亦作絀；怵：怵惕；㤕：憂心', 9, FADE)]
    s += [T(410, 244, '潏：小沚曰坻，人所為潏，謂人力所作', 9, FADE)]
    s += [T(410, 268, '焌：火燒，亦火滅也；出：進也、見也、遠也', 9, FADE)]
    s += concl(344, '術者，非技之謂，乃邑中之道、人之所以由之者也')
    s += seal()
    return s


def f185():
    """185 櫛：一柄梳十六齿，右一瑟五弦，下一点碧玉。"""
    s, _ = title_block('廣韻卷五　櫛第七　與質通')
    # 梳：横背＋竖齿
    s += ['<path d="M112,164 L192,164" stroke="%s" stroke-width="5"/>' % INK]
    for k in range(16):
        s += [L(116 + k * 5, 164, 116 + k * 5, 196, 0.9, INK)]
    s += [T(152, 236, '櫛：梳也', 10, ZHE, 'middle')]
    # 瑟：身＋五弦
    s += [R(242, 140, 70, 62, 1.4, INK)]
    for k in range(5):
        s += [L(248, 146 + k * 12, 306, 146 + k * 12, 0.8, ZHE)]
    s += [T(277, 236, '瑟：庖犧作', 10, ZHE, 'middle')]
    # 碧玉
    s += ['<path d="M368,160 L390,178 L368,196 L346,178 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M348,178 L388,178 M368,162 L368,194" stroke="%s" stroke-width="0.7"/>' % ZHE]
    s += [T(368, 236, '璱：其色碧', 10, ZHE, 'middle')]
    s += [T(410, 100, '櫛：梳也；楖：上同', 9, INK)]
    s += [T(410, 124, '瀄：瀄汨，水聲；䄶：禾重生', 9, ZHE)]
    s += [T(410, 148, '瑟：樂器；世本庖犧作瑟', 9, ZHE)]
    s += [T(410, 172, '璱：玉鮮絜皃，其色碧也', 9, ZHE)]
    s += [T(410, 196, '蝨：蟣蝨，俗作虱；飋䫻，風也', 9, FADE)]
    s += [T(410, 220, '蟋：蟋蟀，又音悉；擳：挃擳', 9, FADE)]
    s += [T(410, 244, '崱瑟切戶一字，訓齒聲', 9, FADE)]
    s += concl(344, '櫛者，非器之謂，乃以齒相比、使亂者就理之謂也')
    s += seal()
    return s


def f186():
    """186 物：杂帛旗、牵牛、木丛。"""
    s, _ = title_block('廣韻卷五　物第八　獨用')
    # 旗：杆＋三色幅
    s += ['<path d="M150,120 L150,232" stroke="%s" stroke-width="2.2"/>' % INK]
    s += ['<path d="M150,124 L150,158 L206,158 L206,124 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M150,158 L150,192 L206,192 L206,158 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += ['<path d="M150,192 L150,226 L206,226 L206,192 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(178, 246, '物：雜帛為物', 9, ZHE, 'middle')]
    # 牛（侧视：身、头、角、四足）
    s += ['<path d="M252,202 A12,9 0 1,0 252,220 A12,9 0 1,0 252,202 Z" stroke="%s" stroke-width="0" fill="none"/>' % INK]
    s += [R(242, 200, 34, 18, 1.2, INK)]
    s += [R(234, 198, 10, 12, 1.2, INK)]
    s += ['<path d="M236,198 L230,188 M240,198 L244,186" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M246,218 L246,234 M256,218 L256,234 M266,218 L266,234 M274,216 L274,232" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(256, 252, '天地之數起於牽牛', 9, INK, 'middle')]
    # 木丛（鬱）
    s += ['<path d="M330,232 L330,196 M330,210 L318,198 M330,210 L342,198" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M330,196 L322,180 M330,196 L338,180 M330,196 L330,176" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += [T(330, 252, '鬱：木叢生者', 9, ZHE, 'middle')]
    s += [T(410, 100, '物：萬物也，又旗名；周禮雜帛為物', 9, INK)]
    s += [T(410, 124, '説文：牛為大物，天地之數起於牽牛', 9, ZHE)]
    s += [T(410, 148, '勿：州里所建旗也，故遽稱勿勿', 9, ZHE)]
    s += [T(410, 172, '弗：説文撟也；巿：天子朱巿，諸侯赤巿', 9, ZHE)]
    s += [T(410, 196, '鬱：香草，又氣也、長也、幽也、滯也', 9, FADE)]
    s += [T(410, 220, '厥：夏曰獯鬻，殷曰鬼方，周曰獫狁，漢曰匈奴', 9, FADE)]
    s += [T(410, 244, '佛：漢明帝夢神人，身有日光，飛在殿前', 9, FADE)]
    s += concl(344, '物者，非器之謂，乃以色別之旗、以牛計之數者也')
    s += seal()
    return s


def f187():
    """187 迄：径到门（至），门下干涸河床，右一香草。"""
    s, _ = title_block('廣韻卷五　迄第九　獨用')
    # 径（几条短横线往门）
    for k in range(4):
        s += [L(120 + k * 22, 232, 130 + k * 22, 232, 1.2, FADE)]
    # 门（至）
    s += ['<path d="M228,140 L228,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M228,140 L286,140 L286,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M240,160 L274,160 L274,232" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += [T(257, 250, '迄：至也', 10, ZHE, 'middle')]
    # 干涸河床
    s += ['<path d="M120,276 L300,276 L300,292 L120,292 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M140,284 L170,282 M200,286 L232,283 M256,285 L284,283" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(300, 268, '汔：水涸盡', 9, INK, 'end')]
    # 香草
    s += ['<path d="M346,250 L346,206 M346,222 L336,212 M346,222 L356,212 M346,206 L346,194" stroke="%s" stroke-width="1.3"/>' % ZHE]
    s += [T(346, 268, '䒗：藒車，香草', 9, ZHE, 'middle')]
    s += [T(410, 100, '迄：爾雅云，至也；汔：水涸盡', 9, INK)]
    s += [T(410, 124, '訖：止也；吃：語難；扢：摩也', 9, ZHE)]
    s += [T(410, 148, '釳：乘輿馬上插翟尾曰防釳，廣三寸', 9, ZHE)]
    s += [T(410, 172, '肸：肸蠁；忔：喜也；䛥：語瞋聲', 9, ZHE)]
    s += [T(410, 196, '疙：癡皃；屹：屹崪，山皃；圪：高土', 9, FADE)]
    s += [T(410, 220, '乞：說文本作气，通為乞取之乞', 9, FADE)]
    s += [T(410, 244, '契：契丹夷名，出字林', 9, FADE)]
    s += concl(344, '迄者，非行之所止，乃至之謂也')
    s += seal()
    return s


def f188():
    """188 月：月、阙（中空为道）、尺。"""
    s, _ = title_block('廣韻卷五　月第十　與沒同用')
    # 月（弦月）
    s += ['<path d="M150,138 A34,34 0 1,0 150,206 A26,26 0 1,1 150,138 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(150, 232, '水精為月', 9, ZHE, 'middle')]
    # 阙：两柱中空
    s += ['<path d="M226,140 L226,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M300,140 L300,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M226,140 L300,140" stroke="%s" stroke-width="1.2" fill="none"/>' % FADE]
    s += [T(263, 248, '闕：中央闕然為道', 9, ZHE, 'middle')]
    # 尺（竖置）
    s += [R(336, 150, 12, 76, 1.2, INK)]
    for k in range(7):
        s += [L(336, 158 + k * 10, 326, 158 + k * 10, 0.9, INK)]
    s += [T(342, 240, '月者，尺也', 9, ZHE, 'middle')]
    s += [T(410, 100, '月：范子計然云月者尺也，尺者紀度而成數', 9, INK)]
    s += [T(410, 124, '刖：斷足刑也；抈：折也；軏：車轅端曲木', 9, ZHE)]
    s += [T(410, 148, '伐：征也，斬木也，自矜曰伐；閥閱自序', 9, ZHE)]
    s += [T(410, 172, '罰：网言為詈，刀詈為罰，罚之言网陷于害', 9, ZHE)]
    s += [T(410, 196, '越：説文度也，亦吳越；戉：大斧，又作鉞', 9, FADE)]
    s += [T(410, 220, '蟨：為蛩蛩取食，蛩蛩負之而走', 9, FADE)]
    s += [T(410, 244, '碣：碣石海中山名，今為碑碣字，李斯造', 9, FADE)]
    s += concl(344, '月者，尺也、紀度而成數者也')
    s += seal()
    return s


def f189():
    """189 沒：石沉水、笏板、穴口。"""
    s, _ = title_block('廣韻卷五　沒第十一　與月同用')
    # 水线与沉石
    s += ['<path d="M110,168 L206,168" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += ['<path d="M116,180 L200,180 M126,192 L190,192" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M148,186 L164,186 L170,198 L148,206 L138,196 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(158, 232, '沒：沈也', 9, ZHE, 'middle')]
    # 笏板（窄长条）
    s += [R(226, 138, 26, 86, 1.4, INK)]
    s += ['<path d="M231,152 L247,152 M231,166 L247,166 M231,212 L247,212" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(241, 240, '笏：手板', 9, ZHE, 'middle')]
    # 穴口
    s += ['<path d="M290,152 L368,152" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += ['<path d="M300,152 A26,15 0 0,0 352,152" stroke="%s" stroke-width="1.6" fill="none"/>' % INK]
    s += ['<path d="M306,152 L306,161 M316,152 L316,163 M336,152 L336,163 M346,152 L346,161" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += [T(326, 240, '突：犬从穴中暫出', 9, ZHE, 'middle')]
    s += [T(410, 100, '沒：沈也；殁：死也，説文終也', 9, INK)]
    s += [T(410, 124, '骨：説文肉之覈也；滑：滑稽，謂俳諧也', 9, ZHE)]
    s += [T(410, 148, '勃：卒也，又姓；浡：浡然興作', 9, ZHE)]
    s += [T(410, 172, '突：犬从穴中暫出也，一曰滑也', 9, ZHE)]
    s += [T(410, 196, '鼵：鳥鼠同穴，其鳥曰䳜，其鼠曰鼵', 9, FADE)]
    s += [T(410, 220, '忽：十蠶為一忽，十忽為一絲', 9, FADE)]
    s += [T(410, 244, '紇：絲下也，又孔子父名', 9, FADE)]
    s += concl(344, '沒者，非死之謂，乃沉而入焉之謂也')
    s += seal()
    return s


def f190():
    """190 曷：葛藤、短褐、鶡鸟。"""
    s, _ = title_block('廣韻卷五　曷第十二　與末同用')
    # 葛：藤蔓缠木
    s += ['<path d="M136,232 L136,150" stroke="%s" stroke-width="3" fill="none"/>' % FADE]
    s += ['<path d="M136,180 C160,168 166,200 188,188" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M136,206 C158,196 164,224 184,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M160,172 L156,164 M166,190 L172,182 M158,214 L152,206 M170,222 L176,232" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(160, 246, '葛：葛藟', 9, ZHE, 'middle')]
    # 短褐
    s += ['<path d="M232,166 L232,232 L276,232 L276,166 L262,158 L246,158 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M246,158 L254,174 L262,158" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M232,166 L222,190 M276,166 L286,190" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(254, 246, '褐：編枲為衣', 9, ZHE, 'middle')]
    # 鶡
    s += ['<path d="M320,200 C320,182 348,180 352,196 C355,210 338,220 322,216 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="356" cy="186" r="7" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M363,184 L372,182" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M353,179 L350,172" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M342,216 L342,230 M350,216 L350,230" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(341, 246, '鶡：鬬至死', 9, ZHE, 'middle')]
    s += [T(410, 100, '曷：何也；褐：説文編枲襪也，一曰短衣', 9, INK)]
    s += [T(410, 124, '蝎：蝤蠐蝎，又曰蝎桑蟲；毼：毛布', 9, ZHE)]
    s += [T(410, 148, '鶡：鳥似雞，鬬至死；骱：骨堅', 9, ZHE)]
    s += [T(410, 172, '妲：妲己，紂妃；狚：似狼而赤，出山海經', 9, ZHE)]
    s += [T(410, 196, '遏：遮也、絶也、止也；閼：止也，塞也', 9, FADE)]
    s += [T(410, 220, '歺：説文骨之殘也，凡从歺者今亦作歹', 9, FADE)]
    s += [T(410, 244, '薩：菩，普也；薩，濟也，能普濟衆生', 9, FADE)]
    s += concl(344, '曷者何也；葛可績而為布、編而為褐')
    s += seal()
    return s


def f191():
    """191 末：木上（梢）、撮（一把黍）、无云之日（旱魃）。"""
    s, _ = title_block('廣韻卷五　末第十三　與曷同用')
    # 木：干与梢
    s += ['<path d="M150,240 L150,150" stroke="%s" stroke-width="3" fill="none"/>' % INK]
    s += ['<path d="M150,196 L134,178 M150,196 L166,178" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M150,150 L142,138 M150,150 L158,138 M150,150 L150,132" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += [T(150, 258, '末：木上也', 9, ZHE, 'middle')]
    # 撮：一把黍
    s += ['<path d="M228,214 C236,190 252,190 260,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M228,214 L260,214" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE]
    for k in range(6):
        s += ['<circle cx="%d" cy="%d" r="1.4" stroke="%s" stroke-width="0.7" fill="none"/>' % (236 + (k % 3) * 7, 204 - (k // 3) * 6, INK)]
    s += [T(245, 258, '撮：四圭為撮', 9, ZHE, 'middle')]
    # 日（无云）
    s += ['<circle cx="320" cy="196" r="24" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    for k in range(8):
        pass
    s += ['<path d="M320,164 L320,156 M320,228 L320,236 M288,196 L280,196 M352,196 L360,196" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(320, 258, '魃：所居天不雨', 9, ZHE, 'middle')]
    s += [T(410, 100, '末：木上也，無也，弱也，遠也，端也', 9, INK)]
    s += [T(410, 124, '撥：理也，絶也，除也；鉢：亦作盋，食器', 9, ZHE)]
    s += [T(410, 148, '括：檢也，結也，至也；闊：廣也，遠也，疏也', 9, ZHE)]
    s += [T(410, 172, '奪：左傳曰一與一奪；敓：强取，古奪字', 9, ZHE)]
    s += [T(410, 196, '撮：六十四黍為圭，四圭為撮；襊：緇布冠', 9, FADE)]
    s += [T(410, 220, '妭：秃無髮，所居之處天不雨；魃：旱魃', 9, FADE)]
    s += [T(410, 244, '胈：夏禹治水，腓無胈，脛無毛', 9, FADE)]
    s += concl(344, '末者木之上也；撮者六十四黍為圭、四圭為撮')
    s += seal()
    return s


def f192():
    """192 黠：编札、井穴、豽（似狸无前足）。"""
    s, _ = title_block('廣韻卷五　黠第十四　與鎋同用')
    # 编札：数枚竖简以二绳相编
    for k in range(6):
        s += [L(126 + k * 10, 140, 126 + k * 10, 210, 1.2, INK)]
    s += [L(122, 160, 178, 160, 0.9, ZHE)]
    s += [L(122, 192, 178, 192, 0.9, ZHE)]
    s += [T(150, 232, '札：編之如櫛', 9, ZHE, 'middle')]
    # 井穴（地面开口，内有深度线）
    s += [L(200, 190, 258, 190, 1.0, FADE)]
    s += [R(212, 158, 34, 32, 1.4, INK)]
    s += [L(216, 164, 216, 184, 0.7, FADE), L(228, 162, 228, 186, 0.7, FADE), L(240, 164, 240, 184, 0.7, FADE)]
    s += [T(228, 232, '窡：穴中見', 9, ZHE, 'middle')]
    # 豽：小兽
    s += ['<path d="M292,200 C300,194 312,194 314,204 C316,214 300,218 292,210 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="294" cy="195" r="5.5" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M291,192 L287,187 M297,192 L301,187" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M302,216 L302,228 M310,216 L310,228" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(304, 236, '豽：善捕鼠', 9, ZHE, 'middle')]
    s += [T(410, 100, '黠：黠慧也，又堅黑也', 9, INK)]
    s += [T(410, 124, '札：釋名云札，櫛也，編之如櫛齒相比也', 9, ZHE)]
    s += [T(410, 148, '拔：拔擢，又盡也；劼：用力，又固也、慎也', 9, ZHE)]
    s += [T(410, 172, '滑：利也；猾：狡猾，書傳云猾，亂也', 9, ZHE)]
    s += [T(410, 196, '察：説文察，覆也；詧：言微親詧也', 9, FADE)]
    s += [T(410, 220, '劀：刮去惡瘡肉也，周禮劀殺之齊', 9, FADE)]
    s += [T(410, 244, '豽：似狸，蒼黑，無前足，善捕鼠', 9, FADE)]
    s += concl(344, '黠者慧而堅黑；札者編之如櫛、齒齒相比')
    s += seal()
    return s


def f193():
    """193 鎋：轴端销、缺口器、鵽鸟。"""
    s, _ = title_block('廣韻卷五　鎋第十五　與黠同用')
    # 轴与毂、端销
    s += [L(118, 174, 186, 174, 2.0, INK)]              # 轴
    s += [R(140, 146, 26, 56, 1.2, FADE)]                # 毂
    s += ['<path d="M170,160 L182,160 L182,188 L170,188 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += [T(176, 236, '鎋：車軸頭鐵', 9, ZHE, 'middle')]
    # 缺口器（齾）：碗口崩缺
    s += ['<path d="M210,184 L220,184 L226,194 L232,184 L242,184 C242,202 234,208 226,208 C218,208 210,202 210,184" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(228, 236, '齾：器缺', 9, ZHE, 'middle')]
    # 鵽（似鸽，鼠脚无后指）
    s += ['<path d="M286,196 C294,182 316,182 318,194 C320,208 298,212 288,204 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="292" cy="188" r="6" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M286,185 L281,182" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M300,210 L300,224 M312,210 L312,224" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(302, 240, '鵽：鼠脚無後指', 9, ZHE, 'middle')]
    s += [T(410, 100, '鎋：車軸頭鐵；舝·轄：上同', 9, INK)]
    s += [T(410, 124, '轄：説文車聲也，一曰轄鍵也', 9, ZHE)]
    s += [T(410, 148, '齾：器缺；聐顡：無所聞也', 9, ZHE)]
    s += [T(410, 172, '枯鎋切：木虎，止樂器，亦名敔', 9, ZHE)]
    s += [T(410, 196, '瞎：一目盲；㔠㔠：力作之聲', 9, FADE)]
    s += [T(410, 220, '鵽：大如鴿，似雌雉，鼠脚無後指，憨急群飛', 9, FADE)]
    s += [T(410, 244, '錣：策端有鐵；鴰：鳥毛逆，九尾', 9, FADE)]
    s += concl(344, '鎋者貫轂而制；瞎者損目而存其一')
    s += seal()
    return s


def f194():
    """194 屑：佩玦有缺、竹节、啮铁之兽。"""
    s, _ = title_block('廣韻卷五　屑第十六　與薛同用')
    # 玉玦：环而有缺（自右下缺口起，绕行一周）
    s += ['<path d="M163,164 A22,22 0 1 0 174,174" stroke="%s" stroke-width="2.0" fill="none"/>' % INK]
    s += ['<path d="M166,166 L172,172" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += [T(154, 236, '玦：環而有缺', 9, ZHE, 'middle')]
    # 竹约（一节复一节）
    s += [R(216, 146, 18, 62, 1.2, INK)]
    s += [R(213, 161, 24, 5, 1.0, ZHE), R(213, 183, 24, 5, 1.0, ZHE)]
    s += [T(225, 240, '節：竹約也', 9, ZHE, 'middle')]
    # 啮铁之兽（牛形，色如漆）
    s += ['<path d="M288,206 C284,192 300,184 312,186 C324,188 328,198 324,208 C320,214 300,216 292,212 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M290,188 L286,178 M302,185 L303,175" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += ['<path d="M324,200 L330,204" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M296,216 L296,230 M316,214 L316,230" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(306, 242, '齧鐵：大如水牛', 9, ZHE, 'middle')]
    s += [T(410, 100, '屋：舍也、具也、止也；剭：鄭玄注周禮云剭誅', 9, INK)]
    s += [T(410, 124, '獨：犬相得而鬬也，犬為獨；瀆：江河淮濟為四瀆', 9, ZHE)]
    s += [T(410, 148, '禄：俸也、善也、福也、錄也；麓：林屬於山曰麓', 9, ZHE)]
    s += [T(410, 172, '木，冒也，冒地而生；目，默也，默而內識也', 9, ZHE)]
    s += [T(410, 196, '伏：釋名曰伏者何，金氣伏藏之日，金畏火故三伏皆庚', 9, FADE)]
    s += [T(410, 220, '鞠：蹋鞠以革為之，今通謂之毬子', 9, FADE)]
    s += [T(410, 244, '宿：止也；左傳一宿為舍，再宿為信', 9, FADE)]
    s += [T(410, 268, '竹：冬生草，象葉下垂；塾：門側堂', 9, FADE)]
    s += concl(344, '屋者，非室之謂，乃所止而覆焉者之謂也')
    s += seal()
    return s


def f180():
    """180 沃：三畦田与一道水，旁一小梏。"""
    s, _ = title_block('廣韻卷五　沃第二　與燭同用')
    # 三畦
    for x in (150, 216, 282):
        s += [R(x, 168, 60, 72, 1.2, INK)]
        for k in (1, 2):
            s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.5"/>' % (x + 4, 168 + k * 24, x + 56, 168 + k * 24, FADE)]
    # 水自上来，入畦
    s += ['<path d="M120,120 C150,124 190,132 196,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M196,168 L196,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += ['<path d="M212,120 C240,128 268,140 276,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M276,168 L276,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += [T(158, 132, '水', 9, ZHE)]
    s += [T(190, 256, '沃：灌也', 10, ZHE, 'middle')]
    # 小梏：两环一杠（手械）
    s += ['<circle cx="196" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="214" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<path d="M202,290 L208,290" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [T(236, 292, '梏，紂所作也', 9, INK)]
    s += [T(410, 100, '沃：灌也，説文作沃之正體；鋈：白金', 9, INK)]
    s += [T(410, 124, '毒：痛也、害也、苦也、憎也、厚也；害人之草，往往而生', 9, ZHE)]
    s += [T(410, 148, '酷：虐也，説文酒味厚也；嚳：帝嚳高辛氏，急告之甚也', 9, ZHE)]
    s += [T(410, 172, '篤：説文曰馬行頓遲；竺：厚也；督：率也、正也、勸也、察也', 9, ZHE)]
    s += [T(410, 196, '梏：手械，紂所作也；牿：牛馬牢也', 9, FADE)]
    s += [T(410, 220, '告：告上曰告，發下曰誥；郜：國名', 9, FADE)]
    s += [T(410, 244, '褥：小兒衣；耨：釋典云阿耨；傉：庫傉官氏', 9, FADE)]
    s += [T(410, 268, '鵠：鳥名；㿥：鳥白也；翯：鳥肥澤；隺：高也', 9, FADE)]
    s += concl(344, '沃者，非灌之謂，乃灌之而使肥厚之謂也')
    s += seal()
    return s


def f181():
    """181 燭：一支烛，焰外三弧；旁一玉璧、一点铜屑。"""
    s, _ = title_block('廣韻卷五　燭第三　與沃同用')
    # 铜盘座
    s += ['<path d="M206,250 L294,250 L286,264 L214,264 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    # 柱
    s += ['<path d="M250,250 L250,206" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M236,206 L264,206 L264,198 L236,198 Z" stroke="%s" stroke-width="1"/>' % ZHE]
    # 焰
    s += ['<path d="M250,198 C238,182 244,166 250,158 C256,166 262,182 250,198 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    # 光：八道放射短线（自焰心向外）
    for k, (dx, dy) in enumerate(((1, -1), (-1, -1), (1, 1), (-1, 1), (0, -1), (0, 1), (1, 0), (-1, 0))):
        d = ((dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / d, dy / d
        x0, y0 = 250 + ux * 30, 172 + uy * 30
        x1, y1 = 250 + ux * 44, 172 + uy * 44
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (x0, y0, x1, y1, FADE)]
    s += [T(250, 288, '燭：燈燭也', 10, ZHE, 'middle')]
    # 玉璧（中孔）
    s += ['<circle cx="150" cy="212" r="16" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<circle cx="150" cy="212" r="5" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(150, 250, '玉', 9, INK, 'middle')]
    # 铜屑一点
    s += [DOT(330, 236, 2)]
    s += [T(346, 240, '鋊', 9, FADE)]
    s += [T(410, 100, '燭：燈燭也；屬：付也、足也、會也；矚：視也；囑：託也', 9, INK)]
    s += [T(410, 124, '玉：燥不輕、濕不重，君子寶之；烈火燒之不熱者，真玉也', 9, ZHE)]
    s += [T(410, 148, '獄：从㹜从言，二犬所以守也，臯陶所造', 9, ZHE)]
    s += [T(410, 172, '蜀：説文葵中蟲也；蠶與蜀相類，而愛憎異', 9, ZHE)]
    s += [T(410, 196, '輂：禹所乘直轅車；拲：兩手共梏', 9, FADE)]
    s += [T(410, 220, '谷：水注谿曰谷，泉出通川為谷', 9, FADE)]
    s += [T(410, 244, '鋊：銅屑，漢書曰磨錢取鋊；束：縛也，晉有束晳', 9, FADE)]
    s += [T(410, 268, '俗：説文習也；蓐：陳草復生；䪁：絡牛頭', 9, FADE)]
    s += concl(344, '燭者，非火之謂，乃以火照人之所不見者之謂也')
    s += seal()
    return s


def f182():
    """182 覺：一只睁开的眼，下土一墣，左二玉相合为珏。"""
    s, _ = title_block('廣韻卷五　覺第四　獨用')
    # 眼形
    s += ['<path d="M168,176 C196,148 236,148 264,176 C236,204 196,204 168,176 Z" stroke="%s" stroke-width="1.8" fill="none"/>' % INK]
    s += ['<circle cx="216" cy="176" r="11" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [DOT(216, 176, 3)]
    # 上下睫
    s += ['<path d="M170,172 C196,144 236,144 262,172" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M170,180 C196,208 236,208 262,180" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    # 三方射光
    for dx, dy in ((-1, -1.6), (0, -2.0), (1, -1.6)):
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (216 + dx * 22, 176 + dy * 12, 216 + dx * 32, 176 + dy * 18, FADE)]
    s += [T(216, 240, '覺：寤也，明也', 10, ZHE, 'middle')]
    # 一墣之土
    s += ['<path d="M176,278 L196,266 L236,266 L256,278" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(216, 292, '墣', 9, INK, 'middle')]
    # 二玉相合为珏
    s += ['<circle cx="318" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="342" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(330, 292, '珏', 9, ZHE, 'middle')]
    s += [T(410, 100, '覺：曉也、大也、明也、寤也、知也', 9, INK)]
    s += [T(410, 124, '角：獸角也，又角抵戲，亦大角軍器；徐廣曰角出羌胡，以驚中國之馬', 9, ZHE)]
    s += [T(410, 148, '學：説文與斆同，覺悟也；斆今音效', 9, ZHE)]
    s += [T(410, 172, '鷽：山鵲，赤喙長尾，知來而不知往', 9, ZHE)]
    s += [T(410, 196, '朔：月一日，又幽朔也；命和叔宅朔方', 9, FADE)]
    s += [T(410, 220, '墣：塊也；淮南子曰水勝土也，非以一墣塞江', 9, FADE)]
    s += [T(410, 244, '珏：二玉相合為一珏；梏：直也；剭：刑也', 9, FADE)]
    s += [T(410, 268, '雹：説文曰雨冰也；汋：井一有水一無水為瀱汋', 9, FADE)]
    s += concl(344, '覺者，非知之謂，乃自寐而寤之謂也')
    s += seal()
    return s


def f183():
    """183 質：一券剖为二（长曰劕短曰劑），下桎一双环，右一小室。"""
    s, _ = title_block('廣韻卷五　質第五　術櫛通用')
    # 左半券（长）
    s += ['<path d="M148,146 L228,146 L228,232 L148,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M148,168 L164,168 M148,190 L164,190 M148,212 L164,212" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(188, 254, '劕', 9, ZHE, 'middle')]
    # 右半券（短）
    s += ['<path d="M244,164 L300,164 L300,232 L244,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M244,186 L260,186 M244,208 L260,208" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(272, 254, '劑', 9, ZHE, 'middle')]
    s += [T(224, 126, '長曰劕　短曰劑', 9, FADE, 'middle')]
    # 桎：二环相贯
    s += ['<circle cx="188" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="204" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(226, 292, '桎，在足', 9, INK)]
    # 小室
    s += ['<path d="M296,240 L336,218 L376,240" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M304,240 L304,284 L368,284 L368,240" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M328,284 L328,262" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(336, 302, '室，實也', 9, ZHE, 'middle')]
    s += [T(410, 100, '質：朴也、主也、信也、平也、謹也、正也', 9, INK)]
    s += [T(410, 124, '劕：劕劑，劵也；長曰劕，短曰劑，禮作質劑', 9, ZHE)]
    s += [T(410, 148, '桎：桎梏，在足曰桎；櫍：椹，行刑用斧櫍', 9, ZHE)]
    s += [T(410, 172, '日：説文實也，太陽精不虧；實：滿也，誠也', 9, ZHE)]
    s += [T(410, 196, '室：釋名云室，實也，人物實滿其中', 9, ZHE)]
    s += [T(410, 220, '筆：秦蒙恬所造；爾雅云不律謂之筆', 9, FADE)]
    s += [T(410, 244, '嫉：楚詞注云害賢曰嫉，害色曰妬', 9, FADE)]
    s += [T(410, 268, '蹕：出稱警，入言䟆，止行人；韠：其頸五寸', 9, FADE)]
    s += concl(344, '質者，非樸之謂，乃有物以為信之謂也')
    s += seal()
    return s


def f184():
    """184 術：一片邑（两列庐舍，中一道直贯），右一枝笔、一支律管。"""
    s, _ = title_block('廣韻卷五　術第六　與質通')
    # 邑：左右两列庐舍
    for yy in (140, 172, 204):
        s += [R(150, yy, 34, 22, 1.0, INK)]
        s += [R(216, yy, 34, 22, 1.0, INK)]
    # 邑中道
    s += ['<path d="M196,132 L196,246" stroke="%s" stroke-width="2"/>' % ZHE]
    s += ['<path d="M196,246 L200,254 M196,246 L192,254" stroke="%s" stroke-width="0.8"/>' % ZHE]
    s += [T(196, 268, '術：邑中道也', 10, ZHE, 'middle')]
    # 笔（聿）
    s += ['<path d="M268,140 L268,208" stroke="%s" stroke-width="2.4"/>' % INK]
    s += ['<path d="M268,208 L268,224" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M264,224 L272,224 L270,236 L266,236 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(268, 252, '聿', 9, INK, 'middle')]
    # 律管六孔（竹管轮廓＋六孔）
    s += [R(310, 178, 14, 62, 1.2, FADE)]
    for k in range(6):
        s += ['<circle cx="317" cy="%d" r="2.2" fill="none" stroke="%s" stroke-width="0.8"/>' % (188 + k * 9, INK)]
    s += [T(317, 256, '律', 9, INK, 'middle')]
    s += [T(410, 100, '術：技術；説文邑中道也，又姓', 9, INK)]
    s += [T(410, 124, '述：著述也，説文循也；秫：穀名', 9, ZHE)]
    s += [T(410, 148, '聿：説文曰所以書也；楚謂之聿，吳謂之不律，秦謂之筆', 9, ZHE)]
    s += [T(410, 172, '律：律吕，又律法也；膟：腸間脂，血祭肉也', 9, ZHE)]
    s += [T(410, 196, '戌：爾雅太歲在戌曰閹茂，又滅也；恤：憂也', 9, FADE)]
    s += [T(410, 220, '黜：貶下也，亦作絀；怵：怵惕；㤕：憂心', 9, FADE)]
    s += [T(410, 244, '潏：小沚曰坻，人所為潏，謂人力所作', 9, FADE)]
    s += [T(410, 268, '焌：火燒，亦火滅也；出：進也、見也、遠也', 9, FADE)]
    s += concl(344, '術者，非技之謂，乃邑中之道、人之所以由之者也')
    s += seal()
    return s


def f185():
    """185 櫛：一柄梳十六齿，右一瑟五弦，下一点碧玉。"""
    s, _ = title_block('廣韻卷五　櫛第七　與質通')
    # 梳：横背＋竖齿
    s += ['<path d="M112,164 L192,164" stroke="%s" stroke-width="5"/>' % INK]
    for k in range(16):
        s += [L(116 + k * 5, 164, 116 + k * 5, 196, 0.9, INK)]
    s += [T(152, 236, '櫛：梳也', 10, ZHE, 'middle')]
    # 瑟：身＋五弦
    s += [R(242, 140, 70, 62, 1.4, INK)]
    for k in range(5):
        s += [L(248, 146 + k * 12, 306, 146 + k * 12, 0.8, ZHE)]
    s += [T(277, 236, '瑟：庖犧作', 10, ZHE, 'middle')]
    # 碧玉
    s += ['<path d="M368,160 L390,178 L368,196 L346,178 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M348,178 L388,178 M368,162 L368,194" stroke="%s" stroke-width="0.7"/>' % ZHE]
    s += [T(368, 236, '璱：其色碧', 10, ZHE, 'middle')]
    s += [T(410, 100, '櫛：梳也；楖：上同', 9, INK)]
    s += [T(410, 124, '瀄：瀄汨，水聲；䄶：禾重生', 9, ZHE)]
    s += [T(410, 148, '瑟：樂器；世本庖犧作瑟', 9, ZHE)]
    s += [T(410, 172, '璱：玉鮮絜皃，其色碧也', 9, ZHE)]
    s += [T(410, 196, '蝨：蟣蝨，俗作虱；飋䫻，風也', 9, FADE)]
    s += [T(410, 220, '蟋：蟋蟀，又音悉；擳：挃擳', 9, FADE)]
    s += [T(410, 244, '崱瑟切戶一字，訓齒聲', 9, FADE)]
    s += concl(344, '櫛者，非器之謂，乃以齒相比、使亂者就理之謂也')
    s += seal()
    return s


def f186():
    """186 物：杂帛旗、牵牛、木丛。"""
    s, _ = title_block('廣韻卷五　物第八　獨用')
    # 旗：杆＋三色幅
    s += ['<path d="M150,120 L150,232" stroke="%s" stroke-width="2.2"/>' % INK]
    s += ['<path d="M150,124 L150,158 L206,158 L206,124 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M150,158 L150,192 L206,192 L206,158 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += ['<path d="M150,192 L150,226 L206,226 L206,192 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(178, 246, '物：雜帛為物', 9, ZHE, 'middle')]
    # 牛（侧视：身、头、角、四足）
    s += ['<path d="M252,202 A12,9 0 1,0 252,220 A12,9 0 1,0 252,202 Z" stroke="%s" stroke-width="0" fill="none"/>' % INK]
    s += [R(242, 200, 34, 18, 1.2, INK)]
    s += [R(234, 198, 10, 12, 1.2, INK)]
    s += ['<path d="M236,198 L230,188 M240,198 L244,186" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M246,218 L246,234 M256,218 L256,234 M266,218 L266,234 M274,216 L274,232" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(256, 252, '天地之數起於牽牛', 9, INK, 'middle')]
    # 木丛（鬱）
    s += ['<path d="M330,232 L330,196 M330,210 L318,198 M330,210 L342,198" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M330,196 L322,180 M330,196 L338,180 M330,196 L330,176" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += [T(330, 252, '鬱：木叢生者', 9, ZHE, 'middle')]
    s += [T(410, 100, '物：萬物也，又旗名；周禮雜帛為物', 9, INK)]
    s += [T(410, 124, '説文：牛為大物，天地之數起於牽牛', 9, ZHE)]
    s += [T(410, 148, '勿：州里所建旗也，故遽稱勿勿', 9, ZHE)]
    s += [T(410, 172, '弗：説文撟也；巿：天子朱巿，諸侯赤巿', 9, ZHE)]
    s += [T(410, 196, '鬱：香草，又氣也、長也、幽也、滯也', 9, FADE)]
    s += [T(410, 220, '厥：夏曰獯鬻，殷曰鬼方，周曰獫狁，漢曰匈奴', 9, FADE)]
    s += [T(410, 244, '佛：漢明帝夢神人，身有日光，飛在殿前', 9, FADE)]
    s += concl(344, '物者，非器之謂，乃以色別之旗、以牛計之數者也')
    s += seal()
    return s


def f187():
    """187 迄：径到门（至），门下干涸河床，右一香草。"""
    s, _ = title_block('廣韻卷五　迄第九　獨用')
    # 径（几条短横线往门）
    for k in range(4):
        s += [L(120 + k * 22, 232, 130 + k * 22, 232, 1.2, FADE)]
    # 门（至）
    s += ['<path d="M228,140 L228,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M228,140 L286,140 L286,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M240,160 L274,160 L274,232" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += [T(257, 250, '迄：至也', 10, ZHE, 'middle')]
    # 干涸河床
    s += ['<path d="M120,276 L300,276 L300,292 L120,292 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M140,284 L170,282 M200,286 L232,283 M256,285 L284,283" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(300, 268, '汔：水涸盡', 9, INK, 'end')]
    # 香草
    s += ['<path d="M346,250 L346,206 M346,222 L336,212 M346,222 L356,212 M346,206 L346,194" stroke="%s" stroke-width="1.3"/>' % ZHE]
    s += [T(346, 268, '䒗：藒車，香草', 9, ZHE, 'middle')]
    s += [T(410, 100, '迄：爾雅云，至也；汔：水涸盡', 9, INK)]
    s += [T(410, 124, '訖：止也；吃：語難；扢：摩也', 9, ZHE)]
    s += [T(410, 148, '釳：乘輿馬上插翟尾曰防釳，廣三寸', 9, ZHE)]
    s += [T(410, 172, '肸：肸蠁；忔：喜也；䛥：語瞋聲', 9, ZHE)]
    s += [T(410, 196, '疙：癡皃；屹：屹崪，山皃；圪：高土', 9, FADE)]
    s += [T(410, 220, '乞：說文本作气，通為乞取之乞', 9, FADE)]
    s += [T(410, 244, '契：契丹夷名，出字林', 9, FADE)]
    s += concl(344, '迄者，非行之所止，乃至之謂也')
    s += seal()
    return s


def f188():
    """188 月：月、阙（中空为道）、尺。"""
    s, _ = title_block('廣韻卷五　月第十　與沒同用')
    # 月（弦月）
    s += ['<path d="M150,138 A34,34 0 1,0 150,206 A26,26 0 1,1 150,138 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(150, 232, '水精為月', 9, ZHE, 'middle')]
    # 阙：两柱中空
    s += ['<path d="M226,140 L226,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M300,140 L300,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M226,140 L300,140" stroke="%s" stroke-width="1.2" fill="none"/>' % FADE]
    s += [T(263, 248, '闕：中央闕然為道', 9, ZHE, 'middle')]
    # 尺（竖置）
    s += [R(336, 150, 12, 76, 1.2, INK)]
    for k in range(7):
        s += [L(336, 158 + k * 10, 326, 158 + k * 10, 0.9, INK)]
    s += [T(342, 240, '月者，尺也', 9, ZHE, 'middle')]
    s += [T(410, 100, '月：范子計然云月者尺也，尺者紀度而成數', 9, INK)]
    s += [T(410, 124, '刖：斷足刑也；抈：折也；軏：車轅端曲木', 9, ZHE)]
    s += [T(410, 148, '伐：征也，斬木也，自矜曰伐；閥閱自序', 9, ZHE)]
    s += [T(410, 172, '罰：网言為詈，刀詈為罰，罚之言网陷于害', 9, ZHE)]
    s += [T(410, 196, '越：説文度也，亦吳越；戉：大斧，又作鉞', 9, FADE)]
    s += [T(410, 220, '蟨：為蛩蛩取食，蛩蛩負之而走', 9, FADE)]
    s += [T(410, 244, '碣：碣石海中山名，今為碑碣字，李斯造', 9, FADE)]
    s += concl(344, '月者，尺也、紀度而成數者也')
    s += seal()
    return s


def f189():
    """189 沒：石沉水、笏板、穴口。"""
    s, _ = title_block('廣韻卷五　沒第十一　與月同用')
    # 水线与沉石
    s += ['<path d="M110,168 L206,168" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += ['<path d="M116,180 L200,180 M126,192 L190,192" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M148,186 L164,186 L170,198 L148,206 L138,196 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(158, 232, '沒：沈也', 9, ZHE, 'middle')]
    # 笏板（窄长条）
    s += [R(226, 138, 26, 86, 1.4, INK)]
    s += ['<path d="M231,152 L247,152 M231,166 L247,166 M231,212 L247,212" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(241, 240, '笏：手板', 9, ZHE, 'middle')]
    # 穴口
    s += ['<path d="M290,152 L368,152" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += ['<path d="M300,152 A26,15 0 0,0 352,152" stroke="%s" stroke-width="1.6" fill="none"/>' % INK]
    s += ['<path d="M306,152 L306,161 M316,152 L316,163 M336,152 L336,163 M346,152 L346,161" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += [T(326, 240, '突：犬从穴中暫出', 9, ZHE, 'middle')]
    s += [T(410, 100, '沒：沈也；殁：死也，説文終也', 9, INK)]
    s += [T(410, 124, '骨：説文肉之覈也；滑：滑稽，謂俳諧也', 9, ZHE)]
    s += [T(410, 148, '勃：卒也，又姓；浡：浡然興作', 9, ZHE)]
    s += [T(410, 172, '突：犬从穴中暫出也，一曰滑也', 9, ZHE)]
    s += [T(410, 196, '鼵：鳥鼠同穴，其鳥曰䳜，其鼠曰鼵', 9, FADE)]
    s += [T(410, 220, '忽：十蠶為一忽，十忽為一絲', 9, FADE)]
    s += [T(410, 244, '紇：絲下也，又孔子父名', 9, FADE)]
    s += concl(344, '沒者，非死之謂，乃沉而入焉之謂也')
    s += seal()
    return s


def f190():
    """190 曷：葛藤、短褐、鶡鸟。"""
    s, _ = title_block('廣韻卷五　曷第十二　與末同用')
    # 葛：藤蔓缠木
    s += ['<path d="M136,232 L136,150" stroke="%s" stroke-width="3" fill="none"/>' % FADE]
    s += ['<path d="M136,180 C160,168 166,200 188,188" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M136,206 C158,196 164,224 184,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M160,172 L156,164 M166,190 L172,182 M158,214 L152,206 M170,222 L176,232" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(160, 246, '葛：葛藟', 9, ZHE, 'middle')]
    # 短褐
    s += ['<path d="M232,166 L232,232 L276,232 L276,166 L262,158 L246,158 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M246,158 L254,174 L262,158" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M232,166 L222,190 M276,166 L286,190" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(254, 246, '褐：編枲為衣', 9, ZHE, 'middle')]
    # 鶡
    s += ['<path d="M320,200 C320,182 348,180 352,196 C355,210 338,220 322,216 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="356" cy="186" r="7" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M363,184 L372,182" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M353,179 L350,172" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M342,216 L342,230 M350,216 L350,230" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(341, 246, '鶡：鬬至死', 9, ZHE, 'middle')]
    s += [T(410, 100, '曷：何也；褐：説文編枲襪也，一曰短衣', 9, INK)]
    s += [T(410, 124, '蝎：蝤蠐蝎，又曰蝎桑蟲；毼：毛布', 9, ZHE)]
    s += [T(410, 148, '鶡：鳥似雞，鬬至死；骱：骨堅', 9, ZHE)]
    s += [T(410, 172, '妲：妲己，紂妃；狚：似狼而赤，出山海經', 9, ZHE)]
    s += [T(410, 196, '遏：遮也、絶也、止也；閼：止也，塞也', 9, FADE)]
    s += [T(410, 220, '歺：説文骨之殘也，凡从歺者今亦作歹', 9, FADE)]
    s += [T(410, 244, '薩：菩，普也；薩，濟也，能普濟衆生', 9, FADE)]
    s += concl(344, '曷者何也；葛可績而為布、編而為褐')
    s += seal()
    return s


def f191():
    """191 末：木上（梢）、撮（一把黍）、无云之日（旱魃）。"""
    s, _ = title_block('廣韻卷五　末第十三　與曷同用')
    # 木：干与梢
    s += ['<path d="M150,240 L150,150" stroke="%s" stroke-width="3" fill="none"/>' % INK]
    s += ['<path d="M150,196 L134,178 M150,196 L166,178" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M150,150 L142,138 M150,150 L158,138 M150,150 L150,132" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += [T(150, 258, '末：木上也', 9, ZHE, 'middle')]
    # 撮：一把黍
    s += ['<path d="M228,214 C236,190 252,190 260,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M228,214 L260,214" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE]
    for k in range(6):
        s += ['<circle cx="%d" cy="%d" r="1.4" stroke="%s" stroke-width="0.7" fill="none"/>' % (236 + (k % 3) * 7, 204 - (k // 3) * 6, INK)]
    s += [T(245, 258, '撮：四圭為撮', 9, ZHE, 'middle')]
    # 日（无云）
    s += ['<circle cx="320" cy="196" r="24" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    for k in range(8):
        pass
    s += ['<path d="M320,164 L320,156 M320,228 L320,236 M288,196 L280,196 M352,196 L360,196" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(320, 258, '魃：所居天不雨', 9, ZHE, 'middle')]
    s += [T(410, 100, '末：木上也，無也，弱也，遠也，端也', 9, INK)]
    s += [T(410, 124, '撥：理也，絶也，除也；鉢：亦作盋，食器', 9, ZHE)]
    s += [T(410, 148, '括：檢也，結也，至也；闊：廣也，遠也，疏也', 9, ZHE)]
    s += [T(410, 172, '奪：左傳曰一與一奪；敓：强取，古奪字', 9, ZHE)]
    s += [T(410, 196, '撮：六十四黍為圭，四圭為撮；襊：緇布冠', 9, FADE)]
    s += [T(410, 220, '妭：秃無髮，所居之處天不雨；魃：旱魃', 9, FADE)]
    s += [T(410, 244, '胈：夏禹治水，腓無胈，脛無毛', 9, FADE)]
    s += concl(344, '末者木之上也；撮者六十四黍為圭、四圭為撮')
    s += seal()
    return s


def f192():
    """192 黠：编札、井穴、豽（似狸无前足）。"""
    s, _ = title_block('廣韻卷五　黠第十四　與鎋同用')
    # 编札：数枚竖简以二绳相编
    for k in range(6):
        s += [L(126 + k * 10, 140, 126 + k * 10, 210, 1.2, INK)]
    s += [L(122, 160, 178, 160, 0.9, ZHE)]
    s += [L(122, 192, 178, 192, 0.9, ZHE)]
    s += [T(150, 232, '札：編之如櫛', 9, ZHE, 'middle')]
    # 井穴（地面开口，内有深度线）
    s += [L(200, 190, 258, 190, 1.0, FADE)]
    s += [R(212, 158, 34, 32, 1.4, INK)]
    s += [L(216, 164, 216, 184, 0.7, FADE), L(228, 162, 228, 186, 0.7, FADE), L(240, 164, 240, 184, 0.7, FADE)]
    s += [T(228, 232, '窡：穴中見', 9, ZHE, 'middle')]
    # 豽：小兽
    s += ['<path d="M292,200 C300,194 312,194 314,204 C316,214 300,218 292,210 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="294" cy="195" r="5.5" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M291,192 L287,187 M297,192 L301,187" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M302,216 L302,228 M310,216 L310,228" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(304, 236, '豽：善捕鼠', 9, ZHE, 'middle')]
    s += [T(410, 100, '黠：黠慧也，又堅黑也', 9, INK)]
    s += [T(410, 124, '札：釋名云札，櫛也，編之如櫛齒相比也', 9, ZHE)]
    s += [T(410, 148, '拔：拔擢，又盡也；劼：用力，又固也、慎也', 9, ZHE)]
    s += [T(410, 172, '滑：利也；猾：狡猾，書傳云猾，亂也', 9, ZHE)]
    s += [T(410, 196, '察：説文察，覆也；詧：言微親詧也', 9, FADE)]
    s += [T(410, 220, '劀：刮去惡瘡肉也，周禮劀殺之齊', 9, FADE)]
    s += [T(410, 244, '豽：似狸，蒼黑，無前足，善捕鼠', 9, FADE)]
    s += concl(344, '黠者慧而堅黑；札者編之如櫛、齒齒相比')
    s += seal()
    return s


def f193():
    """193 鎋：轴端销、缺口器、鵽鸟。"""
    s, _ = title_block('廣韻卷五　鎋第十五　與黠同用')
    # 轴与毂、端销
    s += [L(118, 174, 186, 174, 2.0, INK)]              # 轴
    s += [R(140, 146, 26, 56, 1.2, FADE)]                # 毂
    s += ['<path d="M170,160 L182,160 L182,188 L170,188 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += [T(176, 236, '鎋：車軸頭鐵', 9, ZHE, 'middle')]
    # 缺口器（齾）：碗口崩缺
    s += ['<path d="M210,184 L220,184 L226,194 L232,184 L242,184 C242,202 234,208 226,208 C218,208 210,202 210,184" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(228, 236, '齾：器缺', 9, ZHE, 'middle')]
    # 鵽：似鸽而圆，鼠脚无后指
    s += ['<path d="M284,198 C286,186 306,183 311,195 C314,206 296,210 285,203 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="306" cy="188" r="6" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M312,188 L319,190" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M296,209 L296,222 M304,209 L304,222" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(300, 240, '鵽：鼠脚無後指', 9, ZHE, 'middle')]
    s += [T(410, 100, '屋：舍也、具也、止也；剭：鄭玄注周禮云剭誅', 9, INK)]
    s += [T(410, 124, '獨：犬相得而鬬也，犬為獨；瀆：江河淮濟為四瀆', 9, ZHE)]
    s += [T(410, 148, '禄：俸也、善也、福也、錄也；麓：林屬於山曰麓', 9, ZHE)]
    s += [T(410, 172, '木，冒也，冒地而生；目，默也，默而內識也', 9, ZHE)]
    s += [T(410, 196, '伏：釋名曰伏者何，金氣伏藏之日，金畏火故三伏皆庚', 9, FADE)]
    s += [T(410, 220, '鞠：蹋鞠以革為之，今通謂之毬子', 9, FADE)]
    s += [T(410, 244, '宿：止也；左傳一宿為舍，再宿為信', 9, FADE)]
    s += [T(410, 268, '竹：冬生草，象葉下垂；塾：門側堂', 9, FADE)]
    s += concl(344, '屋者，非室之謂，乃所止而覆焉者之謂也')
    s += seal()
    return s


def f180():
    """180 沃：三畦田与一道水，旁一小梏。"""
    s, _ = title_block('廣韻卷五　沃第二　與燭同用')
    # 三畦
    for x in (150, 216, 282):
        s += [R(x, 168, 60, 72, 1.2, INK)]
        for k in (1, 2):
            s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.5"/>' % (x + 4, 168 + k * 24, x + 56, 168 + k * 24, FADE)]
    # 水自上来，入畦
    s += ['<path d="M120,120 C150,124 190,132 196,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M196,168 L196,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += ['<path d="M212,120 C240,128 268,140 276,168" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M276,168 L276,198" stroke="%s" stroke-width="1"/>' % ZHE]
    s += [T(158, 132, '水', 9, ZHE)]
    s += [T(190, 256, '沃：灌也', 10, ZHE, 'middle')]
    # 小梏：两环一杠（手械）
    s += ['<circle cx="196" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="214" cy="290" r="6" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<path d="M202,290 L208,290" stroke="%s" stroke-width="1.4"/>' % INK]
    s += [T(236, 292, '梏，紂所作也', 9, INK)]
    s += [T(410, 100, '沃：灌也，説文作沃之正體；鋈：白金', 9, INK)]
    s += [T(410, 124, '毒：痛也、害也、苦也、憎也、厚也；害人之草，往往而生', 9, ZHE)]
    s += [T(410, 148, '酷：虐也，説文酒味厚也；嚳：帝嚳高辛氏，急告之甚也', 9, ZHE)]
    s += [T(410, 172, '篤：説文曰馬行頓遲；竺：厚也；督：率也、正也、勸也、察也', 9, ZHE)]
    s += [T(410, 196, '梏：手械，紂所作也；牿：牛馬牢也', 9, FADE)]
    s += [T(410, 220, '告：告上曰告，發下曰誥；郜：國名', 9, FADE)]
    s += [T(410, 244, '褥：小兒衣；耨：釋典云阿耨；傉：庫傉官氏', 9, FADE)]
    s += [T(410, 268, '鵠：鳥名；㿥：鳥白也；翯：鳥肥澤；隺：高也', 9, FADE)]
    s += concl(344, '沃者，非灌之謂，乃灌之而使肥厚之謂也')
    s += seal()
    return s


def f181():
    """181 燭：一支烛，焰外三弧；旁一玉璧、一点铜屑。"""
    s, _ = title_block('廣韻卷五　燭第三　與沃同用')
    # 铜盘座
    s += ['<path d="M206,250 L294,250 L286,264 L214,264 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    # 柱
    s += ['<path d="M250,250 L250,206" stroke="%s" stroke-width="2"/>' % INK]
    s += ['<path d="M236,206 L264,206 L264,198 L236,198 Z" stroke="%s" stroke-width="1"/>' % ZHE]
    # 焰
    s += ['<path d="M250,198 C238,182 244,166 250,158 C256,166 262,182 250,198 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    # 光：八道放射短线（自焰心向外）
    for k, (dx, dy) in enumerate(((1, -1), (-1, -1), (1, 1), (-1, 1), (0, -1), (0, 1), (1, 0), (-1, 0))):
        d = ((dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / d, dy / d
        x0, y0 = 250 + ux * 30, 172 + uy * 30
        x1, y1 = 250 + ux * 44, 172 + uy * 44
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (x0, y0, x1, y1, FADE)]
    s += [T(250, 288, '燭：燈燭也', 10, ZHE, 'middle')]
    # 玉璧（中孔）
    s += ['<circle cx="150" cy="212" r="16" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
    s += ['<circle cx="150" cy="212" r="5" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(150, 250, '玉', 9, INK, 'middle')]
    # 铜屑一点
    s += [DOT(330, 236, 2)]
    s += [T(346, 240, '鋊', 9, FADE)]
    s += [T(410, 100, '燭：燈燭也；屬：付也、足也、會也；矚：視也；囑：託也', 9, INK)]
    s += [T(410, 124, '玉：燥不輕、濕不重，君子寶之；烈火燒之不熱者，真玉也', 9, ZHE)]
    s += [T(410, 148, '獄：从㹜从言，二犬所以守也，臯陶所造', 9, ZHE)]
    s += [T(410, 172, '蜀：説文葵中蟲也；蠶與蜀相類，而愛憎異', 9, ZHE)]
    s += [T(410, 196, '輂：禹所乘直轅車；拲：兩手共梏', 9, FADE)]
    s += [T(410, 220, '谷：水注谿曰谷，泉出通川為谷', 9, FADE)]
    s += [T(410, 244, '鋊：銅屑，漢書曰磨錢取鋊；束：縛也，晉有束晳', 9, FADE)]
    s += [T(410, 268, '俗：説文習也；蓐：陳草復生；䪁：絡牛頭', 9, FADE)]
    s += concl(344, '燭者，非火之謂，乃以火照人之所不見者之謂也')
    s += seal()
    return s


def f182():
    """182 覺：一只睁开的眼，下土一墣，左二玉相合为珏。"""
    s, _ = title_block('廣韻卷五　覺第四　獨用')
    # 眼形
    s += ['<path d="M168,176 C196,148 236,148 264,176 C236,204 196,204 168,176 Z" stroke="%s" stroke-width="1.8" fill="none"/>' % INK]
    s += ['<circle cx="216" cy="176" r="11" fill="none" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += [DOT(216, 176, 3)]
    # 上下睫
    s += ['<path d="M170,172 C196,144 236,144 262,172" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M170,180 C196,208 236,208 262,180" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    # 三方射光
    for dx, dy in ((-1, -1.6), (0, -2.0), (1, -1.6)):
        s += ['<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8"/>' % (216 + dx * 22, 176 + dy * 12, 216 + dx * 32, 176 + dy * 18, FADE)]
    s += [T(216, 240, '覺：寤也，明也', 10, ZHE, 'middle')]
    # 一墣之土
    s += ['<path d="M176,278 L196,266 L236,266 L256,278" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(216, 292, '墣', 9, INK, 'middle')]
    # 二玉相合为珏
    s += ['<circle cx="318" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="342" cy="262" r="12" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(330, 292, '珏', 9, ZHE, 'middle')]
    s += [T(410, 100, '覺：曉也、大也、明也、寤也、知也', 9, INK)]
    s += [T(410, 124, '角：獸角也，又角抵戲，亦大角軍器；徐廣曰角出羌胡，以驚中國之馬', 9, ZHE)]
    s += [T(410, 148, '學：説文與斆同，覺悟也；斆今音效', 9, ZHE)]
    s += [T(410, 172, '鷽：山鵲，赤喙長尾，知來而不知往', 9, ZHE)]
    s += [T(410, 196, '朔：月一日，又幽朔也；命和叔宅朔方', 9, FADE)]
    s += [T(410, 220, '墣：塊也；淮南子曰水勝土也，非以一墣塞江', 9, FADE)]
    s += [T(410, 244, '珏：二玉相合為一珏；梏：直也；剭：刑也', 9, FADE)]
    s += [T(410, 268, '雹：説文曰雨冰也；汋：井一有水一無水為瀱汋', 9, FADE)]
    s += concl(344, '覺者，非知之謂，乃自寐而寤之謂也')
    s += seal()
    return s


def f183():
    """183 質：一券剖为二（长曰劕短曰劑），下桎一双环，右一小室。"""
    s, _ = title_block('廣韻卷五　質第五　術櫛通用')
    # 左半券（长）
    s += ['<path d="M148,146 L228,146 L228,232 L148,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M148,168 L164,168 M148,190 L164,190 M148,212 L164,212" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(188, 254, '劕', 9, ZHE, 'middle')]
    # 右半券（短）
    s += ['<path d="M244,164 L300,164 L300,232 L244,232 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M244,186 L260,186 M244,208 L260,208" stroke="%s" stroke-width="0.8"/>' % INK]
    s += [T(272, 254, '劑', 9, ZHE, 'middle')]
    s += [T(224, 126, '長曰劕　短曰劑', 9, FADE, 'middle')]
    # 桎：二环相贯
    s += ['<circle cx="188" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += ['<circle cx="204" cy="290" r="7" fill="none" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(226, 292, '桎，在足', 9, INK)]
    # 小室
    s += ['<path d="M296,240 L336,218 L376,240" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M304,240 L304,284 L368,284 L368,240" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M328,284 L328,262" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(336, 302, '室，實也', 9, ZHE, 'middle')]
    s += [T(410, 100, '質：朴也、主也、信也、平也、謹也、正也', 9, INK)]
    s += [T(410, 124, '劕：劕劑，劵也；長曰劕，短曰劑，禮作質劑', 9, ZHE)]
    s += [T(410, 148, '桎：桎梏，在足曰桎；櫍：椹，行刑用斧櫍', 9, ZHE)]
    s += [T(410, 172, '日：説文實也，太陽精不虧；實：滿也，誠也', 9, ZHE)]
    s += [T(410, 196, '室：釋名云室，實也，人物實滿其中', 9, ZHE)]
    s += [T(410, 220, '筆：秦蒙恬所造；爾雅云不律謂之筆', 9, FADE)]
    s += [T(410, 244, '嫉：楚詞注云害賢曰嫉，害色曰妬', 9, FADE)]
    s += [T(410, 268, '蹕：出稱警，入言䟆，止行人；韠：其頸五寸', 9, FADE)]
    s += concl(344, '質者，非樸之謂，乃有物以為信之謂也')
    s += seal()
    return s


def f184():
    """184 術：一片邑（两列庐舍，中一道直贯），右一枝笔、一支律管。"""
    s, _ = title_block('廣韻卷五　術第六　與質通')
    # 邑：左右两列庐舍
    for yy in (140, 172, 204):
        s += [R(150, yy, 34, 22, 1.0, INK)]
        s += [R(216, yy, 34, 22, 1.0, INK)]
    # 邑中道
    s += ['<path d="M196,132 L196,246" stroke="%s" stroke-width="2"/>' % ZHE]
    s += ['<path d="M196,246 L200,254 M196,246 L192,254" stroke="%s" stroke-width="0.8"/>' % ZHE]
    s += [T(196, 268, '術：邑中道也', 10, ZHE, 'middle')]
    # 笔（聿）
    s += ['<path d="M268,140 L268,208" stroke="%s" stroke-width="2.4"/>' % INK]
    s += ['<path d="M268,208 L268,224" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M264,224 L272,224 L270,236 L266,236 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(268, 252, '聿', 9, INK, 'middle')]
    # 律管六孔（竹管轮廓＋六孔）
    s += [R(310, 178, 14, 62, 1.2, FADE)]
    for k in range(6):
        s += ['<circle cx="317" cy="%d" r="2.2" fill="none" stroke="%s" stroke-width="0.8"/>' % (188 + k * 9, INK)]
    s += [T(317, 256, '律', 9, INK, 'middle')]
    s += [T(410, 100, '術：技術；説文邑中道也，又姓', 9, INK)]
    s += [T(410, 124, '述：著述也，説文循也；秫：穀名', 9, ZHE)]
    s += [T(410, 148, '聿：説文曰所以書也；楚謂之聿，吳謂之不律，秦謂之筆', 9, ZHE)]
    s += [T(410, 172, '律：律吕，又律法也；膟：腸間脂，血祭肉也', 9, ZHE)]
    s += [T(410, 196, '戌：爾雅太歲在戌曰閹茂，又滅也；恤：憂也', 9, FADE)]
    s += [T(410, 220, '黜：貶下也，亦作絀；怵：怵惕；㤕：憂心', 9, FADE)]
    s += [T(410, 244, '潏：小沚曰坻，人所為潏，謂人力所作', 9, FADE)]
    s += [T(410, 268, '焌：火燒，亦火滅也；出：進也、見也、遠也', 9, FADE)]
    s += concl(344, '術者，非技之謂，乃邑中之道、人之所以由之者也')
    s += seal()
    return s


def f185():
    """185 櫛：一柄梳十六齿，右一瑟五弦，下一点碧玉。"""
    s, _ = title_block('廣韻卷五　櫛第七　與質通')
    # 梳：横背＋竖齿
    s += ['<path d="M112,164 L192,164" stroke="%s" stroke-width="5"/>' % INK]
    for k in range(16):
        s += [L(116 + k * 5, 164, 116 + k * 5, 196, 0.9, INK)]
    s += [T(152, 236, '櫛：梳也', 10, ZHE, 'middle')]
    # 瑟：身＋五弦
    s += [R(242, 140, 70, 62, 1.4, INK)]
    for k in range(5):
        s += [L(248, 146 + k * 12, 306, 146 + k * 12, 0.8, ZHE)]
    s += [T(277, 236, '瑟：庖犧作', 10, ZHE, 'middle')]
    # 碧玉
    s += ['<path d="M368,160 L390,178 L368,196 L346,178 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += ['<path d="M348,178 L388,178 M368,162 L368,194" stroke="%s" stroke-width="0.7"/>' % ZHE]
    s += [T(368, 236, '璱：其色碧', 10, ZHE, 'middle')]
    s += [T(410, 100, '櫛：梳也；楖：上同', 9, INK)]
    s += [T(410, 124, '瀄：瀄汨，水聲；䄶：禾重生', 9, ZHE)]
    s += [T(410, 148, '瑟：樂器；世本庖犧作瑟', 9, ZHE)]
    s += [T(410, 172, '璱：玉鮮絜皃，其色碧也', 9, ZHE)]
    s += [T(410, 196, '蝨：蟣蝨，俗作虱；飋䫻，風也', 9, FADE)]
    s += [T(410, 220, '蟋：蟋蟀，又音悉；擳：挃擳', 9, FADE)]
    s += [T(410, 244, '崱瑟切戶一字，訓齒聲', 9, FADE)]
    s += concl(344, '櫛者，非器之謂，乃以齒相比、使亂者就理之謂也')
    s += seal()
    return s


def f186():
    """186 物：杂帛旗、牵牛、木丛。"""
    s, _ = title_block('廣韻卷五　物第八　獨用')
    # 旗：杆＋三色幅
    s += ['<path d="M150,120 L150,232" stroke="%s" stroke-width="2.2"/>' % INK]
    s += ['<path d="M150,124 L150,158 L206,158 L206,124 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M150,158 L150,192 L206,192 L206,158 Z" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += ['<path d="M150,192 L150,226 L206,226 L206,192 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(178, 246, '物：雜帛為物', 9, ZHE, 'middle')]
    # 牛（侧视：身、头、角、四足）
    s += ['<path d="M252,202 A12,9 0 1,0 252,220 A12,9 0 1,0 252,202 Z" stroke="%s" stroke-width="0" fill="none"/>' % INK]
    s += [R(242, 200, 34, 18, 1.2, INK)]
    s += [R(234, 198, 10, 12, 1.2, INK)]
    s += ['<path d="M236,198 L230,188 M240,198 L244,186" stroke="%s" stroke-width="1.1"/>' % INK]
    s += ['<path d="M246,218 L246,234 M256,218 L256,234 M266,218 L266,234 M274,216 L274,232" stroke="%s" stroke-width="1"/>' % INK]
    s += [T(256, 252, '天地之數起於牽牛', 9, INK, 'middle')]
    # 木丛（鬱）
    s += ['<path d="M330,232 L330,196 M330,210 L318,198 M330,210 L342,198" stroke="%s" stroke-width="1.4"/>' % ZHE]
    s += ['<path d="M330,196 L322,180 M330,196 L338,180 M330,196 L330,176" stroke="%s" stroke-width="1.1"/>' % ZHE]
    s += [T(330, 252, '鬱：木叢生者', 9, ZHE, 'middle')]
    s += [T(410, 100, '物：萬物也，又旗名；周禮雜帛為物', 9, INK)]
    s += [T(410, 124, '説文：牛為大物，天地之數起於牽牛', 9, ZHE)]
    s += [T(410, 148, '勿：州里所建旗也，故遽稱勿勿', 9, ZHE)]
    s += [T(410, 172, '弗：説文撟也；巿：天子朱巿，諸侯赤巿', 9, ZHE)]
    s += [T(410, 196, '鬱：香草，又氣也、長也、幽也、滯也', 9, FADE)]
    s += [T(410, 220, '厥：夏曰獯鬻，殷曰鬼方，周曰獫狁，漢曰匈奴', 9, FADE)]
    s += [T(410, 244, '佛：漢明帝夢神人，身有日光，飛在殿前', 9, FADE)]
    s += concl(344, '物者，非器之謂，乃以色別之旗、以牛計之數者也')
    s += seal()
    return s


def f187():
    """187 迄：径到门（至），门下干涸河床，右一香草。"""
    s, _ = title_block('廣韻卷五　迄第九　獨用')
    # 径（几条短横线往门）
    for k in range(4):
        s += [L(120 + k * 22, 232, 130 + k * 22, 232, 1.2, FADE)]
    # 门（至）
    s += ['<path d="M228,140 L228,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M228,140 L286,140 L286,232" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M240,160 L274,160 L274,232" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += [T(257, 250, '迄：至也', 10, ZHE, 'middle')]
    # 干涸河床
    s += ['<path d="M120,276 L300,276 L300,292 L120,292 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M140,284 L170,282 M200,286 L232,283 M256,285 L284,283" stroke="%s" stroke-width="0.8"/>' % FADE]
    s += [T(300, 268, '汔：水涸盡', 9, INK, 'end')]
    # 香草
    s += ['<path d="M346,250 L346,206 M346,222 L336,212 M346,222 L356,212 M346,206 L346,194" stroke="%s" stroke-width="1.3"/>' % ZHE]
    s += [T(346, 268, '䒗：藒車，香草', 9, ZHE, 'middle')]
    s += [T(410, 100, '迄：爾雅云，至也；汔：水涸盡', 9, INK)]
    s += [T(410, 124, '訖：止也；吃：語難；扢：摩也', 9, ZHE)]
    s += [T(410, 148, '釳：乘輿馬上插翟尾曰防釳，廣三寸', 9, ZHE)]
    s += [T(410, 172, '肸：肸蠁；忔：喜也；䛥：語瞋聲', 9, ZHE)]
    s += [T(410, 196, '疙：癡皃；屹：屹崪，山皃；圪：高土', 9, FADE)]
    s += [T(410, 220, '乞：說文本作气，通為乞取之乞', 9, FADE)]
    s += [T(410, 244, '契：契丹夷名，出字林', 9, FADE)]
    s += concl(344, '迄者，非行之所止，乃至之謂也')
    s += seal()
    return s


def f188():
    """188 月：月、阙（中空为道）、尺。"""
    s, _ = title_block('廣韻卷五　月第十　與沒同用')
    # 月（弦月）
    s += ['<path d="M150,138 A34,34 0 1,0 150,206 A26,26 0 1,1 150,138 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(150, 232, '水精為月', 9, ZHE, 'middle')]
    # 阙：两柱中空
    s += ['<path d="M226,140 L226,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M300,140 L300,226" stroke="%s" stroke-width="2" fill="none"/>' % INK]
    s += ['<path d="M226,140 L300,140" stroke="%s" stroke-width="1.2" fill="none"/>' % FADE]
    s += [T(263, 248, '闕：中央闕然為道', 9, ZHE, 'middle')]
    # 尺（竖置）
    s += [R(336, 150, 12, 76, 1.2, INK)]
    for k in range(7):
        s += [L(336, 158 + k * 10, 326, 158 + k * 10, 0.9, INK)]
    s += [T(342, 240, '月者，尺也', 9, ZHE, 'middle')]
    s += [T(410, 100, '月：范子計然云月者尺也，尺者紀度而成數', 9, INK)]
    s += [T(410, 124, '刖：斷足刑也；抈：折也；軏：車轅端曲木', 9, ZHE)]
    s += [T(410, 148, '伐：征也，斬木也，自矜曰伐；閥閱自序', 9, ZHE)]
    s += [T(410, 172, '罰：网言為詈，刀詈為罰，罚之言网陷于害', 9, ZHE)]
    s += [T(410, 196, '越：説文度也，亦吳越；戉：大斧，又作鉞', 9, FADE)]
    s += [T(410, 220, '蟨：為蛩蛩取食，蛩蛩負之而走', 9, FADE)]
    s += [T(410, 244, '碣：碣石海中山名，今為碑碣字，李斯造', 9, FADE)]
    s += concl(344, '月者，尺也、紀度而成數者也')
    s += seal()
    return s


def f189():
    """189 沒：石沉水、笏板、穴口。"""
    s, _ = title_block('廣韻卷五　沒第十一　與月同用')
    # 水线与沉石
    s += ['<path d="M110,168 L206,168" stroke="%s" stroke-width="1" fill="none"/>' % FADE]
    s += ['<path d="M116,180 L200,180 M126,192 L190,192" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += ['<path d="M148,186 L164,186 L170,198 L148,206 L138,196 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(158, 232, '沒：沈也', 9, ZHE, 'middle')]
    # 笏板（窄长条）
    s += [R(226, 138, 26, 86, 1.4, INK)]
    s += ['<path d="M231,152 L247,152 M231,166 L247,166 M231,212 L247,212" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(241, 240, '笏：手板', 9, ZHE, 'middle')]
    # 穴口
    s += ['<path d="M290,152 L368,152" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += ['<path d="M300,152 A26,15 0 0,0 352,152" stroke="%s" stroke-width="1.6" fill="none"/>' % INK]
    s += ['<path d="M306,152 L306,161 M316,152 L316,163 M336,152 L336,163 M346,152 L346,161" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += [T(326, 240, '突：犬从穴中暫出', 9, ZHE, 'middle')]
    s += [T(410, 100, '沒：沈也；殁：死也，説文終也', 9, INK)]
    s += [T(410, 124, '骨：説文肉之覈也；滑：滑稽，謂俳諧也', 9, ZHE)]
    s += [T(410, 148, '勃：卒也，又姓；浡：浡然興作', 9, ZHE)]
    s += [T(410, 172, '突：犬从穴中暫出也，一曰滑也', 9, ZHE)]
    s += [T(410, 196, '鼵：鳥鼠同穴，其鳥曰䳜，其鼠曰鼵', 9, FADE)]
    s += [T(410, 220, '忽：十蠶為一忽，十忽為一絲', 9, FADE)]
    s += [T(410, 244, '紇：絲下也，又孔子父名', 9, FADE)]
    s += concl(344, '沒者，非死之謂，乃沉而入焉之謂也')
    s += seal()
    return s


def f190():
    """190 曷：葛藤、短褐、鶡鸟。"""
    s, _ = title_block('廣韻卷五　曷第十二　與末同用')
    # 葛：藤蔓缠木
    s += ['<path d="M136,232 L136,150" stroke="%s" stroke-width="3" fill="none"/>' % FADE]
    s += ['<path d="M136,180 C160,168 166,200 188,188" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M136,206 C158,196 164,224 184,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M160,172 L156,164 M166,190 L172,182 M158,214 L152,206 M170,222 L176,232" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(160, 246, '葛：葛藟', 9, ZHE, 'middle')]
    # 短褐
    s += ['<path d="M232,166 L232,232 L276,232 L276,166 L262,158 L246,158 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M246,158 L254,174 L262,158" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += ['<path d="M232,166 L222,190 M276,166 L286,190" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [T(254, 246, '褐：編枲為衣', 9, ZHE, 'middle')]
    # 鶡
    s += ['<path d="M320,200 C320,182 348,180 352,196 C355,210 338,220 322,216 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="356" cy="186" r="7" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M363,184 L372,182" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M353,179 L350,172" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M342,216 L342,230 M350,216 L350,230" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(341, 246, '鶡：鬬至死', 9, ZHE, 'middle')]
    s += [T(410, 100, '曷：何也；褐：説文編枲襪也，一曰短衣', 9, INK)]
    s += [T(410, 124, '蝎：蝤蠐蝎，又曰蝎桑蟲；毼：毛布', 9, ZHE)]
    s += [T(410, 148, '鶡：鳥似雞，鬬至死；骱：骨堅', 9, ZHE)]
    s += [T(410, 172, '妲：妲己，紂妃；狚：似狼而赤，出山海經', 9, ZHE)]
    s += [T(410, 196, '遏：遮也、絶也、止也；閼：止也，塞也', 9, FADE)]
    s += [T(410, 220, '歺：説文骨之殘也，凡从歺者今亦作歹', 9, FADE)]
    s += [T(410, 244, '薩：菩，普也；薩，濟也，能普濟衆生', 9, FADE)]
    s += concl(344, '曷者何也；葛可績而為布、編而為褐')
    s += seal()
    return s


def f191():
    """191 末：木上（梢）、撮（一把黍）、无云之日（旱魃）。"""
    s, _ = title_block('廣韻卷五　末第十三　與曷同用')
    # 木：干与梢
    s += ['<path d="M150,240 L150,150" stroke="%s" stroke-width="3" fill="none"/>' % INK]
    s += ['<path d="M150,196 L134,178 M150,196 L166,178" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += ['<path d="M150,150 L142,138 M150,150 L158,138 M150,150 L150,132" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += [T(150, 258, '末：木上也', 9, ZHE, 'middle')]
    # 撮：一把黍
    s += ['<path d="M228,214 C236,190 252,190 260,214" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += ['<path d="M228,214 L260,214" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE]
    for k in range(6):
        s += ['<circle cx="%d" cy="%d" r="1.4" stroke="%s" stroke-width="0.7" fill="none"/>' % (236 + (k % 3) * 7, 204 - (k // 3) * 6, INK)]
    s += [T(245, 258, '撮：四圭為撮', 9, ZHE, 'middle')]
    # 日（无云）
    s += ['<circle cx="320" cy="196" r="24" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    for k in range(8):
        pass
    s += ['<path d="M320,164 L320,156 M320,228 L320,236 M288,196 L280,196 M352,196 L360,196" stroke="%s" stroke-width="1" fill="none"/>' % ZHE]
    s += [T(320, 258, '魃：所居天不雨', 9, ZHE, 'middle')]
    s += [T(410, 100, '末：木上也，無也，弱也，遠也，端也', 9, INK)]
    s += [T(410, 124, '撥：理也，絶也，除也；鉢：亦作盋，食器', 9, ZHE)]
    s += [T(410, 148, '括：檢也，結也，至也；闊：廣也，遠也，疏也', 9, ZHE)]
    s += [T(410, 172, '奪：左傳曰一與一奪；敓：强取，古奪字', 9, ZHE)]
    s += [T(410, 196, '撮：六十四黍為圭，四圭為撮；襊：緇布冠', 9, FADE)]
    s += [T(410, 220, '妭：秃無髮，所居之處天不雨；魃：旱魃', 9, FADE)]
    s += [T(410, 244, '胈：夏禹治水，腓無胈，脛無毛', 9, FADE)]
    s += concl(344, '末者木之上也；撮者六十四黍為圭、四圭為撮')
    s += seal()
    return s


def f192():
    """192 黠：编札、井穴、豽（似狸无前足）。"""
    s, _ = title_block('廣韻卷五　黠第十四　與鎋同用')
    # 编札：数枚竖简以二绳相编
    for k in range(6):
        s += [L(126 + k * 10, 140, 126 + k * 10, 210, 1.2, INK)]
    s += [L(122, 160, 178, 160, 0.9, ZHE)]
    s += [L(122, 192, 178, 192, 0.9, ZHE)]
    s += [T(150, 232, '札：編之如櫛', 9, ZHE, 'middle')]
    # 井穴（地面开口，内有深度线）
    s += [L(200, 190, 258, 190, 1.0, FADE)]
    s += [R(212, 158, 34, 32, 1.4, INK)]
    s += [L(216, 164, 216, 184, 0.7, FADE), L(228, 162, 228, 186, 0.7, FADE), L(240, 164, 240, 184, 0.7, FADE)]
    s += [T(228, 232, '窡：穴中見', 9, ZHE, 'middle')]
    # 豽：小兽
    s += ['<path d="M292,200 C300,194 312,194 314,204 C316,214 300,218 292,210 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="294" cy="195" r="5.5" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M291,192 L287,187 M297,192 L301,187" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M302,216 L302,228 M310,216 L310,228" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(304, 236, '豽：善捕鼠', 9, ZHE, 'middle')]
    s += [T(410, 100, '黠：黠慧也，又堅黑也', 9, INK)]
    s += [T(410, 124, '札：釋名云札，櫛也，編之如櫛齒相比也', 9, ZHE)]
    s += [T(410, 148, '拔：拔擢，又盡也；劼：用力，又固也、慎也', 9, ZHE)]
    s += [T(410, 172, '滑：利也；猾：狡猾，書傳云猾，亂也', 9, ZHE)]
    s += [T(410, 196, '察：説文察，覆也；詧：言微親詧也', 9, FADE)]
    s += [T(410, 220, '劀：刮去惡瘡肉也，周禮劀殺之齊', 9, FADE)]
    s += [T(410, 244, '豽：似狸，蒼黑，無前足，善捕鼠', 9, FADE)]
    s += concl(344, '黠者慧而堅黑；札者編之如櫛、齒齒相比')
    s += seal()
    return s


def f193():
    """193 鎋：轴端销、缺口器、鵽鸟。"""
    s, _ = title_block('廣韻卷五　鎋第十五　與黠同用')
    # 轴与毂、端销
    s += [L(118, 174, 186, 174, 2.0, INK)]              # 轴
    s += [R(140, 146, 26, 56, 1.2, FADE)]                # 毂
    s += ['<path d="M170,160 L182,160 L182,188 L170,188 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE]
    s += [T(176, 236, '鎋：車軸頭鐵', 9, ZHE, 'middle')]
    # 缺口器（齾）：碗口崩缺
    s += ['<path d="M210,184 L220,184 L226,194 L232,184 L242,184 C242,202 234,208 226,208 C218,208 210,202 210,184" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [T(228, 236, '齾：器缺', 9, ZHE, 'middle')]
    # 鵽（似鸽，鼠脚无后指）
    s += ['<path d="M286,196 C294,182 316,182 318,194 C320,208 298,212 288,204 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="292" cy="188" r="6" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M286,185 L281,182" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += ['<path d="M300,210 L300,224 M312,210 L312,224" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(302, 240, '鵽：鼠脚無後指', 9, ZHE, 'middle')]
    s += [T(410, 100, '鎋：車軸頭鐵；舝·轄：上同', 9, INK)]
    s += [T(410, 124, '轄：説文車聲也，一曰轄鍵也', 9, ZHE)]
    s += [T(410, 148, '齾：器缺；聐顡：無所聞也', 9, ZHE)]
    s += [T(410, 172, '枯鎋切：木虎，止樂器，亦名敔', 9, ZHE)]
    s += [T(410, 196, '瞎：一目盲；㔠㔠：力作之聲', 9, FADE)]
    s += [T(410, 220, '鵽：大如鴿，似雌雉，鼠脚無後指，憨急群飛', 9, FADE)]
    s += [T(410, 244, '錣：策端有鐵；鴰：鳥毛逆，九尾', 9, FADE)]
    s += concl(344, '鎋者貫轂而制；瞎者損目而存其一')
    s += seal()
    return s


def f194():
    """194 屑：佩玦有缺、竹节、啮铁之兽。"""
    s, _ = title_block('廣韻卷五　屑第十六　與薛同用')
    # 玉玦：环而有缺（自右下缺口起，绕行一周）
    s += ['<path d="M163,164 A22,22 0 1 0 174,174" stroke="%s" stroke-width="2.0" fill="none"/>' % INK]
    s += ['<path d="M166,166 L172,172" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE]
    s += [T(154, 236, '玦：環而有缺', 9, ZHE, 'middle')]
    # 竹约（一节复一节）
    s += [R(216, 146, 18, 62, 1.2, INK)]
    s += [R(213, 161, 24, 5, 1.0, ZHE), R(213, 183, 24, 5, 1.0, ZHE)]
    s += [T(225, 240, '節：竹約也', 9, ZHE, 'middle')]
    # 啮铁之兽（牛形）
    s += ['<path d="M286,204 C284,190 306,186 318,190 C324,196 322,208 310,212 L296,212 C290,212 286,210 286,204" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M284,196 L280,186 M292,190 L294,182" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += ['<path d="M298,212 L298,228 M310,212 L310,228" stroke="%s" stroke-width="1" fill="none"/>' % INK]
    s += [T(302, 240, '齧鐵：大如水牛', 9, ZHE, 'middle')]
    s += [T(410, 100, '屑：動作屑屑，又清也、敬也、顧也、勞也', 9, INK)]
    s += [T(410, 124, '玦：珮如環而有缺，逐臣賜玦，與之訣別', 9, ZHE)]
    s += [T(410, 148, '節：説文竹約也；瑞信之節由此出', 9, ZHE)]
    s += [T(410, 172, '鐵：説文黑金；齧鐵之獸，食鐵飲水', 9, ZHE)]
    s += [T(410, 196, '血：釋名血，穢也，出於肉，流而濊濊', 9, FADE)]
    s += [T(410, 220, '蔑：説文勞目無精也，人勞則蔑然', 9, FADE)]
    s += [T(410, 244, '鴂：春分鳴則衆芳生，秋分鳴則衆芳歇', 9, FADE)]
    s += concl(344, '屑者碎於動；玦者缺於環、與之訣別')
    s += seal()
    return s


def f195():
    """195 薛：阴凝为雪、剖版为列、梁上短柱为梲。"""
    s, _ = title_block('廣韻卷五　薛第十七　與屑同用')
    # 雪：绥绥然下（三片六出之形）
    for (cx, cy, r) in [(134, 162, 9), (158, 184, 7), (138, 202, 6)]:
        for k in range(3):
            ang = 0.5236 + k * 1.0472
            dx, dy = r * __import__('math').cos(ang), r * __import__('math').sin(ang)
            s += [L(int(cx - dx), int(cy - dy), int(cx + dx), int(cy + dy), 0.9, INK)]
    s += [L(118, 214, 176, 214, 0.8, FADE)]
    s += [T(146, 236, '雪：綏綏然下', 9, ZHE, 'middle')]
    # 剖版（列，分解也）
    s += [R(200, 152, 16, 56, 1.2, INK)]
    s += [R(222, 152, 16, 56, 1.2, INK)]
    s += [L(219, 146, 219, 216, 0.7, ZHE)]
    s += [T(219, 236, '列：説文分解', 9, ZHE, 'middle')]
    # 梲：梁上短柱
    s += [L(258, 200, 336, 200, 1.6, INK)]
    s += [R(292, 164, 12, 36, 1.2, INK)]
    s += [L(286, 164, 310, 164, 1.0, ZHE)]
    s += [T(296, 236, '梲：梁上楹', 9, ZHE, 'middle')]
    s += [T(410, 100, '薛：國名亦姓；説文作薛，草也', 9, INK)]
    s += [T(410, 124, '列：行次也、位序也；説文分解也', 9, ZHE)]
    s += [T(410, 148, '雪：元命包陰凝為雪；釋名雪，綏也', 9, ZHE)]
    s += [T(410, 172, '孼：庶子也，猶樹之有孼生', 9, ZHE)]
    s += [T(410, 196, '蠥：禽獸蟲蝗之怪謂之蠥', 9, FADE)]
    s += [T(410, 220, '鋝：十一銖二十五分之十三，重三鋝', 9, FADE)]
    s += [T(410, 244, '拙：不巧也；劣：弱也、鄙也、少也', 9, FADE)]
    s += concl(344, '薛者草而為國；列者分而成序')
    s += seal()
    return s


def f196():
    """196 藥：治病草药、三足玉爵、三孔之籥。"""
    s, _ = title_block('廣韻卷五　藥第十八　與鐸同用')
    # 药草：三叶一茎
    s += [L(148, 208, 148, 158, 1.4, INK)]
    s += ['<path d="M148,176 C138,172 132,164 134,152 C146,154 150,164 148,176" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M148,168 C158,164 164,156 162,144 C150,146 146,156 148,168" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M148,158 C144,148 146,140 152,136 C158,142 156,152 148,158" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE]
    s += [T(146, 232, '藥：治病草', 9, ZHE, 'middle')]
    # 爵：三足、流、尾、两柱
    s += ['<path d="M200,178 C200,196 226,196 226,178" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [L(198, 176, 200, 182, 1.2, ZHE)]
    s += [L(228, 176, 226, 182, 1.2, ZHE)]
    s += [L(204, 194, 200, 210, 1.2, INK), L(213, 196, 213, 212, 1.2, INK), L(222, 194, 226, 210, 1.2, INK)]
    s += [T(213, 234, '爵：享先王以玉爵', 9, ZHE, 'middle')]
    # 籥：如笛三孔
    s += [R(258, 168, 66, 10, 1.2, INK)]
    for k in range(3):
        s += [L(276 + k * 16, 168, 276 + k * 16, 178, 0.9, ZHE)]
    s += [T(290, 234, '籥：如笛三孔', 9, ZHE, 'middle')]
    s += [T(410, 100, '藥：説文治病草；禮云醫不三世不服其藥', 9, INK)]
    s += [T(410, 124, '爵：殷爵三等，周爵五等；三等法三光', 9, ZHE)]
    s += [T(410, 148, '爵禄者，人臣之銜轡也；量其識，盡其才', 9, ZHE)]
    s += [T(410, 172, '腳：釋名腳，卻也，坐時卻在後也', 9, ZHE)]
    s += [T(410, 196, '妁：説文酌也，斟酌二姓也', 9, FADE)]
    s += [T(410, 220, '矍：佳鳥欲逸走，从又持之，矍矍也', 9, FADE)]
    s += [T(410, 244, '溺：其水不勝鴻毛；鵲：知太歳之所在', 9, FADE)]
    s += concl(344, '藥者治病草；爵者殷三周五、法三光五行')
    s += seal()
    return s


def f197():
    """197 鐸：木铎、城郭、竹索渡水。"""
    s, _ = title_block('廣韻卷五　鐸第十九　與藥同用')
    # 木铎：鈴身＋木舌
    s += ['<path d="M132,164 C132,148 164,148 164,164 L162,186 L134,186 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK]
    s += [L(148, 148, 148, 140, 1.2, INK)]
    s += [L(140, 140, 156, 140, 1.0, ZHE)]
    s += [L(148, 186, 148, 200, 1.2, INK)]
    s += ['<circle cx="148" cy="204" r="4" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE]
    s += [T(148, 234, '鐸：金鈴木舌', 9, ZHE, 'middle')]
    # 城郭：内城＋外郭
    s += [R(206, 170, 22, 30, 1.2, INK)]
    s += ['<path d="M196,206 L196,170 L232,170 L232,206" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += [L(210, 200, 224, 200, 0.8, FADE)]
    s += [T(216, 234, '郭：廓落在城外', 9, ZHE, 'middle')]
    # 竹索渡水：两岸与一索
    s += [L(258, 196, 276, 196, 1.4, INK), L(320, 196, 338, 196, 1.4, INK)]
    s += ['<path d="M276,196 C290,206 306,206 320,196" stroke="%s" stroke-width="1.3" fill="none"/>' % ZHE]
    s += [L(258, 206, 276, 206, 0.8, FADE), L(320, 206, 338, 206, 0.8, FADE)]
    s += [T(298, 234, '笮：竹索渡水', 9, ZHE, 'middle')]
    s += [T(410, 100, '鐸：大鈴也，軍法用之；木鐸，金鈴木舌', 9, INK)]
    s += [T(410, 124, '釋名：鐸，度也，號令之限度也', 9, ZHE)]
    s += [T(410, 148, '落：草曰零，木曰落；又始也，宫室始成祭之', 9, ZHE)]
    s += [T(410, 172, '莫：説文日旦冥也，从日在茻中', 9, ZHE)]
    s += [T(410, 196, '咢：徒擊鼓謂之咢；噩：太歳在酉曰作噩', 9, FADE)]
    s += [T(410, 220, '酢：主答客曰酬，客報主人曰酢', 9, FADE)]
    s += [T(410, 244, '郭：釋名郭，廓也，廓落在城外也', 9, FADE)]
    s += concl(344, '鐸者號令之限度；落者草零木落、終而復始')
    s += seal()
    return s


def f198():
    """198 昔：尺、璧、舄。"""
    s, _ = title_block('廣韻卷五　昔第二十二　與麥同用')
    # 尺：竹尺十寸
    s += [R(112, 168, 76, 14, 1.2, INK)]
    for k in range(1, 10):
        x = 112 + k * 7.6
        s += [L(x, 168, x, 174, 0.7, FADE)]
    for k in range(0, 11, 5):
        x = 112 + k * 7.6
        s += [L(x, 166, x, 184, 1.0, ZHE)]
    s += [T(150, 200, '尺：十寸之度', 9, ZHE, 'middle')]
    s += [T(150, 214, '十粟一分，十分一寸', 8, FADE, 'middle')]
    # 璧：外圆内方
    s += ['<circle cx="250" cy="176" r="26" stroke="%s" stroke-width="1.3" fill="none"/>' % ZHE]
    s += ['<circle cx="250" cy="176" r="12" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE]
    s += [R(242, 168, 16, 16, 1.2, INK)]
    s += [T(250, 216, '璧：肉倍好', 9, ZHE, 'middle')]
    # 舄：履＋木底
    s += ['<path d="M322,168 L322,188 C322,196 330,198 342,198 L356,198 L356,188 L348,168 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [L(318, 198, 360, 198, 1.6, ZHE)]
    s += [L(320, 204, 358, 204, 1.0, ZHE)]
    s += [T(340, 224, '舄：木置履下', 9, ZHE, 'middle')]
    s += [T(410, 100, '昔：往也、始也；為一昔之期，明日也', 9, INK)]
    s += [T(410, 124, '説文作㫺，乾肉也', 9, ZHE)]
    s += [T(410, 148, '尺：家語布手知尺，舒肱知尋', 9, ZHE)]
    s += [T(410, 172, '説苑：十粟為一分，十分為寸，十寸為一尺', 9, ZHE)]
    s += [T(410, 196, '耤：帝耤千畮，古者使民如借，故謂之耤', 9, FADE)]
    s += [T(410, 220, '璧：外圖象天，内方象地；肉倍好謂之璧', 9, FADE)]
    s += [T(410, 244, '脊：釋名脊，積也，積續骨節脉絡上下也', 9, FADE)]
    s += concl(344, '昔以紀時，尺以紀度；時不可留，度不可亂')
    s += seal()
    return s



def f199():
    """199 麥：麥穗、簡冊、幘。"""
    s, _ = title_block('廣韻卷五　麥第二十一　與昔同用')
    # 麥穗
    s += [L(150, 214, 150, 150, 1.3, INK)]
    for k in range(5):
        y = 150 + k * 9
        s += ['<path d="M150,%d C140,%d 138,%d 150,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (y - 4, y - 2, y + 3, y + 4, ZHE)]
        s += ['<path d="M150,%d C160,%d 162,%d 150,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (y - 4, y - 2, y + 3, y + 4, ZHE)]
    s += [T(150, 234, '麥：金王而生', 9, ZHE, 'middle')]
    # 簡冊：一長一短札，中二編
    s += [R(212, 152, 8, 44, 1.1, INK), R(224, 160, 8, 36, 1.1, INK), R(236, 152, 8, 44, 1.1, INK)]
    s += [L(206, 168, 248, 168, 1.0, ZHE), L(206, 184, 248, 184, 1.0, ZHE)]
    s += [T(228, 234, '冊：札長短二編', 9, ZHE, 'middle')]
    # 幘：包髮之巾
    s += ['<path d="M300,190 C300,164 336,164 336,190 L336,196 L300,196 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [L(300, 182, 336, 182, 1.0, ZHE)]
    s += ['<path d="M300,178 C288,178 286,190 296,194" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE]
    s += [T(318, 234, '幘：髮有巾', 9, ZHE, 'middle')]
    s += [T(410, 100, '麥：白虎通云麥金也，金王而生，火王而死', 9, INK)]
    s += [T(410, 124, '脉：血理之分，表行體者；釋名脉幕也', 9, ZHE)]
    s += [T(410, 148, '策：釋名策，書教令於上，驅策諸下也', 9, ZHE)]
    s += [T(410, 172, '冊：象其札一長一短，中有二編之形', 9, ZHE)]
    s += [T(410, 196, '幘：古卑賤執事不冠者所服；髮有巾曰幘', 9, FADE)]
    s += [T(410, 220, '責：求也；債：負財——一字之引申', 9, FADE)]
    s += [T(410, 244, '戹：災也，説文隘也；搤：持也握也', 9, FADE)]
    s += concl(344, '麥以紀時，策以紀令；時以五行定，令以竹簡行')
    s += seal()
    return s



def f200():
    """200 錫：錫錠、壁垣、的（靶心）。"""
    s, _ = title_block('廣韻卷五　錫第二十三　獨用')
    # 錫錠：一臥一立，鉛錫成塊
    s += ['<path d="M130,190 L170,190 L170,200 L130,200 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % FADE]
    s += ['<path d="M136,190 L138,170 L162,170 L164,190" stroke="%s" stroke-width="1.3" fill="none"/>' % INK]
    s += [L(138, 178, 162, 178, 0.7, FADE)]
    s += [T(150, 218, '錫：賜也與也', 9, ZHE, 'middle')]
    s += [T(150, 232, '鉛錫之精為婢', 8, FADE, 'middle')]
    # 壁：磚垣三層，風自右來而折
    s += [R(206, 158, 46, 42, 1.2, INK)]
    for k in (1, 2):
        s += [L(206, 158 + 14 * k, 252, 158 + 14 * k, 0.8, FADE)]
    for k in range(3):
        s += [L(220, 158 + 14 * k, 220, 172 + 14 * k, 0.8, FADE)]
        s += [L(238, 158 + 14 * k, 238, 172 + 14 * k, 0.8, FADE)]
    s += ['<path d="M258,168 C266,168 268,176 274,176" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE]
    s += [T(228, 218, '壁：辟禦風寒', 9, ZHE, 'middle')]
    # 的：靶心
    s += ['<circle cx="318" cy="176" r="22" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<circle cx="318" cy="176" r="13" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE]
    s += [DOT(318, 176, 3, ZHE)]
    s += [T(318, 218, '的：指的又明', 9, ZHE, 'middle')]
    s += [T(410, 100, '錫：賜也、與也，亦鉛錫；又姓', 9, INK)]
    s += [T(410, 124, '玄中記：鉛錫之精為婢', 9, ZHE)]
    s += [T(410, 148, '壁：説文垣也；釋名壁，辟也，辟禦風寒也', 9, ZHE)]
    s += [T(410, 172, '的：指的，又明也；説文作的', 9, ZHE)]
    s += [T(410, 196, '厯：黄帝始造厯；世本容成造厯', 9, FADE)]
    s += [T(410, 220, '績：緝也、功業也、繼也、事也、成也', 9, FADE)]
    s += [T(410, 244, '鬲：鼎款足者，實五觳，斗二升曰觳', 9, FADE)]
    s += concl(344, '錫以賜名，壁以辟用；賜者與之，辟者禦之')
    s += seal()
    return s



def f201():
    """201 職：織機、稷穗、溝洫。"""
    s, _ = title_block('廣韻卷五　職第二十四　與德同用')
    # 織機：經線與緯線
    s += [R(122, 158, 44, 40, 1.1, INK)]
    for k in range(5):
        s += [L(122, 164 + k * 8, 166, 164 + k * 8, 0.7, FADE)]
    for k in range(4):
        s += [L(128 + k * 11, 158, 128 + k * 11, 198, 0.7, ZHE)]
    s += [T(144, 218, '織：作布帛總名', 9, ZHE, 'middle')]
    # 稷：禾穗
    s += [L(228, 200, 228, 158, 1.2, INK)]
    for k in range(6):
        s += ['<path d="M228,%d C220,%d 218,%d 228,%d" stroke="%s" stroke-width="0.8" fill="none"/>' % (152 + k * 7, 149 + k * 7, 154 + k * 7, 157 + k * 7, INK)]
        s += ['<path d="M228,%d C236,%d 238,%d 228,%d" stroke="%s" stroke-width="0.8" fill="none"/>' % (152 + k * 7, 149 + k * 7, 154 + k * 7, 157 + k * 7, INK)]
    s += [T(228, 218, '稷：五穀總名', 9, ZHE, 'middle')]
    # 溝洫：三畦兩溝
    for k in range(3):
        s += [L(276, 166 + k * 12, 340, 166 + k * 12, 1.1, INK)]
    for k in range(2):
        s += ['<path d="M288,172 L288,190" stroke="%s" stroke-width="0.8" stroke-dasharray="3,2" fill="none"/>' % FADE]
    s += [L(276, 168, 340, 168, 0.6, FADE)]
    s += [T(308, 218, '洫：溝通田間', 9, ZHE, 'middle')]
    s += [T(410, 100, '職：爾雅主也、常也；説文記微也', 9, INK)]
    s += [T(410, 124, '織：組織；説文作布帛總名', 9, ZHE)]
    s += [T(410, 148, '食：黄帝始有釜甑，火食之道成矣', 9, ZHE)]
    s += [T(410, 172, '嗇：收麥入倉，田夫曰嗇夫', 9, ZHE)]
    s += [T(410, 196, '稷：五穀之揔名；社稷，土穀之神', 9, FADE)]
    s += [T(410, 220, '極：中也、至也、終也、窮也；説文棟也', 9, FADE)]
    s += [T(410, 244, '洫：溝洫；閾：門限——皆界也', 9, FADE)]
    s += concl(344, '職以記微，嗇以藏實；記則不亂，藏則不匱')
    s += seal()
    return s



def f202():
    """202 德：心與足、墨錠與筆、蜮（三足含沙）。"""
    s, _ = title_block('廣韻卷五　德第二十五　與職同用')
    # 心
    s += ['<path d="M150,168 C140,156 122,160 124,174 C126,186 140,194 150,202 C160,194 174,186 176,174 C178,160 160,156 150,168 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    # 足印二
    for k, x in enumerate((136, 164)):
        s += [R(x - 5, 214, 10, 8, 0.9, ZHE)]
        s += [DOT(x, 208, 2, ZHE)]
    s += [T(150, 240, '德：惠也升也福也', 9, ZHE, 'middle')]
    # 墨錠與筆
    s += [R(212, 176, 30, 14, 1.2, INK)]
    s += [L(216, 190, 216, 208, 1.1, ZHE), L(240, 190, 240, 210, 0.9, FADE)]
    s += ['<path d="M256,208 L262,170 L266,170 L262,208 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += [T(236, 240, '墨：筆墨 墨翟 即墨', 9, ZHE, 'middle')]
    # 蜮：三足之蟲，含沙
    s += ['<path d="M304,186 C304,172 326,172 326,186 C326,198 304,198 304,186 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    for x in (310, 318, 326):
        s += [L(x, 198, x + 2, 206, 0.9, INK)]
    for k in range(3):
        s += [DOT(340 + k * 6, 174 + k * 7, 1.6, ZHE)]
    s += [T(318, 240, '蜮：含沙射人', 9, ZHE, 'middle')]
    s += [T(410, 100, '德：德行，又惠也、升也、福也；又州名', 9, INK)]
    s += [T(410, 124, '䙷，取也——德者，得也', 9, ZHE)]
    s += [T(410, 148, '或：不定也、疑也；國从或加囗，邦國也', 9, ZHE)]
    s += [T(410, 172, '勒：石虎諱勒，呼馬勒為轡', 9, ZHE)]
    s += [T(410, 196, '肋：釋名肋，勒也，所以檢勒五藏也', 9, FADE)]
    s += [T(410, 220, '墨：筆墨；又姓墨翟；又即墨縣名', 9, FADE)]
    s += [T(410, 244, '蜮：三足，以氣射害人；含沙射人', 9, FADE)]
    s += concl(344, '德以得成，或以域立；得則行之，域則國之')
    s += seal()
    return s



def f203():
    """203 緝：羣烏駐木、四井為邑、雛鳥數飛。"""
    s, _ = title_block('廣韻卷五　緝第二十六　獨用')
    # 集：木上三鳥
    s += [L(150, 206, 150, 158, 1.3, INK)]
    s += [L(150, 176, 130, 166, 0.9, INK), L(150, 184, 170, 172, 0.9, INK)]
    for x, y in ((150, 152), (128, 162), (172, 168)):
        s += ['<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="1.0" fill="none"/>' % (x - 6, y + 6, x - 10, y + 2, x - 3, y, x + 3, y, ZHE)]
        s += ['<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="1.0" fill="none"/>' % (x + 6, y + 6, x + 10, y + 2, x + 3, y, x - 3, y, ZHE)]
        s += [DOT(x, y - 2, 1.8, INK)]
    s += [T(150, 216, '集：羣烏駐木上', 9, ZHE, 'middle')]
    # 邑：井字四格＋口
    for k in range(2):
        s += [L(210, 168 + k * 18, 246, 168 + k * 18, 1.1, INK)]
        s += [L(210 + k * 18, 168, 210 + k * 18, 186, 1.1, INK)]
    s += [R(210, 168, 36, 18, 1.1, ZHE)]
    s += [L(228, 168, 228, 186, 1.1, INK), L(210, 177, 246, 177, 1.1, INK)]
    s += [T(228, 216, '邑：四井為邑', 9, ZHE, 'middle')]
    # 習：雛鳥振翅
    s += ['<circle cx="310" cy="178" r="5" stroke="%s" stroke-width="1.0" fill="none"/>' % INK]
    s += [L(315, 178, 322, 176, 0.9, INK)]
    s += [L(306, 184, 292, 172, 1.0, ZHE), L(314, 184, 328, 170, 1.0, ZHE)]
    s += [L(310, 190, 306, 200, 0.8, FADE), L(310, 190, 316, 200, 0.8, FADE)]
    s += [T(310, 216, '習：數飛也', 9, ZHE, 'middle')]
    s += [T(410, 100, '集：聚也、會也、就也、成也；字林羣烏駐木上', 9, INK)]
    s += [T(410, 124, '邑：周禮四井為邑；又縣邑', 9, ZHE)]
    s += [T(410, 148, '習：學也、因也；説文作習，數飛也', 9, ZHE)]
    s += [T(410, 172, '執：持也、操也、守也；説文捕辠人也', 9, ZHE)]
    s += [T(410, 196, '級：説文絲次序也；禮曰拾級聚足', 9, FADE)]
    s += [T(410, 220, '急：説文作㤂，褊也；泣：無聲出涕', 9, FADE)]
    s += [T(410, 244, '熠：熠燿螢火；孨：戢孨，聚皃', 9, FADE)]
    s += concl(344, '集以群聚，邑以井分；聚而不亂，分而不散')
    s += seal()
    return s



def f204():
    """204 合：盒、六合（六面）、帀（一匝）。"""
    s, _ = title_block('廣韻卷五　合第二十七　與盍同用')
    # 盒：盤與覆
    s += ['<path d="M124,192 L176,192 L170,202 L130,202 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += ['<path d="M126,192 C126,174 174,174 174,192" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE]
    s += [L(150, 174, 150, 168, 0.9, ZHE)]
    s += [T(150, 222, '盒：盤覆也', 9, ZHE, 'middle')]
    # 六合：立方三面
    s += ['<path d="M206,176 L232,164 L258,176 L232,188 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<path d="M206,176 L206,196 L232,208 L232,188" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<path d="M258,176 L258,196 L232,208" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += [T(232, 222, '六合：天地四方', 9, ZHE, 'middle')]
    # 帀：一匝之環繞方
    s += [R(302, 168, 26, 26, 1.0, FADE)]
    s += ['<circle cx="315" cy="181" r="24" stroke="%s" stroke-width="1.2" fill="none" stroke-dasharray="4,3"/>' % ZHE]
    s += [T(315, 222, '帀：遍也周也', 9, ZHE, 'middle')]
    s += [T(410, 100, '合：合同；亦器名；亦六合，天地四方對也', 9, INK)]
    s += [T(410, 124, '盒：盒盤，覆也', 9, ZHE)]
    s += [T(410, 148, '雜：説文五綵相合也；帀也、集也', 9, ZHE)]
    s += [T(410, 172, '帀：遍也、周也；匌：周帀也', 9, ZHE)]
    s += [T(410, 196, '閤：爾雅小閨謂之閤；㧁：閉户曰㧁', 9, FADE)]
    s += [T(410, 220, '沓：重也、合也；又語多沓沓也', 9, FADE)]
    s += [T(410, 244, '㬎：日中見絲；錔：器物錔頭', 9, FADE)]
    s += concl(344, '合以聚之，帀以周之；聚而不雜，周而不漏')
    s += seal()
    return s



def f205():
    """205 盍：苫蓋、榼（酒器）、塔（浮圖）。"""
    s, _ = title_block('廣韻卷五　盍第二十八　與合同用')
    # 蓋：苫蓋之頂
    s += ['<path d="M124,180 L150,158 L176,180" stroke="%s" stroke-width="1.3" fill="none"/>' % INK]
    for k in range(5):
        s += [L(132 + k * 9, 172 - k * 3, 138 + k * 9, 178 - k * 3, 0.7, FADE)]
    s += [L(126, 180, 174, 180, 1.0, ZHE)]
    s += [T(150, 204, '蓋：苫蓋也', 9, ZHE, 'middle')]
    s += [T(150, 218, '覆而蔽之', 8, FADE, 'middle')]
    # 榼：有蓋之壺
    s += ['<path d="M212,170 C212,192 240,192 240,170" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [L(210, 170, 242, 170, 1.2, ZHE)]
    s += [L(226, 170, 226, 162, 0.9, ZHE), L(220, 162, 232, 162, 0.9, ZHE)]
    s += [T(226, 204, '榼：酒器也', 9, ZHE, 'middle')]
    # 塔：浮圖三層
    s += [L(300, 200, 336, 200, 1.3, INK)]
    for k, w in enumerate((18, 13, 8)):
        y = 188 - k * 10
        s += [L(318 - w, y, 318 + w, y, 1.1, INK)]
        s += [L(318 - w, y, 318 - w + 3, y + 8, 0.8, FADE), L(318 + w, y, 318 + w - 3, y + 8, 0.8, FADE)]
    s += [L(318, 158, 318, 150, 1.0, ZHE)]
    s += [T(318, 222, '塔：浮圖也', 9, ZHE, 'middle')]
    s += [T(410, 100, '盍：何不也；説文作盇，覆也；爾雅合也', 9, INK)]
    s += [T(410, 124, '蓋：苫蓋；盦：覆葢——本韵覆義三見', 9, ZHE)]
    s += [T(410, 148, '闔：門扇也，一曰閉也；閘：閉門', 9, ZHE)]
    s += [T(410, 172, '塔：浮圖；鞳：鏜鞳，鐘聲', 9, ZHE)]
    s += [T(410, 196, '嗑：噬嗑，卦名；臘：臘蜡', 9, FADE)]
    s += [T(410, 220, '榼：酒器；笝：纜舟竹索', 9, FADE)]
    s += [T(410, 244, '囃：助舞聲；毾㲪：毛席', 9, FADE)]
    s += concl(344, '盍以覆之，闔以閉之；覆者蔽上，閉者守內')
    s += seal()
    return s



def f206():
    """206 陌：阡陌、宅（擇吉而營）、貘（食鐵獸）。"""
    s, _ = title_block('廣韻卷五　陌第二十　與麥昔同用')
    # 陌：田格与阡陌
    s += [L(112, 160, 172, 160, 1.2, ZHE), L(112, 200, 172, 200, 1.2, ZHE)]
    s += [L(112, 160, 112, 200, 1.0, ZHE), L(172, 160, 172, 200, 1.0, ZHE)]
    s += [L(112, 180, 172, 180, 0.7, FADE), L(142, 160, 142, 200, 0.7, FADE)]
    s += [T(142, 218, '陌：阡陌，東西為陌', 9, ZHE, 'middle')]
    # 宅：一屋
    s += ['<path d="M204,186 L224,168 L244,186" stroke="%s" stroke-width="1.2" fill="none"/>' % INK]
    s += [L(208, 186, 208, 206, 1.0, INK), L(240, 186, 240, 206, 1.0, INK)]
    s += [L(204, 206, 244, 206, 1.2, ZHE)]
    s += [T(224, 222, '宅：託也；擇也', 9, ZHE, 'middle')]
    # 貘：似熊之形
    s += ['<path d="M294,206 C292,196 296,190 304,190" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<path d="M340,206 C342,196 338,190 330,190" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<path d="M304,190 C304,172 328,170 330,190" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<path d="M308,174 L306,166 M326,174 L328,166" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE]
    s += [DOT(311, 182), DOT(323, 182)]
    s += [L(316, 190, 316, 196, 0.8, INK)]
    s += [L(296, 206, 338, 206, 1.0, INK)]
    s += [T(318, 222, '貘：食鐵獸，似熊', 9, ZHE, 'middle')]
    s += [T(410, 100, '陌：阡陌，東西為陌；亦姓', 9, INK)]
    s += [T(410, 124, '白：西方色，又告也、語也', 9, ZHE)]
    s += [T(410, 148, '格：式也、度也、量也；亦來也、至也', 9, ZHE)]
    s += [T(410, 172, '宅：託也；釋名，擇也，擇吉處而營之', 9, ZHE)]
    s += [T(410, 196, '逆：迎也、郤也、亂也；屰，不順也', 9, FADE)]
    s += [T(410, 220, '㦸：有枝兵；釋名，格也，旁有枝格也', 9, FADE)]
    s += [T(410, 244, '額：鄂也，有垠鄂也；怕：憺怕，靜也', 9, FADE)]
    s += concl(344, '陌以界田，宅以托身；界而後可耕，托而後可居')
    s += seal()
    return s



def f207():
    """207 葉：枝葉、涉（徒行渡水）、睫（插於眶）。"""
    s, _ = title_block('廣韻卷五　葉第二十九　與怗同用')
    # 葉：一葉一莖，中脉貫之
    s += ['<path d="M142,196 C112,184 108,154 142,148 C176,154 172,184 142,196 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += [L(142, 196, 142, 150, 1.0, INK)]
    for k in range(4):
        y = 184 - k * 10
        s += [L(142, y, 128, y - 8, 0.6, FADE), L(142, y, 156, y - 8, 0.6, FADE)]
    s += [T(142, 218, '葉：枝葉；又姓', 9, ZHE, 'middle')]
    # 涉：涉水之足，踏在水面上
    for k in range(3):
        s += [L(196, 200 + k * 7, 252, 200 + k * 7, 0.7, FADE)]
    s += [T(224, 172, '足', 8, FADE, 'middle')]
    s += ['<ellipse cx="224" cy="186" rx="13" ry="6" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    for k in range(5):
        s += [DOT(214 + k * 5, 178)]
    s += ['<path d="M212,196 C220,200 236,200 244,196" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE]
    s += [T(224, 218, '涉：徒行渡水也', 9, ZHE, 'middle')]
    # 睫：目与睫
    s += ['<path d="M292,190 C304,176 320,176 332,190 C320,202 304,202 292,190 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += [DOT(312, 189)]
    for k in range(5):
        x = 298 + k * 7
        s += [L(x, 178, x - 2, 172, 0.7, ZHE)]
    s += [T(312, 218, '睫：插於眶也', 9, ZHE, 'middle')]
    s += [T(410, 100, '葉：枝葉；又姓；又式涉切', 9, INK)]
    s += [T(410, 124, '揲：度揲；枼：薄也', 9, ZHE)]
    s += [T(410, 148, '涉：厯也，徒行渡水也', 9, ZHE)]
    s += [T(410, 172, '獵：四時之田總名，為田除害', 9, ZHE)]
    s += [T(410, 196, '妾：不聘；睫：插也，插於眶也', 9, FADE)]
    s += [T(410, 220, '捷：軍獲得也；㚔：所以驚人也', 9, FADE)]
    s += [T(410, 244, '饁：餉田；箑：扇也；㰱：歃血', 9, FADE)]
    s += concl(344, '葉薄而相覆，涉淺而能過；薄不拒多，淺不待舟')
    s += seal()
    return s



def f208():
    """208 怗：協（三力同力）、曡（三田相疊）、貼（以物質錢）。"""
    s, _ = title_block('廣韻卷五　怗第三十　與葉同用')
    # 協：三力向心
    for ang, (x2, y2) in ((-1, (124, 200)), (1, (160, 200)), (0, (142, 214))):
        s += [L(142, 168, x2, y2, 1.1, ZHE)]
    s += [T(142, 234, '協：和也、合也', 9, ZHE, 'middle')]
    # 曡：三田相疊
    for k, y in enumerate((200, 188, 176)):
        s += [L(198, y, 246, y, 1.0, INK), L(198, y, 198, y - 11, 1.0, INK),
              L(246, y, 246, y - 11, 1.0, INK), L(222, y, 222, y - 11, 0.7, FADE)]
    s += [T(222, 234, '曡：三田相疊', 9, ZHE, 'middle')]
    # 貼：古錢一枚
    s += ['<circle cx="318" cy="188" r="12" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += ['<rect x="313" y="183" width="10" height="10" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE]
    s += [T(318, 234, '貼：以物質錢', 9, ZHE, 'middle')]
    s += [T(410, 100, '怗：安也、服也、靜也；帖：券帖，又牀前帷', 9, INK)]
    s += [T(410, 124, '協：和也、合也；叶，古文；劦，同力', 9, ZHE)]
    s += [T(410, 148, '貼：以物質錢也；牒：書版曰牒', 9, ZHE)]
    s += [T(410, 172, '曡：古理官決罪，三日得其宜乃行之', 9, ZHE)]
    s += [T(410, 196, '諜：反間，又譜諜；堞：城上垣', 9, FADE)]
    s += [T(410, 220, '燮：和也，从言又炎；浹辰，十二日也', 9, FADE)]
    s += [T(410, 244, '莢：蓂莢；鋏：長鋏，劒名；屧：履中薦', 9, FADE)]
    s += concl(344, '怗以服人，協以同力；服者不爭，同者不孤')
    s += seal()
    return s



def f209():
    """209 洽：水合而霑、帢（弁缺四角）、萐莆（瑞草自扇）。"""
    s, _ = title_block('廣韻卷五　洽第三十一　與狎同用')
    # 洽：两水相合
    s += ['<path d="M110,170 C120,180 132,186 142,190" stroke="%s" stroke-width="1.0" fill="none"/>' % INK]
    s += ['<path d="M174,170 C164,180 152,186 142,190" stroke="%s" stroke-width="1.0" fill="none"/>' % INK]
    s += ['<path d="M142,190 L142,200" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    for k in range(3):
        s += [L(124, 202 + k * 6, 160, 202 + k * 6, 0.7, FADE)]
    s += [T(142, 234, '洽：水合而霑', 9, ZHE, 'middle')]
    # 帢：弁缺四角
    s += ['<path d="M206,196 C206,178 216,170 224,166 L240,166 C248,170 258,178 258,196 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += [L(206, 196, 258, 196, 1.2, ZHE)]
    s += [L(232, 166, 232, 156, 1.0, ZHE)]
    s += [T(232, 234, '帢：弁缺四角', 9, ZHE, 'middle')]
    # 萐莆：大叶如门，自扇
    s += ['<path d="M282,200 C282,168 300,158 318,168 C336,178 336,196 318,200 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += [L(300, 200, 300, 206, 1.0, INK), L(288, 206, 312, 206, 1.0, INK)]
    for k in range(3):
        s += [L(300 + k * 6, 190, 300 + k * 6, 170, 0.6, FADE)]
    s += [T(300, 234, '萐莆：自扇飲食', 9, ZHE, 'middle')]
    s += [T(410, 100, '洽：和也、合也、霑也；祫：祭名', 9, INK)]
    s += [T(410, 124, '狹、陜、陿：皆訓隘狹；峽：巫峽', 9, ZHE)]
    s += [T(410, 148, '帢：狀如弁缺四角，魏武帝製，以色別貴賤', 9, ZHE)]
    s += [T(410, 172, '夾：持也；韐：韋蔽膝；袷：衣無絮', 9, ZHE)]
    s += [T(410, 196, '插：刺入；疀、鍤：古鍫鍤字；笈：負書箱', 9, FADE)]
    s += [T(410, 220, '萐莆：葉大如門，不摇自扇飲食；箑：扇', 9, FADE)]
    s += [T(410, 244, '䶎：鼻息也；凹：下也；霎：小雨', 9, FADE)]
    s += concl(344, '洽者水之合，帢者帛之儉；合者不爭，儉者不費')
    s += seal()
    return s



def f210():
    """210 狎：犬可習、鎧（甲）、翣（木匡之扇，八六四二）。"""
    s, _ = title_block('廣韻卷五　狎第三十二　與業同用')
    # 狎：驯犬
    s += ['<path d="M124,186 C132,178 146,180 152,188 L154,196 C146,201 132,199 124,192 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<circle cx="118" cy="182" r="7" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += ['<path d="M113,177 L112,170 M123,177 L124,170" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += [DOT(116, 181)]
    s += [L(130, 199, 130, 207, 0.9, INK), L(146, 199, 146, 207, 0.9, INK)]
    s += ['<path d="M154,188 C160,182 162,176 160,172" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += [T(132, 224, '狎：犬可習也', 9, ZHE, 'middle')]
    # 甲：鎧片
    s += ['<path d="M198,176 L222,170 L246,176 L246,198 C246,206 234,210 222,210 C210,210 198,206 198,198 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += [L(222, 170, 222, 210, 0.8, FADE), L(210, 172, 210, 206, 0.6, FADE), L(234, 172, 234, 206, 0.6, FADE)]
    s += [T(222, 224, '甲：鎧也；甲兵', 9, ZHE, 'middle')]
    # 翣：木匡之扇
    s += [L(288, 168, 336, 168, 1.1, INK), L(288, 204, 336, 204, 1.1, INK)]
    s += [L(288, 168, 288, 204, 1.1, INK), L(336, 168, 336, 204, 1.1, INK)]
    s += [L(288, 204, 280, 216, 1.0, ZHE)]
    for k in range(5):
        s += [L(296 + k * 9, 172, 296 + k * 9, 200, 0.6, FADE)]
    s += [T(312, 224, '翣：以木為匡', 9, ZHE, 'middle')]
    s += [T(410, 100, '狎：習也；説文，犬可習也；虎習搏也', 9, INK)]
    s += [T(410, 124, '柙：檻也，藏虎兕；匣：箱匣', 9, ZHE)]
    s += [T(410, 148, '甲：甲兵、鎧、甲子；太歲在甲曰閼逢', 9, ZHE)]
    s += [T(410, 172, '翣：形似扇，木匡；天子八、諸侯六、卿大夫四', 9, ZHE)]
    s += [T(410, 196, '押：押署，押字才能；壓：鎮、降、笮、壞', 9, FADE)]
    s += [T(410, 220, '鴨：水鳥；鉀：鎧屬，今單作甲', 9, FADE)]
    s += [T(410, 244, '呷：吸呷也；啑喋：鳧鴈食', 9, FADE)]
    s += concl(344, '狎者習之近，翣者禮之等；習而不犯，等而不亂')
    s += seal()
    return s



def f211():
    """211 業：虡業懸鐘、以力止人（劫）、裛（書囊衣香）。"""
    s, _ = title_block('廣韻卷五　業第三十三　與乏同用')
    # 業：虡業锯齿白画，上悬一钟
    s += [L(112, 200, 172, 200, 1.2, ZHE)]
    for k in range(6):
        s += [L(112 + k * 12, 200, 118 + k * 12, 190, 1.0, INK)]
    s += [L(112, 166, 172, 166, 1.0, FADE)]
    s += [L(128, 166, 128, 176, 0.8, FADE), L(156, 166, 156, 176, 0.8, FADE)]
    s += ['<path d="M136,176 L139,164 L145,164 L148,176 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % INK]
    s += [DOT(142, 179)]
    s += [T(142, 228, '業：虡業懸鐘', 9, ZHE, 'middle')]
    # 劫：以力止人
    s += ['<circle cx="216" cy="172" r="5" stroke="%s" stroke-width="1.0" fill="none"/>' % INK]
    s += ['<path d="M216,177 L216,192 M216,192 L210,204 M216,192 L222,204 M209,182 L216,186 L223,182" stroke="%s" stroke-width="0.9" fill="none"/>' % INK]
    s += [L(238, 176, 246, 186, 1.2, ZHE)]
    s += [L(238, 196, 246, 186, 1.2, ZHE)]
    s += [T(224, 228, '劫：以力止人', 9, ZHE, 'middle')]
    # 裛：书囊
    s += ['<path d="M286,200 C286,182 296,178 306,182 C316,178 326,184 326,200 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += [L(298, 178, 298, 168, 0.9, FADE), L(314, 178, 314, 168, 0.9, FADE)]
    s += [L(306, 166, 306, 172, 1.0, ZHE)]
    s += [T(306, 228, '裛：書囊衣香', 9, ZHE, 'middle')]
    s += [T(410, 100, '業：事、大、叙、次、始、敬、嚴；説文，大版也', 9, INK)]
    s += [T(410, 124, '業注：㨗業如鋸齒，以白畫之，象鉏鋙相承', 9, ZHE)]
    s += [T(410, 148, '劫：人欲去，以力脅止曰劫；愶：以威力相恐', 9, ZHE)]
    s += [T(410, 172, '脅：胷脅；嗋：余口張而不嗋；胠：胠篋', 9, ZHE)]
    s += [T(410, 196, '腌：鹽漬魚；罨：魚網；魥：以竹貫魚為乾', 9, FADE)]
    s += [T(410, 220, '裛：書囊、裛坌衣香；笈：書笈；㭘：劒匣', 9, FADE)]
    s += [T(410, 244, '蜐：形如龜脚，得春雨則生；鸈：知人吉凶', 9, FADE)]
    s += concl(344, '業者架也，劫者止也；架立而樂有序，止人而力有名')
    s += seal()
    return s



def f212():
    """212 乏：空器示匱、灋（水廌去）、猲（恐受財）。"""
    s, _ = title_block('廣韻卷五　乏第三十四　與業同用')
    # 乏：空器，底穿
    s += ['<path d="M118,172 C112,184 112,198 122,200 L162,200 C172,198 172,184 166,172 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK]
    s += [L(118, 172, 166, 172, 1.2, ZHE)]
    s += [L(142, 172, 142, 165, 0.9, FADE)]
    s += [T(142, 224, '乏：匱也', 9, ZHE, 'middle')]
    # 灋：水、廌、去
    for k in range(2):
        s += [L(196, 198 + k * 6, 248, 198 + k * 6, 0.7, FADE)]
    s += ['<path d="M204,184 C204,176 212,172 222,172 C232,172 240,176 240,184 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % INK]
    s += [L(208, 184, 208, 194, 0.8, INK), L(218, 184, 218, 194, 0.8, INK),
          L(228, 184, 228, 194, 0.8, INK), L(238, 184, 238, 194, 0.8, INK)]
    s += [L(222, 172, 222, 160, 1.1, ZHE)]
    s += [DOT(232, 178)]
    s += [T(222, 224, '灋：水、廌、去', 9, ZHE, 'middle')]
    # 猲：恐受財
    s += ['<circle cx="316" cy="190" r="11" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE]
    s += ['<rect x="311" y="185" width="10" height="10" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE]
    s += ['<path d="M292,206 L292,196 C292,190 296,186 302,186" stroke="%s" stroke-width="1.0" fill="none"/>' % INK]
    for k in range(3):
        s += [L(302, 186 + k * 2, 309, 184 + k * 3, 0.8, INK)]
    s += [T(316, 224, '猲：恐受財', 9, ZHE, 'middle')]
    s += [T(410, 100, '乏：匱也；泛：水聲；姂：好皃', 9, INK)]
    s += [T(410, 124, '法：則也、數也、常也；灋，古文', 9, ZHE)]
    s += [T(410, 148, '灋从水取平、从廌觸不直、从去去不正', 9, ZHE)]
    s += [T(410, 172, '猲：恐受財；史記云，恐猲諸侯', 9, ZHE)]
    s += [T(410, 196, '䎎：飛上皃；矢皃、水皃、靜：一字狀一物', 9, FADE)]
    s += [T(410, 220, '上平二十八、下平二十九、上五十五', 9, FADE)]
    s += [T(410, 244, '去六十、入三十四，合二百六韻', 9, FADE)]
    s += concl(344, '乏以終韻，法以立人；終者不竭，立者不傾')
    s += seal()
    return s



FIGS = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6, 7: f7, 8: f8, 9: f9, 10: f10, 11: f11, 12: f12, 13: f13, 14: f14, 15: f15, 16: f16, 17: f17, 18: f18, 19: f19, 20: f20, 21: f21, 22: f22, 23: f23, 24: f24, 25: f25, 26: f26, 27: f27, 28: f28, 29: f29, 30: f30, 31: f31, 32: f32, 33: f33, 34: f34, 35: f35, 36: f36, 37: f37, 38: f38, 39: f39, 40: f40, 41: f41, 42: f42, 43: f43, 44: f44, 45: f45, 46: f46, 47: f47, 48: f48, 49: f49, 50: f50, 51: f51, 52: f52, 53: f53, 54: f54, 55: f55, 56: f56, 57: f57, 58: f58, 59: f59, 60: f60, 61: f61, 62: f62, 63: f63, 64: f64, 65: f65, 66: f66, 67: f67, 68: f68, 69: f69, 70: f70, 71: f71, 72: f72, 73: f73, 74: f74, 75: f75, 76: f76, 77: f77, 78: f78, 79: f79, 80: f80, 81: f81, 82: f82, 83: f83, 84: f84, 85: f85, 86: f86, 87: f87, 88: f88, 89: f89, 90: f90, 91: f91, 92: f92, 93: f93, 94: f94, 95: f95, 96: f96, 97: f97, 98: f98, 99: f99, 100: f100, 101: f101, 102: f102, 103: f103, 104: f104, 105: f105, 106: f106, 107: f107, 108: f108, 109: f109, 110: f110, 111: f111, 112: f112, 113: f113, 114: f114, 115: f115, 116: f116, 117: f117, 118: f118, 119: f119, 120: f120, 121: f121, 122: f122, 123: f123, 124: f124, 125: f125, 126: f126, 127: f127, 128: f128, 129: f129, 130: f130, 131: f131, 132: f132, 133: f133, 134: f134, 135: f135, 136: f136, 137: f137, 138: f138, 139: f139, 140: f140, 141: f141, 142: f142, 143: f143, 144: f144, 145: f145, 146: f146, 147: f147, 148: f148, 149: f149, 150: f150, 151: f151, 152: f152, 153: f153, 154: f154, 155: f155, 156: f156, 157: f157, 158: f158, 159: f159, 160: f160, 161: f161, 162: f162, 163: f163, 164: f164, 165: f165, 166: f166, 167: f167, 168: f168, 169: f169, 170: f170, 171: f171, 172: f172, 173: f173, 174: f174, 175: f175, 176: f176, 177: f177, 178: f178, 179: f179, 180: f180, 181: f181, 182: f182, 183: f183, 184: f184, 185: f185, 186: f186, 187: f187, 188: f188, 189: f189, 190: f190, 191: f191, 192: f192, 193: f193, 194: f194, 195: f195, 196: f196, 197: f197, 198: f198, 199: f199, 200: f200, 201: f201, 202: f202, 203: f203, 204: f204, 205: f205, 206: f206, 207: f207, 208: f208, 209: f209, 210: f210, 211: f211, 212: f212}


def build(n):
    body = frame() + FIGS[n]()
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400">'
           + ''.join(body) + '</svg>')
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(svg)
    print('fig2', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(FIGS)
    for n in ns:
        build(n)
