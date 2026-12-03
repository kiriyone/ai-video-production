# コード・スキル・素材から再描画する

28.48秒のv2を再描画するためのコード、確定済みの口タイムライン、人物画・口・目の画像、音声を同梱しています。画像生成・TTS・文字起こしAPIへの再リクエストはありません。APIキー不要です。

## 必要な環境

- Python 3.11以上（検証環境はPython 3.12.14、Pillow 13.0.0、numpy 2.3.5）
- FFmpeg / ffprobeをPATHに設定（libx264、AACエンコーダが必要）
- 日本語フォント。WindowsではYu Gothic Boldを自動検出します。LinuxのNoto Sans CJK Bold、macOSの標準ヒラギノも候補に含みますが、今回検証したOSはWindowsだけです。

フォント本体は再配布していません。必要に応じて `--font` または環境変数 `CEL_TALK_FONT` で日本語フォントのパスを指定してください。フォントやFFmpegの版が変わると、画像やMP4のバイト列が一致するとは限りません。

## 最短の再実行

```sh
git clone https://github.com/kiriyone/ai-video-production.git
cd ai-video-production/projects/cel-talk-animation
python -m pip install -r requirements.txt
python skill/cel-talk-animation/scripts/render.py --check
python skill/cel-talk-animation/scripts/render.py --output cel-talk-output
```

確認するファイルは `cel-talk-output/prototype.mp4`。サムネイル、口の透過レイヤー、目の差分、18通りの合成ポーズ、字幕SRT、検証JSONも同じ場所に出力されます。

```sh
# フォントを明示する場合
python skill/cel-talk-animation/scripts/render.py --font /path/to/Japanese-font.ttf --output cel-talk-output-2
```

出力先が空でなければ停止します。再実行は新しい出力先を指定してください。スクリプトの実行ディレクトリには依存せず、同梱のデモをスクリプトの場所から解決します。

## Codexスキルとして使う

`skill/cel-talk-animation/` がスキル一式です。`SKILL.md`だけでなく、`scripts/`・`assets/`・`agents/`を含むフォルダ全体をCodexのスキルフォルダへ登録してください。既存の同名スキルがある場合は差分を確認してから更新します。

登録先は通常 `~/.codex/skills/cel-talk-animation`（CODEX_HOMEを設定している環境ではそのskills配下）。登録後は次のように依頼できます。

> $cel-talk-animation で、同梱の28秒デモを再描画して。

## 別の人物や音声で作る

1. `skill/cel-talk-animation/assets/demo/`を別の作業フォルダへコピーします。
2. コピー側の `manifest.json` を取り除きます。これは元デモの改変・欠損検知用で、編集後の新作には適用しません。
3. 人物画・口アトラス・半閉じ／閉眼の画像を用意し、`rig.json` の相対パス、目・口の座標、口の切り抜き範囲を調整します。
4. 音声を交換したら、`visemes.json`、字幕時刻、まばたき、うなずきの時刻も調整します。
5. `python <スキル>/scripts/render.py --project <作業フォルダ> --output <新しい出力先>` を実行します。

### 主な設定

- `character_size`：人物レイヤーの最終ピクセル寸法。今回のレイアウトは1280×720固定です。
- `position`：人物レイヤー左上のキャンバス座標。
- `mouth` / `eyes`：人物画像に対する0〜1の正規化座標。
- `mouth_boxes` / `mouth_widths` / `mouth_anchors`：6つの口の切り抜き範囲・表示幅・縦方向の中心。
- `timeline`：確定済み口イベントのJSON。各要素は `start`、`end`（秒）、`state`（0=閉、1=あ、2=い、3=う、4=え、5=お）。`reading`は参考情報。
- `eye_plates`：半閉じ・閉眼の画像。目の周囲のマスク寸法は現時点では描画コード内にあるため、大きく異なる人物比率では調整が必要です。
- `subtitles` / `blink_times` / `nod_times`：字幕・まばたき・うなずきの時刻。

別音声の発音時刻を自動生成する汎用ツールは同梱していません。元デモのイベントはScribeの時刻と台本固有の読みから作成したものです。漢字内の音は推定で、厳密な音素解析ではありません。

## データの確認

`--check` はFFmpeg・フォント・デモのSHA-256・画像の読込・音声の読込・口イベントの範囲と重複を確認します。完成動画は次でも検証できます。

```sh
ffmpeg -v error -i cel-talk-output/prototype.mp4 -f null -
ffprobe -v error -show_entries stream=codec_name,codec_type,width,height,duration -of json cel-talk-output/prototype.mp4
```

人物画・画像編集プロンプトは `assets/demo/assets/`、台本は `assets/demo/narration.txt` にあります。素材と声の出典・利用範囲は [NOTICE.md](NOTICE.md) を参照してください。
