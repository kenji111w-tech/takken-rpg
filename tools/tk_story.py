# 宅建RPG の物語の骨組み（先生・仲間・ボスのあと・技・試験の説明）
G = 'マモル'
MATE = {  # 町ごとにいっしょに歩く仲間
    'K1': 'ritsu', 'K2': 'ritsu', 'K3': 'ritsu', 'K4': 'ritsu', 'K5': 'ritsu', 'K6': 'ritsu', 'K7': 'ritsu',
    'G1': 'mina', 'G2': 'mina', 'G3': 'mina', 'G4': 'mina', 'G5': 'mina', 'G6': 'mina', 'G7': 'mina',
    'H1': 'tsuchiya', 'H2': 'tsuchiya', 'H3': 'tsuchiya', 'Z1': 'kaneda', 'Z2': 'kaneda',
}
NAME = dict(hero='主人公', ritsu='リツ', mina='ミナ', tsuchiya='ツチヤ', kaneda='カネダ')
JOIN = {
    'K1': [['？？？', 'あの、ひだまり不動産の新人さんですね？ わたしはリツ。この商店街で法律相談をしている弁護士です。'],
           ['リツ', '黒鍵商事が来てから、だまされて家を手ばなす人が増えているんです。契約のルール……《民法》を知っていれば防げたのに。'],
           ['リツ', 'いっしょに町の人を助けましょう。まずは《意思表示》からですね。'], 'リツが仲間に加わった！'],
    'G1': [['？？？', 'はじめまして、{n}さん！ ひだまり不動産の住宅街の店で宅建士をしている、先輩のミナですよ。'],
           ['ミナ', '商店街の事件、聞きましたよ。でも黒鍵商事のいちばんの悪さは、《宅建業法》をやぶることなんです。'],
           ['リツ', '{n}さん、わたしは事務所にもどって、裁判の準備をしますね。業法のことはミナさんがくわしいですよ。'],
           'リツがパーティーをはなれた。', ['ミナ', 'ここからは《宅建業法》。免許から報酬まで、業者のルールを全部見せてあげるね。'], 'ミナが仲間に加わった！'],
    'H1': [['？？？', 'やあ、きみが{n}さんだね。市役所の都市計画課のツチヤだよ。'],
           ['ツチヤ', '黒鍵商事が丘の上で、許可を取らずに造成しているらしいんだ。《法令上の制限》で止めないとね。'],
           ['ミナ', '{n}さん、わたしは店で重説の書類をまとめておくね。土地の決まりはツチヤさんにまかせますよ。'],
           'ミナがパーティーをはなれた。', 'ツチヤが仲間に加わった！'],
    'Z1': [['？？？', 'ちわっす！ 信用金庫のカネダっす。{n}さんのうわさ、聞いてるっす。'],
           ['カネダ', '黒鍵商事は、税金や価格のことでもお客さんをだましてるっす。数字のことならまかせるっす！'],
           ['ツチヤ', 'じゃあ、ぼくは役所で処分の手続きを進めておくよ。最後の勝負、たのんだよ。'],
           'ツチヤがパーティーをはなれた。', 'カネダが仲間に加わった！'],
}
# 技：町ごとに主人公の技1つ＋仲間の技1つ（kids はその町のステージ1・3の知識から自動で選ぶ）
SK = {
    'K1': ('kagami', 'まことの鏡', 'identify', 'ishihyoji', '意思表示', 'hit'),
    'K2': ('dairi', '代理の印', 'hit', 'jiko', '時効の砂時計', 'guard'),
    'K3': ('toki', '登記の盾', 'guard', 'taiko', '対抗要件', 'hit'),
    'K4': ('teito', '抵当権', 'hit', 'hoshonin', '保証', 'heal'),
    'K5': ('kaijo', '契約の解除', 'hit', 'futekigo', '契約不適合', 'identify'),
    'K6': ('shakuchi', '借地借家法', 'hit', 'kosin', '更新の約束', 'heal'),
    'K7': ('souzoku', '相続の木', 'hit', 'iryubun', '遺留分', 'guard'),
    'G1': ('menkyo', '免許証', 'hit', 'kekkaku', '欠格の見ぬき', 'identify'),
    'G2': ('takkenshi', '宅建士証', 'hit', 'senin', '専任の宅建士', 'heal'),
    'G3': ('hosho', '営業保証金', 'guard', 'bensai', '弁済業務', 'hit'),
    'G4': ('baikai', '媒介契約', 'hit', 'koukoku', '広告の規制', 'identify'),
    'G5': ('juusetsu', '重要事項説明', 'hit', 'itjuusetsu', 'IT重説', 'heal'),
    'G6': ('cooling', 'クーリング・オフ', 'hit', 'tetsuke', '手付の上限', 'guard'),
    'G7': ('housyu', '報酬の上限', 'hit', 'kantoku', '監督処分', 'identify'),
    'H1': ('toshikei', '都市計画', 'hit', 'kaihatsu', '開発許可', 'guard'),
    'H2': ('kenpei', '建ぺい率', 'hit', 'yoseki', '容積率', 'heal'),
    'H3': ('nochi', '農地法', 'hit', 'kokudo', '事後届出', 'identify'),
    'Z1': ('zeiritsu', '税率の計算', 'hit', 'tokurei', '軽減の特例', 'heal'),
    'Z2': ('kanteika', '鑑定評価', 'hit', 'kouseikyoso', '公正な表示', 'guard'),
}


