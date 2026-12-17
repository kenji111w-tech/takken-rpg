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

# 6 法定相続分：3つの円グラフ（配偶者と、子・直系尊属・兄弟姉妹）
import math
def pie(cx, cy, r, frac, c1, c2):
    a = 2 * math.pi * frac
    x = cx + r * math.sin(a); y = cy - r * math.cos(a)
    big = 1 if frac > 0.5 else 0
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c2}" stroke="#3a3a48" stroke-width="1.2"/>'
            + f'<path d="M{cx},{cy} L{cx},{cy - r} A{r},{r} 0 {big} 1 {x:.1f},{y:.1f} Z" fill="{c1}" stroke="#3a3a48" stroke-width="1.2"/>')
SP, OT = '#f6c9a8', '#cfe0f2'
body = label(120, 14, '配偶者はいつも相続人', 10.5, '#1d3d6b')
for i, (frac, f1, other, f2) in enumerate([(1/2, '1/2', '子', '1/2'), (2/3, '2/3', '親など', '1/3'), (3/4, '3/4', '兄弟姉妹', '1/4')]):
    cx = 42 + i * 78
    body += pie(cx, 64, 30, frac, SP, OT)
    body += label(cx, 108, f'配偶者 {f1}', 10, '#8a3a10') + label(cx, 124, f'{other} {f2}', 10, '#1d3d6b')
body += label(120, 144, '相手が遠い親族ほど、配偶者の分が大きい', 9, '#333', 'middle', False)
add('souzoku', '相続のきまり', '法定相続分', '配偶者1/2・2/3・3/4',
    'ホールケーキを家族で分けるとき、いっしょに分ける相手によって配偶者の取り分が変わります。子となら半分ずつ、親などとなら3分の2、兄弟姉妹となら4分の3です。',
    '配偶者と子は各2分の1。配偶者と直系尊属は配偶者3分の2・直系尊属3分の1。配偶者と兄弟姉妹は配偶者4分の3・兄弟姉妹4分の1。同じ順位の人が何人かいれば等しく分ける。',
    body, '民法900条（docs/FACTS.md 法定相続分）')

# 7 借地権の存続期間：30年 → 最初の更新20年 → その後10年（借地借家法3条・4条）
sc = 2.6
body = label(120, 14, '借地権の存続期間', 11, '#1d3d6b')
x = 12
for yrs, t, col in ((30, '最初 30年', '#3b6aa8'), (20, '更新 20年', '#5b8ac0'), (10, '10年', '#7aa6d6'), (10, '10年', '#7aa6d6')):
    w = yrs * sc
    body += f'<rect x="{x:.1f}" y="44" width="{w:.1f}" height="28" fill="{col}" stroke="#fff" stroke-width="1.5"/>' + label(x + w / 2, 62, t, 9.5 if yrs > 10 else 8.5, '#fff')
    x += w
body += label(x + 6, 62, '…', 12, '#555', 'start')
body += (label(51, 92, '契約で長く', 9, '#333', 'middle', False) + label(51, 104, '決めればその期間', 9, '#333', 'middle', False)
         + label(160, 98, '2回目からの更新は10年', 9.5, '#1d3d6b')
         + label(120, 134, '30年 → 20年 → 10年', 13, '#b0301a'))
add('shakuchi', '借地借家のきまり', '借地権の存続期間', '30年→20年→10年',
    '最初の約束はいちばん長く、そのあとは区切りを短くしながら続けていく約束です。家を建てて長く住めるよう、最初が30年になっています。',
    '借地権の存続期間は30年（契約でこれより長く定めればその期間）。最初の更新後は20年、2回目以降は10年（これより長く定めればその期間）。',
    body, '借地借家法3条・4条（docs/FACTS.md 借地借家法）')

