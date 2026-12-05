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
- 2026-12-05 開始。土台（町の地図・物語・タイトル・試験の条件・アイコン）と、V0（導入）・K1（意思表示・制限行為能力者）を作った。K1 は通しテストで最後まで遊べる。
- 次：K2〜Z2 の町ファイル（1町ずつ e-Gov で確認して FACTS に足してから書く）、あそびば、模試の割りあて、テスト係による確認、公開（リポジトリ kenji111w-tech/takken-rpg はユーザーが作成予定）。
