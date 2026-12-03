# Blender + AI ハイブリッドワークフロー（ショート動画向け・2026-12）

Velichan / @VelichanApp 向けにまとめた調査ノート。Instagram Reels、TikTok、YouTube Shortsなどのショートエピソード向けに、ハイブリッド手法を整理。

## 基本的な考え方
純粋な動画生成AIは、一貫性やクオリティを追い求めると費用対効果の限界が出やすい。現時点では、**AIでスピードと下準備を担い、Blenderでコントロールを握る**ハイブリッドが、シリーズものショート動画にいちばん実用的と考えられている。

## 主なハイブリッド手法（2026年後半時点）

### 1. AIエージェントでBlenderを操作（MCP連携）
- 公式のBlender Lab MCPサーバー + Claude（Desktop / Code）
- 自然言語でシーン構築・ライティング・簡単なアニメーション・スクリプト作成を指示できる
- 代表例：Claudeでグレーボックスのシーンをブロック → それをモーションリファレンスとしてSeedanceなどの動画AIに渡す
- 参考資料：
  - Artlist：「How to Control AI Video Camera Moves with Claude + Blender (Seedance 2.5)」（ブロッキングの流れがわかりやすい）
  - Komputer Mechanic：Claude + Blender + Higgsfieldの完全ワークフロー

### 2. テキスト/画像 → 3D生成 → Blenderで仕上げ
- 主なツール：Meshy、Tripo、Rodin（Hyper3D）、Hunyuan3D
- プラグインやブリッジで生成したモデルをそのままBlenderに取り込める
- キャラ・小道具・背景の素材として使い、Blenderでトポロジーやマテリアルを整える

### 3. AIモーション生成 → Blenderで調整
- テキストからのモーション生成や、動画からのモーションキャプチャ（Uthana、DeepMotion、Move AI、Kimodoなど）
- Blenderのリグにリターゲットしてから、演技やタイミングを細かく調整

### 4. Blenderでブロックアウト／カメラ制御 → AI動画で仕上げ
- 現時点でショート動画にいちばん実用的なパターン
- Blender（多くはClaude併用）でカメラパス・タイミング・レイアウトを先に固める
- プレイブラストやグレーボックスをモーションリファレンスとしてSeedance 2.5やHiggsfieldなどに渡す
- 生成結果が意図したフレーミングに近くなるため、クレジットの無駄が減る
- HiggsfieldのBlenderプラグインが特に便利

### 5. レンダリングの最適化
- 標準搭載のOpenImageDenoise：少ないサンプル数でも高サンプルに近い品質になる
- 低品質なBlenderレンダー + AIアップスケール／リスタイルの組み合わせも有効

## Claude vs Codex（MCPブロッキング用途）

現時点では**Claudeが明らかに主流**。

### Claudeが優れている理由
- Claude Desktopに公式Blenderコネクタがあり、セットアップが一番簡単
- チュートリアル・事例のほとんどがClaude（Artlist、The SI Filmmaking Advantageなど）
- 会話的なブロッキング（カメラワークの試行錯誤）に向いているという評価が多い

### Codexでもできるか？
技術的には可能。コミュニティMCP（mcp-for-blender）はClaude / Codex / Cursorなどに対応している。
ただし現実的には：
- 公式コネクタやドキュメントがClaude寄り
- 事例・ノウハウがClaudeに偏っている
- そのため「とりあえず試すならClaude」という人が圧倒的に多い

### 課金についての選択肢
| パターン | 課金感 | コメント |
|---------|--------|----------|
| Claudeだけ追加 | Claude Pro（$20前後） | ブロッキング用途なら一番情報が揃っていて楽。短期で試すならこれ。 |
| Codexで頑張る | 既存のChatGPT/Codexのまま | 技術的には動く。ただし事例が少なく、つまずいたときに調べにくい。 |
| Higgsfield Blender Pluginを主軸 | Higgsfieldクレジット | Claudeなしでもある程度カメラコントロールできる。 |
| 無料枠で試す | ほぼ無料 | Claudeの無料枠でもMCP自体は動く。複雑なシーンは制限に当たりやすい。 |

## BlenderのAI連携ツール比較（2026年12月時点）

| ツール | 種類 | できること | 料金感 | おすすめ度・備考 |
|--------|------|------------|--------|------------------|
| **Blender Lab MCP**（公式） | MCPサーバー | AIにシーン操作・スクリプト実行・シーン診断をさせる。Claude Desktopコネクタ対応 | 無料 | ★★★★★ 公式。Claudeとの相性が最高。Blender 5.1+必須 |
| **mcp-for-blender**（コミュニティ） | MCPサーバー | 公式よりアセット連携が強い（Poly Haven、Sketchfab、Rodin、Hunyuan3Dなど） | 無料 | ★★★★☆ 一番人気。Blender 3.0+で動く。アセット取り込みが楽 |
| **Higgsfield Blender Plugin** | プラグイン + MCP | Blender内でシーン構築・カメラコントロール → 直接AI動画生成へ | Higgsfieldクレジット | ★★★★☆ ブロッキング→動画化が一番スムーズ。クレジット消費あり |
| **Meshy Bridge** | インポートブリッジ | テキスト/画像→3D生成したモデルをBlenderに直接取り込み | Proプラン目安 $20/月 | ★★★★☆ 素材生成特化。ブリッジ自体は便利 |
| **Tripo Bridge** | インポートブリッジ | Meshyと同様に生成モデルをBlenderへ | 有料プラン | ★★★☆☆ 生成品質は高いが、連携の手軽さはMeshy寄り |
| **Rodin Bridge** | インポートブリッジ | 高品質な3D生成 → Blenderインポート | 有料 | ★★★☆☆ ディテール重視なら強い |
| **Hunyuan3D** | プラグイン / ローカル | テキスト/画像→3D。ローカル実行も可能 | 無料〜 | ★★★☆☆ GPUがあればローカルで試せる |