# 8 媒介契約の3種類（法34条の2、FACTS 352〜356行）
cols = [(98, '一般', '#9ac48a'), (152, '専任', '#7aa6d6'), (206, '専属専任', '#3b6aa8')]
body = label(120, 14, '媒介契約の3種類', 11, '#1d3d6b')
for x, t, c in cols:
    body += f'<rect x="{x - 27}" y="22" width="54" height="18" rx="3" fill="{c}"/>' + label(x, 35, t, 9.5, '#fff')
rows = [('ほかの業者にも', ('頼める', '×', '×')), ('レインズ登録', ('—', '7日以内', '5日以内')), ('状況の報告', ('—', '2週に1回以上', '1週に1回以上')), ('有効期間', ('—', '3か月まで', '3か月まで'))]
for i, (h, vals) in enumerate(rows):
    y = 58 + i * 21
    body += f'<line x1="6" y1="{y - 13}" x2="234" y2="{y - 13}" stroke="#cdd6e2" stroke-width="1"/>' + label(8, y, h, 8.5, '#333', 'start')
    for (x, _, _), v in zip(cols, vals):
        body += label(x, y, v, 9 if len(v) < 5 else 8, '#b0301a' if v not in ('—',) else '#999')
body += label(120, 144, '右へいくほど、しばりが強く、手厚い', 9.5, '#1d3d6b')
add('baikai', '業者のきまり', '媒介契約の3種類', '登録7日・5日／報告2週・1週',
    'お店選びにたとえると、一般は何軒のお店に頼んでもよい形、専任と専属専任は1軒のお店だけに任せる形です。1軒に任せるかわりに、お店は早く登録し、こまめに知らせます。',
    '専任媒介契約はほかの業者に重ねて頼めない。有効期間は3か月まで。指定流通機構への登録は専任7日以内・専属専任5日以内（休業日は数えない）。業務の報告は専任2週間に1回以上・専属専任1週間に1回以上。',
    body, '宅地建物取引業法34条の2・規則15条の10（docs/FACTS.md 352〜356行）')

# 9 営業保証金と弁済業務保証金分担金（本店＋支店2つの例、FACTS 329・340行）
body = label(120, 14, '本店＋支店2つのとき', 11, '#1d3d6b')
k = 0.034; base = 104
body += f'<rect x="34" y="{base - 1000 * k}" width="62" height="{1000 * k}" fill="#3b6aa8" stroke="#fff" stroke-width="1"/>' + label(65, base - 1000 * k / 2 + 4, '本店1,000', 9, '#fff')
for i in range(2):
    y = base - 1000 * k - 500 * k * (i + 1)
    body += f'<rect x="34" y="{y}" width="62" height="{500 * k}" fill="#7aa6d6" stroke="#fff" stroke-width="1"/>' + label(65, y + 500 * k / 2 + 4, '支店500', 9, '#fff')
body += label(65, base - 2000 * k - 6, '2,000万円', 11, '#b0301a') + label(65, base + 14, '営業保証金', 9.5, '#1d3d6b') + label(65, base + 27, '自分で供託所へ', 8.5, '#555', 'middle', False)
h = 120 * k
body += f'<rect x="144" y="{base - h}" width="62" height="{h}" fill="#f2a33a" stroke="#fff" stroke-width="1"/>' + label(175, base - h - 6, '120万円', 11, '#b0301a')
body += label(175, base - h - 22, '60＋30×2', 9, '#8a3a10') + label(175, base + 14, '分担金', 9.5, '#1d3d6b') + label(175, base + 27, '保証協会に納める', 8.5, '#555', 'middle', False)
body += f'<line x1="20" y1="{base}" x2="224" y2="{base}" stroke="#3a3a48" stroke-width="1.2"/>'
body += label(120, 146, '本店1,000・支店500 ／ 本店60・支店30（万円）', 9, '#1d3d6b')
add('hoshokin', '業者のきまり', '営業保証金と分担金', '1,000・500万円と60・30万円',
    'ひとりで大きな保証のお金を積むか、仲間の組合（保証協会）に入って少しずつ出し合うかのちがいです。組合に入れば、出すお金はずっと少なくてすみます。',
    '営業保証金は主たる事務所1,000万円、その他の事務所ごとに500万円を供託所に供託。保証協会の社員は営業保証金のかわりに、弁済業務保証金分担金（主たる事務所60万円、その他の事務所ごとに30万円）を保証協会に納付する。',
    body, '宅地建物取引業法25条・64条の9、令2条の4・7条（docs/FACTS.md 329・340行）')

