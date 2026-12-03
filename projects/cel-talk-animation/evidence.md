# 検証結果・素材管理・公開記録

記録日：2026-12-03（America/Chicago）。

## 成果物

| 項目 | 記録 |
|---|---|
| 改良版 | 1280×720、30 fps、H.264映像＋AAC音声 |
| コンテナ／音声尺 | 28.48秒 |
| 検証時の映像ストリーム尺 | 28.466667秒 |
| 音声との差 | 約0.013秒 |
| v2描画処理のフレーム数 | 855（描画ログ値。最終エンコードのフレーム数と同一視しない） |
| 口状態のログ | 閉365、あ115、い127、う77、え77、お94 |
| 無音判定フレームで口が開いた件数 | 0 |
| デコード確認 | 改良版本編・比較版とも全体デコードでエラーなし |

口状態のログは描画処理の計算結果です。人が発音との完全一致を評価したスコアではありません。字幕は音声の間を参考に手動配置し、厳密な音素同期ではありません。

## ツールと素材

- 人物画・口・目の差分：built-in imagegen
- 日本語音声：ElevenLabs V4。X公開時のクレジットはElevenLabs Otani
- 文字起こしと発音区間：Scribe v2
- 合成：Python、Pillow、numpy、FFmpeg
- 動画生成AI：不使用
- 制作総費用・総所要時間：未集計

## 公開と出典

- [自作動画の引用投稿](https://x.com/VelichanApp/status/2128528340613054635)
- [中崎工房さんの元投稿](https://x.com/nakazakifam/status/2128453715245817859)
- ローカル公開記録：2026-12-03 10:34（America/Chicago）
- X運用側の公開記録には、本文・動画再生・元投稿の引用カード・Made with AI表示を実画面で確認したと記載。

元投稿を発想の参考とし、原作者のコード・人物画像・動画を自作として再配布していません。人物は独自生成した架空キャラクターです。

## ローカルで保存したもの

制作フォルダを基準とした相対パス：

| 場所 | 内容 |
|---|---|
| `prototype/assets/character.png` | 口のない基本人物画 |
| `prototype/audio/eleven-v4.mp3` | v1・v2共通の音声 |
| `prototype/output/prototype.mp4` | 初版 |
| `prototype-v2/assets/` | 口アトラス、半閉じ・閉眼、生成プロンプト |
| `prototype-v2/rig.json` | 配置・字幕・まばたきの設定 |
| `prototype-v2/alignment.json` | Scribeの文字起こしと時刻 |
| `prototype-v2/render_v2.py` | v2の合成処理 |
| `prototype-v2/output/prototype.mp4` | 改良版 |
| `prototype-v2/output/comparison.mp4` | 左が旧版、右が改良版の比較 |
| `prototype-v2/output/visemes.json` | 口の切り替えイベント |
| `prototype-v2/output/validation.json` | 検証ログ |
| `x-publication-result.json` | X公開結果 |

上記は初回制作時のローカル目録です。その後、再描画用コード・Codexスキル・画像・音声・確定済み口タイムラインを `skill/cel-talk-animation/` に整理して同梱しました。APIレスポンス原本や内部識別子は含めていません。完成MP4は同梱コードから再描画できます。[再実行手順](REPRODUCE.md)を参照してください。

APIキー、認証情報、個人用の絶対ファイルパス、内部チャット識別子は公開文書に含めていません。素材への一般的な再利用ライセンスを付与するものではありません。
