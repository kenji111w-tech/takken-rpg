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
    '何階建てかに関係なく、すべての階の床の広さを足した「延べ面積」が、敷地の何倍まで建てられるかの割合です。',
    '容積率＝延べ面積÷敷地面積。前面道路が12m未満なら、道路の幅×4/10（住居系）などで計算した数値と、指定容積率の小さいほう。',
    body, '静岡県「建築基準法（抜粋）」（容積率＝建築物の延べ面積の敷地面積に対する割合）、建築基準法第52条1項・2項（docs/FACTS.md）')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