def world(TOWNS, ORDER, ENEMIES, Q=None):
    import tk_content as C
    Q = C.Q
    kids = lambda t, st: list(dict.fromkeys(q['knowledge_id'] for q in Q if q['town'] == t and q['stage'] == st and q['pool'] == 'practice' and q['topic'] != 'identify'))
    skills = {}
    for t in ORDER:
        a, an, at, b, bn, bt = SK[t]; mate = MATE[t]
        for sid, nm, typ, user, st in [(a, an, at, 'hero', 1), (b, bn, bt, mate, 3)]:
            k = kids(t, st)[:2] or kids(t, 1)[:2]
            pre = t[0]
            eff = dict(identify=dict(type='identify'), guard=dict(type='guard'),
                       heal=dict(type='heal', rate=.15, mult=2 if user != 'hero' else 1.5, text=f'「{nm}」で体勢を立て直し、弱点を突いた！'),
                       hit=dict(type='hit', on=pre, mult=2.5, base=1.5, text=f'「{nm}」で弱点を突いた！'))[typ]
            desc = dict(identify='敵の正体と弱点を見抜く。見抜いた敵は再生しなくなり、受けるダメージが1.5倍になる。',
                        guard='予告中に使うと、たいさくを誤っても大技のダメージが半分になる。',
                        heal='味方全員のHPを15%回復し、敵に強い攻撃をする。',
                        hit=f'弱点を突く強い攻撃（{C.SUBJ[pre]}の魔物には2.5倍、それ以外は1.5倍）。')[typ]
            skills[sid] = dict(name=nm, user=user, mp=2 if typ in ('identify', 'guard') else 3, kids=k, desc=desc, effect=eff)
    joins = {}
    for t, lines in JOIN.items():
        if t in TOWNS:
            j = dict(member=MATE[t], party=['hero', MATE[t]], lines=lines)
            if t != C.ORDER[0]: j.update(key=MATE[t] + t, catchUp=2)
            joins['hq' if t == C.ORDER[0] else 't' + t] = j
    bossAfter = {}
    for i, t in enumerate(ORDER):
        L = list(TOWNS[t]['boss_after'])
        bossAfter[t + '-boss'] = dict(flags=[t.lower() + 'clear'], lines=L)
        if i == len(ORDER) - 1:
            bossAfter[t + '-boss'].update(cleared=True, clearReport=True, back=dict(map='hq', x=8, y=8), roll=[
                '――おめでとう！ 「ひだまり不動産」の物語は、これで完結です。――',
                '主人公：{n}（Lv{lv}）\n仲間：リツ（弁護士）・ミナ（先輩の宅建士）・ツチヤ（市役所の都市計画課）・カネダ（信用金庫）\n先生：マモル（ひだまり不動産の店主）',
                '学んだ知識 {learned}こ／習得 {mastered}こ\n判断・解答 {answers}回（正しい {rate}%）\n学習時間 {time}',
                'この旅で身につけた知恵が、本物の試験と、まちの人の家を守る力になりますように。',
                '――おわり――',
            ], after=['（エンディングのあとも、続けられます。いまの記録を残しました）', ['マモル', '{n}、ようやった。仕上げは《試験センター》の模試じゃ。本番と同じ50問・2時間で、合格の目安を確かめてきなさい。']])
    base = dict(
        hero=dict(id='hero', name='ユウ', lv=1, hp=30, mhp=30, mp=8, mmp=8, atk=9, **{'def': 4}),
        ritsu=dict(id='ritsu', name='リツ', lv=1, hp=26, mhp=26, mp=10, mmp=10, atk=7, bonusPrefix='K', **{'def': 5}),
        mina=dict(id='mina', name='ミナ', lv=12, hp=72, mhp=72, mp=28, mmp=28, atk=17, bonusPrefix='G', **{'def': 13}),
        tsuchiya=dict(id='tsuchiya', name='ツチヤ', lv=22, hp=104, mhp=104, mp=40, mmp=40, atk=23, bonusPrefix='H', **{'def': 17}),
        kaneda=dict(id='kaneda', name='カネダ', lv=27, hp=118, mhp=118, mp=46, mmp=46, atk=26, bonusPrefix='Z', **{'def': 19}),
    )
    tut = ['nemuke']
    story = dict(
        opening=[
            '――春。ひだまり市の駅前にある、小さな不動産屋「ひだまり不動産」。',
            '{n}は、この店の新人として働きはじめた。持っているのは、宅建士の資格をめざす気持ちだけ。',
            ['マモル', '（店の奥から）おお、来たか、{n}。わしは店主のマモル。むかしは宅建士として、この町の家をたくさん世話したもんじゃ。'],
            ['マモル', 'じゃが最近、《黒鍵商事》という業者が来てから、だまされて家を失う人が増えておる。この店も、客を取られてつぶれかけじゃ。'],
            ['マモル', 'まずは店に入りなさい。左上の建物じゃ。'],
        ],
        mentor=dict(
            name=G, tutorialEnemy=tut[0] if tut else None,
            notYet='（先に、ひだまり不動産のマモルさんに会おう。店は、地区の左上の建物だ）',
            intro=[
                [G, '来たか、{n}。宅建士は、家や土地の取引で、お客さんに大事なことを説明して守る仕事じゃ。'],
                [G, '試験の分野は4つ。《権利関係》、《宅建業法》、《法令上の制限》、《税・その他》じゃ。'],
                [G, 'ところで、これを持っていきなさい。わしの《まことの鏡》じゃ。のぞくと、取引にひそむ悪だくみが魔物の姿で見える。'],
                [G, 'ほれ、店の中にもう1匹おる。正しい知識で答えれば、魔物は消える。やってみなさい！'],
            ],
            lose=[[G, '最初はそんなもんじゃ。休んで、もう一度来なさい。']],
            after=[
                [G, 'よし。それが、この鏡の使い方じゃ。'],
                [G, '「やくそう」を3つ持っていきなさい。まずは、この駅前の商店街の困りごとからじゃ。現場を順に回りなさい。'],
                [G, '記録（セーブ）は、各地区の《相談所》で「記録」をすると残る。ボスに挑む前には、必ず記録しておきなさい。'],
                [G, '問題を解いた「学びの記録」は自動で残る。覚えたことは消えんから安心しなさい。'],
                '{n}はやくそうを3つ受け取った。',
            ],
            idle=['あせるでない。ひとつずつじゃ。権利・業法・制限・税。順番に身につけなさい。', '知識は使わんとさびる。さびたら、思い出せばよい。'],
            clearedMenu=None,
        ),
        joins=joins, bossAfter=bossAfter, wildDefault=tut,
        examNote='本番・練習・弱点',
        examRule='本番は、権利関係14問・宅建業法20問・法令上の制限8問・税・その他8問の50問を2時間で解きます。合格点は毎年変わる相対評価で、過去10年は33〜38点でした。このゲームでは36点（72%）以上を合格の目安にしています。',
        subjects=[C.SUBJ[k] for k in 'KGHZ'],
        roadmap=[['導入', 4], ['権利関係', 90], ['宅建業法', 100], ['法令上の制限', 45], ['税・その他', 35], ['模擬試験', 26]],
    )
    return dict(base=base, memberNames=NAME, subjectByPrefix={k: v for k, v in C.SUBJ.items()}, chapterOf=dict(K=1, G=2, H=3, Z=4),
                skills=skills, story=story,
                items={'yakusou': dict(name='やくそう', price=8, desc='味方1人のHPを15回復'),
                       'mizu': dict(name='まほうのみず', price=15, desc='味方1人のMPを5回復'),
                       'jouyaku': dict(name='上やくそう', price=0, desc='味方1人のHPを40回復（知恵の釜で作る）'),
                       'keshi': dict(name='けしけし草', price=0, desc='問題に答える時に使うと、まちがいの選択肢を1つ消す。ヒントを使ったあつかいになる（知恵の釜で作る）')},
                recipes={'keshi': dict(need=[['yakusou', 2]]), 'jouyaku': dict(need=[['yakusou', 2], ['mizu', 1]])})
