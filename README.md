# Kazuyoshi Baba — Portfolio

https://somme.shop/portfolio/ で公開しているポートフォリオサイトのソースです。

- `portfolio/index.html` … ページ本体（動画データは `VIDEOS`、リンクは `LINKS` の配列で管理）
- `portfolio/assets/` … ヘッダー画像（10層）・アイコンなど

Cloudflare Workers（静的アセット）で `somme.shop/portfolio*` に配信しています。

## 編集のしかた
- 編集は `src/index.src.html` で行い、`python3 src/build.py` で `portfolio/index.html` を生成します（古いiOSでも動くようにスクリプトを変換します。esbuildが必要）。
