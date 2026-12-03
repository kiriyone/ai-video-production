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