# 10 所有権の取得時効：20年、占有開始時に善意無過失なら10年（民法162条、FACTS 60行）
X = lambda y: 18 + y * 7.6
body = label(120, 14, '他人の物を自分の物として使い続けると', 10, '#1d3d6b')
for y, yrs, t, col in ((46, 10, '始めに善意・無過失', '#3b6aa8'), (94, 20, 'それ以外（悪意・過失あり）', '#b0301a')):
    body += label(X(0), y - 12, t, 9, col, 'start')
    body += f'<rect x="{X(0)}" y="{y}" width="{X(yrs) - X(0)}" height="14" fill="{col}" opacity=".85"/>' + label(X(yrs) + 4, y + 11, f'{yrs}年で取得', 10, col, 'start')
body += f'<line x1="{X(0)}" y1="114" x2="{X(20)}" y2="114" stroke="#3a3a48" stroke-width="1.2"/>'
for y in (0, 10, 20):
    body += f'<line x1="{X(y)}" y1="110" x2="{X(y)}" y2="118" stroke="#3a3a48"/>' + (label(X(y) - 2, 130, '占有の始め', 8.5, '#333', 'start', False) if y == 0 else label(X(y), 130, f'{y}年', 8.5, '#333', 'middle', False))
body += label(120, 146, '所有の意思をもって、平穏・公然に占有', 9, '#1d3d6b')
add('jikou', '民法のきまり', '所有権の取得時効', '20年・善意無過失なら10年',
    '長いあいだ、だれからも文句を言われずに自分の物として使い続けると、本当に自分の物になる、というきまりです。始めに「自分の物だ」と信じ、そう信じたことに落ち度がなければ、半分の10年ですみます。',
    '所有の意思をもって、平穏・公然に他人の物を20年間占有した者は所有権を取得する。占有の開始の時に善意・無過失なら10年。',
    body, '民法162条（docs/FACTS.md 60行）')

# 11 国土法の事後届出が要る面積（国土利用計画法23条2項1号、FACTS 570・611行）
body = label(120, 14, '事後届出が要る広さ（以上）', 11, '#1d3d6b')
rows = [('市街化区域', 2000, '2,000㎡', '#b0301a'), ('ほかの都市計画区域', 5000, '5,000㎡', '#d88a2a'), ('都市計画区域の外', 10000, '1万㎡', '#3b6aa8')]
for i, (t, a, lab, col) in enumerate(rows):
    y = 30 + i * 32; w = a * 0.015
    body += label(8, y + 2, t, 9, '#333', 'start') + f'<rect x="8" y="{y + 6}" width="{w}" height="14" fill="{col}"/>' + label(8 + w + 4, y + 17, lab, 10.5, col, 'start')
body += label(120, 130, '町なかほど、小さい土地でも届出が要る', 9.5, '#1d3d6b')
body += label(120, 145, '契約から2週間以内に、買った人が届け出る', 9, '#555', 'middle', False)
add('kokudo', '土地のきまり', '国土法の事後届出の面積', '2,000㎡・5,000㎡・1万㎡',
    '物差しの目盛りが場所によって変わるイメージです。市街化区域は2,000㎡、ほかの都市計画区域は5,000㎡、都市計画区域の外は1万㎡から届出が要ります。',
    '事後届出が要るのは、市街化区域2,000㎡以上、その他の都市計画区域5,000㎡以上、それ以外1万㎡以上（一団の土地で判断）。権利取得者が、契約から2週間以内に届け出る。',
    body, '国土利用計画法23条（docs/FACTS.md 570・611行）')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
