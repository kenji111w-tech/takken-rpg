# 「絵で見る」の絵（自作の SVG）とたとえ → data/pics.json
# 定義・数字は公的資料で確かめたものだけ（docs/FACTS.md「絵とたとえ」）
import json, pathlib

W, H = 240, 150
SKY, LINE = '#eef4fb', '#3a3a48'
def svg(body, alt):
    return f'<svg viewBox="0 0 {W} {H}" class="pic-svg" role="img" aria-label="{alt}"><rect width="{W}" height="{H}" fill="{SKY}"/>' + body + '</svg>'
def label(x, y, t, size=11, col='#222', anchor='middle', bold=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" font-family="sans-serif">{t}</text>'
PICS = []
def add(id, group, name, short, analogy, point, body, src):
    PICS.append(dict(id=id, group=group, name=name, short=short, analogy=analogy, point=point, svg=svg(body, name), src=src))

# 1 建蔽率：上から見た図（敷地100㎡に建築面積60㎡）
body = ('<rect x="14" y="22" width="110" height="100" fill="#cfe5c0" stroke="#4a7a3a" stroke-width="1.5"/>'
        + '<rect x="14" y="22" width="110" height="60" fill="#c9cfd8" stroke="#3a3a48" stroke-width="1.5"/>'
        + label(69, 56, '建物 60㎡', 11) + label(69, 106, '空き地', 10, '#2f5a22')
        + label(69, 16, '上から見た図', 9, '#555', 'middle', False) + label(69, 136, '敷地 100㎡', 10, '#2f5a22')
        + label(184, 40, '建蔽率', 13, '#b0301a') + label(184, 62, '建築面積', 10) + '<line x1="152" y1="68" x2="216" y2="68" stroke="#222" stroke-width="1.2"/>' + label(184, 82, '敷地面積', 10)
        + label(184, 106, '60÷100', 11, '#1d3d6b') + label(184, 124, '＝60%', 14, '#1d3d6b'))
add('kenpei', '建築のきまり', '建蔽率', '上から見た広さの割合',
    'お皿（敷地）に、料理（建物）をどれだけ広く置けるか、という割合です。全部を建物でうめずに、空き地を残すためのきまりです。',
    '建蔽率＝建築面積÷敷地面積。例：建蔽率60%で敷地100㎡なら、建築面積は60㎡まで。',
    body, '世田谷区「建蔽率・容積率」資料（建蔽率＝建築面積÷敷地面積×100、100㎡×60%＝60㎡）、大阪市「建築基準法の手引き」（建ぺい率＝建築面積の敷地面積に対する割合）、建築基準法第53条')

# 2 容積率：横から見た図（各階50㎡×3階＝延べ150㎡、敷地100㎡）
body = ('<rect x="0" y="118" width="240" height="32" fill="#d9c9a3"/><line x1="0" y1="118" x2="240" y2="118" stroke="#a89060" stroke-width="2"/>'
        + ''.join(f'<rect x="30" y="{118 - 30 * (i + 1)}" width="80" height="30" fill="#c9cfd8" stroke="#3a3a48" stroke-width="1.4"/>' + label(70, 118 - 30 * i - 11, f'{i+1}階 50㎡', 10) for i in range(3))
        + label(70, 136, '敷地 100㎡', 10, '#5a3a1a') + label(70, 20, '横から見た図', 9, '#555', 'middle', False)
        + label(178, 34, '容積率', 13, '#b0301a') + label(178, 54, '延べ面積', 10) + '<line x1="146" y1="60" x2="210" y2="60" stroke="#222" stroke-width="1.2"/>' + label(178, 74, '敷地面積', 10)
        + label(178, 96, '150÷100', 11, '#1d3d6b') + label(178, 114, '＝150%', 14, '#1d3d6b')
        + label(178, 142, '50＋50＋50＝150㎡', 9, '#333', 'middle', False))
add('yoseki', '建築のきまり', '容積率', '床を全部足した広さの割合',
    'マンションの各階の床を全部足すように、すべての階の床の広さを足した「延べ面積」が、敷地の何倍まで建てられるかの割合です。',
    '容積率＝延べ面積÷敷地面積。前面道路が12m未満なら、道路の幅×4/10（住居系）などで計算した数値と、指定容積率の小さいほう。',
    body, '静岡県「建築基準法（抜粋）」（容積率＝建築物の延べ面積の敷地面積に対する割合）、建築基準法第52条1項・2項（docs/FACTS.md）')


# 3 2項道路と接道（上から見た図）
body = ('<rect x="0" y="24" width="240" height="36" fill="#bfbfc6"/>' + label(40, 35, '幅3mの道', 10, '#333')
        + '<line x1="0" y1="42" x2="240" y2="42" stroke="#fff" stroke-width="1.5" stroke-dasharray="6 4"/>' + label(205, 38, '中心線', 8.5, '#333')
        + '<rect x="0" y="60" width="240" height="6" fill="#e6c7a0"/>' + '<line x1="0" y1="66" x2="240" y2="66" stroke="#b0301a" stroke-width="2"/>'
        + '<rect x="70" y="66" width="110" height="60" fill="#cfe5c0" stroke="#4a7a3a"/>' + label(125, 100, '敷地', 11, '#2f5a22')
        + '<path d="M215 42 v24" stroke="#b0301a" stroke-width="1.5"/>' + label(220, 58, '2m', 10, '#b0301a', 'start')
        + label(120, 78, '← 中心線から2mの線が道路の境界', 9, '#b0301a', 'middle', False)
        + '<path d="M70 132 h110" stroke="#1d3d6b" stroke-width="2"/>' + label(125, 146, '道路に2m以上接する（接道義務）', 9.5, '#1d3d6b'))
add('setback', '建築のきまり', '2項道路と接道', '中心線から2m下がる',
    '道の両側の家が少しずつ下がって道を広げるように、細い道に面した敷地は、道の中心線から2mのところまで下がって（セットバック）、その線を道路の境界とみなします。将来、道を4mに広げるための考え方です。',
    '道路は幅4m以上。2項道路（4m未満で特定行政庁が指定）は中心線から2mの線を境界とみなす。敷地は道路に2m以上接する。',
    body, '建築基準法42条1項・2項・43条1項（docs/FACTS.md）')


# 4 クーリングオフの日数
body = label(120, 16, '書面で告げられた日を1日目と数える', 10.5, '#1d3d6b')
for d in range(1, 10):
    x = 8 + (d - 1) * 25; ok = d <= 8
    body += f'<rect x="{x}" y="28" width="23" height="34" rx="3" fill="{"#d8ecd0" if ok else "#f6d3cc"}" stroke="#3a3a48"/>' + label(x + 11.5, 42, f'{d}日', 9, '#333') + label(x + 11.5, 56, '○' if ok else '×', 11, '#1a7a2a' if ok else '#b0301a')
body += (label(108, 78, '8日たつまで、書面で撤回・解除できる', 10, '#1a7a2a')
         + '<rect x="40" y="90" width="22" height="18" rx="2" fill="#d22b2b"/>' + label(51, 103, '〒', 11, '#fff')
         + label(70, 104, '書面を「出した時」に効力', 10, '#333', 'start')
         + label(120, 128, '引渡しを受けて代金を全部払ったら、もうできない', 9.5, '#b0301a')
         + label(120, 144, '事務所等で申し込んだときは、できない', 9.5, '#333', 'middle', False))
add('cooling', '取引のきまり', 'クーリングオフの日数', '告げられて8日・出した時に効く',
    'カレンダーに印をつけるように、書面で告げられた日を1日目と数えて8日目までです。手紙をポストに出した時点で効き目があります。',
    '撤回等ができる旨と方法を書面で告げられた日から起算して8日を経過したら、できなくなる。引渡しを受け、かつ代金の全部を払ったときも、できない。撤回・解除は書面を発した時に効力を生じる。',
    body, '宅地建物取引業法37条の2・規則16条の6（docs/FACTS.md）')


# 5 用途地域13種類
def zone(x, y, w, t, col):
    return f'<rect x="{x}" y="{y}" width="{w}" height="15" rx="3" fill="{col}" stroke="#3a3a48" stroke-width=".6"/>' + label(x + w / 2, y + 11, t, 8, '#222')
R, C, I = '#d8ecd0', '#fde2d8', '#dbe8f6'
body = (label(120, 12, '用途地域は13種類', 10.5, '#1d3d6b')
        + label(6, 28, '住居系（8）', 9, '#2f5a22', 'start')
        + zone(6, 32, 112, '第一種低層住居専用', R) + zone(122, 32, 112, '第二種低層住居専用', R)
        + zone(6, 50, 112, '第一種中高層住居専用', R) + zone(122, 50, 112, '第二種中高層住居専用', R)
        + zone(6, 68, 54, '第一種住居', R) + zone(64, 68, 54, '第二種住居', R) + zone(122, 68, 54, '準住居', R) + zone(180, 68, 54, '田園住居', R)
        + label(6, 98, '商業系（2）', 9, '#8a2a10', 'start') + zone(6, 102, 54, '近隣商業', C) + zone(64, 102, 54, '商業', C)
        + label(122, 98, '工業系（3）', 9, '#1d3d6b', 'start') + zone(122, 102, 36, '準工業', I) + zone(160, 102, 34, '工業', I) + zone(196, 102, 38, '工業専用', I)
        + label(120, 136, '住居系8・商業系2・工業系3', 11, '#1d3d6b'))
add('youto', '都市計画のきまり', '用途地域13種類', '住居8・商業2・工業3',
    '学校のクラス分けのように、町をどんな建物向けの場所にするかで13の「地域」に分けます。静かな住まいの場所から、工場のための場所まで並んでいます。',
    '第一種・第二種低層住居専用、第一種・第二種中高層住居専用、第一種・第二種住居、準住居、田園住居、近隣商業、商業、準工業、工業、工業専用の13種類。',
    body, '都市計画法8条1項1号・9条（docs/FACTS.md）')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
