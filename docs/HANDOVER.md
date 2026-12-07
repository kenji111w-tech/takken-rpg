# 引き継ぎメモ（宅建RPG「ひだまり不動産」）

新しいチャットで続けるときは「docs/HANDOVER.md を読んで続けて」と伝えてください。

## 1. 概要
- 宅地建物取引士試験を学ぶRPG。運行管理者RPG（kenji111w-tech/unkan-rpg 0.1.11）のエンジンをコピーして作っている。
- 仕様書：docs/SPEC.md。法令の事実：docs/FACTS.md（公式資料で確認したものだけを問題に使う）。

## 2. ユーザーとの約束（乙4・衛生・運管と同じ）
- 返事は日本語。毎回、最後に「次やること」（なければ指示を仰ぐ）と時刻を書く。報告したら、毎回そのまま次の作業へ進む。
- 4時間ごとに、正直に進み具合を報告する（send_later で予約）。
- 「作業を止めて下さい」と言われるまで作業を続ける。質問・意見が必要なとき以外は、おすすめで進めてよい。
- 教えてから問う。魔物の名前で中身がわかるようにする。札はキーワード・数字だけ、大きく。
- 公式サイト（e-Gov など）を読む許可はもらっている。
- 個人的な事情は、公開リポジトリに書かない。
- エージェントは同時に1人まで。大きな変更のあとは、別のテスト係エージェント（1人）で確認する。
- Fable は使わない。使用量を節約する。

## 3. 作り方
- 町ごとの中身：tools/tt_<町>.py（関数は tools/tk_content.py）。点検：`python3 tools/check_town.py K1`
- 世界・問題：`cd tools && python3 tk_world.py`（data/world.json と data/questions.json）。町を FACTS と照合したら tk_world.py の REVIEWED に入れる
- 仲間・合言葉・出題範囲表：`cd tools && python3 tk_chars.py`
- 町の地図：tools/tk_city.py（`python3 tk_city.py` で文字の地図を表示）
- 物語の骨組み（先生マモル・仲間の加入・技・試験の説明）：tools/tk_story.py
- 魔物の絵：町ファイルの art（形 b・色 c・表情 m・小物 p）。上書きは tools/tk_art.py
- テスト：ポート8768でサーバーを立てて `python3 tools/uslice.py K1`（町ごとの通しテスト）、tools/check_taught.py、tools/check_data.py
- あそびば：js/minidata.js（共通エンジン js/mini.js は乙4・衛生・運管と同じ）

## 4. 今の状態
- 2026-12-07 1.0.1：技の知識を SKIDS で名前どおりに（主人公の技はステージ1、仲間の技はステージ3までに習う知識。tk_story.py が assert で確かめる）。技名の一部を中身に合わせて変更（根抵当の枠・損害賠償・契約の解除・賃貸借・借地の更新・登録の印・宅建士証・保証協会・説明の時期・37条書面・クーリング・オフ・建築確認・事後届出・農地法）。ずかんは一覧で見る。
- 2026-12-06 夜：4本の最終テスト（テスト係）を終えて指摘を直した。ストアに出す準備は、運営者の情報と申請の操作以外そろった。
  - 共通：戦闘の状況問題は、いま戦っている魔物の台詞だけ。ボスの予告で手下の台詞を使うときは見出しに「（〇〇の手口）」。振り返りは元の話し手のまま。アプリ版で「書き出してから上書き」は共有シートで保存。iOS は iPhone 専用（TARGETED_DEVICE_FAMILY=1）、MARKETING_VERSION／versionName は 1.0.0、Info.plist に ITSAppUsesNonExemptEncryption=false。《》の区切りは元データ側で「》、《」（ui.js の自動置き換えはやめた）。ストアのキーワードから「過去問」を外した。
  - 残り（ユーザーが決めること）：privacy.html の運営者名・連絡先・制定日、価格、アプリID（今は仮）、Apple Developer／Google Play の登録と申請。PrivacyInfo.xcprivacy はプラグイン側の分で足りるか、提出時に Xcode で確かめる。
- 2026-12-06 ストア提出の準備：版 1.0.0（-proto を外す）。「試作品」の表示をやめ、タイトルに「非公式の学習アプリ」、版の情報に免責とプライバシーの説明。スマホアプリ版 native/（Capacitor 8、アプリIDは仮）と GitHub Actions（apps.yml：iOSシミュレータ・Android debug APK）。アプリ版は縦向き固定（Info.plist・AndroidManifest）。privacy.html（運営者名・連絡先・制定日は空欄）、docs/STORE.md（ストア掲載文の下書き）。共通の修正：呪文の択数表示、名前は8文字まで、《》が続くときは「、」で区切る（ui.js）、試験のしくみの問題は模試に出さない（exam.js）。ストア画像は tools/store_shots_raw.py → store_shots_frame.py。
- 2026-12-06 0.1.2：全19町（V0＋K1〜K7・G1〜G7・H1〜H3・Z1〜Z2）・1,184問・本番模試5回分・あそびば5つ（媒介契約しわけ・クーリングオフ判定・報酬の神経衰弱・開発許可チェック・農地法しわけ）。全町を uslice で最後まで通した。テスト係の指摘（名残りの言葉・口調・場面問題の書き出し）を修正。K1〜K4 の選択肢の長さをそろえた（正解がいちばん長い割合 23〜25%）。
- 法改正に注意：区分所有法（令和8年4月施行の決議要件）、拘禁刑、建築確認の新2号・新3号（令和7年4月）、不動産取得税の免税点・床面積（令和8年4月以後）、報酬告示の空家特例（令和6年7月）。期限つきの税の特例は FACTS に期限を書いてある。毎年見直すこと。
- ストア用の画像：tools/store_shots_raw.py → tools/store_shots_frame.py（/tmp/tss/store）。
- 2026-12-06 公開済み：https://kenji111w-tech.github.io/takken-rpg/ （リポジトリ kenji111w-tech/takken-rpg、Pages は main・/root）。