### 用途別おすすめ
- **ブロッキング（カメラ・構図を固める）** → Blender Lab MCP + Claude か Higgsfield Plugin
- **素材（キャラ・小道具）をAIで作って持ってくる** → Meshy か Tripo のブリッジ
- **無料でまず試す** → コミュニティのmcp-for-blender
- **Claude課金を避けたい** → Higgsfield Pluginを主軸にするか、CodexでコミュニティMCPを使う

## Blender Lab MCP（公式）の設定手順
（Claude Desktop向け）

### 必要なもの
- Blender 5.1以降（必須）
- Claude Desktop（ブラウザ版では不可。同じPCで動かす必要あり）
- インターネット接続（初回インストール時）

公式ページ：https://www.blender.org/lab/mcp-server/

### 手順

#### 1. Blenderの準備
1. Blender公式から5.1以降をインストール。
2. Blenderを起動。
3. **Edit → Preferences → System → Network** で「**Allow Online Access**」をオンにする。

#### 2. Claude Desktopにコネクタを追加
1. Claude Desktopを開く。
2. **Customize → Connectors** に進む。
3. 「Blender」を検索。
4. Blender Labの公式コネクタを追加する。

#### 3. Blenderにアドオンをインストール
1. 公式ページ（https://www.blender.org/lab/mcp-server/）を開く。
2. ページ内のインストール用リンクを、Blenderのウィンドウに**ドラッグ＆ドロップ**する。
   - 1回目：Blender Labの拡張リポジトリを追加。
   - 2回目：MCPアドオン本体をインストール。
3. （ドラッグがうまくいかない場合）公式ページから.zipをダウンロードし、Edit → Preferences → Get Extensions → Install from Disk でインストール。

#### 4. アドオンを有効化＆サーバー起動
1. Blenderで Edit → Preferences → Add-ons を開く。
2. 「MCP」を探して有効化する。
3. アドオンの設定を展開し、「Start MCP Server」を押す（または自動起動が有効か確認）。
4. 「Server is running」と表示されていればOK。

#### 5. 接続テスト
1. Claude Desktopを再起動（必要に応じてBlenderも再起動）。
2. Claudeに以下のように聞いてみる：

```
Blenderの現在のシーンに何があるか教えて。コレクションとオブジェクトを一覧にして。
```

うまくいけば、ClaudeがBlenderのシーンを読み取って答えてくれる。

### 注意点
- セキュリティ：公式でも「AIが書いたPythonをそのまま実行する」ため、重要なファイルがある環境では仮想マシン推奨と警告されている。
- コミュニティ版（mcp-for-blender）と同時に動かすとポート（デフォルト9876）が衝突することがある。片方だけ使う。
- 最初は読み取り専用の質問から試して、問題ないことを確認してからシーン変更をさせるのが安全。

## 参考になる動画・ワークフロー
- Artlist：Claude + Blenderブロッキング → Seedance（視聴回数が多く、流れがわかりやすい）
- The SI Filmmaking Advantage：Claude Opus + Blenderブロッキング + Seedanceでホラーショートなどを複数制作。コスト感の記述あり（一本で約$90、12回試行など）
- pinkpocketTV：「How I Made a Cinematic Short Film with Blender and AI」（Blender + Claude + fal.ai）
- Higgsfield Blender Pluginのデモ（複数のYouTuber）：クレジットを無駄にせずカメラをコントロールする例
- 日本語の解説動画も存在：Higgsfield Blender Pluginワークフロー

## 参考になるInstagram／SNSアカウント
- **@pinkpockettv** — Blender / UE5 + AIのハイブリッド実験をしている。シネマティック寄り。
- **@therealblenderender** — Blender中心で、ミーム＋チュートリアル。最近3D+AIも触りつつある。親しみやすいスタイル。
- 公式 **@blender.official** — 純粋Blenderのインスピレーションやコミュニティ向け。
- ハッシュタグ：`#blender3d` `#blendercommunity` でReelsを検索すると、車編集や環境・プロダクトなど高エンゲージメントの純粋Blender作品が多い。
- Velichan向けの方向性：日本語のmaking-of + オリジナルショートエピソードで、「AIのスピードとBlenderのコントロール（キャラ一貫性・精密なカメラ・シリーズの継続性）」を両方見せるスタイル。差別化は「過程の透明性 + ハイブリッドの品質」。

## ショートエピソード向けの始めやすいステップ
1. Blender 5.1以降と公式MCPアドオンをインストール。
2. Claude Desktop / Codeと接続。
3. 15〜30秒の縦型シーンをグレーボックスでブロッキングする練習。
4. モーションリファレンスとして好きなAI動画ツールに渡す。
5. 必要に応じてMeshy/Tripoなどで素材生成し、Blenderにインポートして精度を上げる。
6. AIが弱い部分（演技のニュアンスやタイミング）はBlenderで追加調整。

## 費用対効果について
ハイブリッドにすることで、AI動画生成の無駄な再生成が減る。Blender（無料）がコントロール可能な土台を提供し、AIクレジットは「最終的な見た目」に集中して使えるようになる。

## 今後の調査・実験メモ
- 公式Blender MCP + Claudeで、簡単なMochi/Goma風の縦型ループを試す。
- Higgsfieldプラグインと純粋MCPブロッキングを比較。
- 実際のクレジット数・作業時間を記録しながら、一本のショートエピソードパイプラインを文書化。

---
最終更新：2026-12-03
情報源：最近のチュートリアル、X投稿、Instagramアカウント、ツール公式ドキュメント（Blender MCP、Higgsfieldプラグイン、Seedanceワークフローなど）を調査。
