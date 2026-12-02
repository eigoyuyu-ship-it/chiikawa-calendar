# ちいかわ発売日カレンダー（仮）— telecom-site

通信ライン（R-15）の静的サイト雛形です。Astro製、Cloudflare Pagesへ
GitHubコミットで自動公開する前提の構成になっています（本番記事はまだ入っていません）。

- 企画書：`~/workspace/telecom_plan_20261130/plan_draft_20261201.md`
- SSR結果：`~/workspace/telecom_ssr_20261201/result.md`（合格）
- 記事の入れ方：[docs/HOW_TO_ADD_ARTICLE.md](docs/HOW_TO_ADD_ARTICLE.md)
- Cloudflare接続（Owner操作1回）：[docs/CLOUDFLARE_SETUP.md](docs/CLOUDFLARE_SETUP.md)

## 開発

```bash
npm install
npm run dev      # ローカル確認
npm run build    # dist/ へビルド（Cloudflare Pagesのビルド設定と同じ）
```

注：`package.json` の `overrides` で rollup を 4.59.0 に固定しています
（2026-12-01の構築時、最新版tarballの取得がこの環境の経路で404になったための暫定措置。
通常のネットワークでは不要なので、取得できる環境では overrides を外してよい）。

## 構成

- `src/pages/index.astro` — トップページ（3つの柱＋新着記事）
- `src/pages/articles/` — 記事一覧と記事ページ
- `src/content/articles/` — 記事Markdown（frontmatterの定義は `src/content.config.ts`）
- `src/layouts/ArticleLayout.astro` — 記事テンプレート（PR開示・確認日・印刷用手順シート）
- `src/styles/global.css` — 本文スタイルと印刷用スタイル（`@media print`／手順シート単独印刷）

## AIフレンドリー標準仕様（組み込み済み）

- 構造化データ（JSON-LD）：記事に Article／パンくず（BreadcrumbList）を自動付与。frontmatterに `faq`／`howtoSteps` がある記事には FAQPage／HowTo も付く。トップには WebSite
- `public/llms.txt` — AIクローラー向けのサイト要約（記事を公開したら「記事」節へ追記する）
- `public/robots.txt` — 主要AIクローラー（GPTBot／ClaudeBot／PerplexityBot／Google-Extended等）を明示許可
- 記事の型：結論と数値を冒頭（`summary` の結論ボックス）、比較は表、出典（`sources`）と更新日・確認日を明示
- サイトマップは `@astrojs/sitemap` で自動生成
- TODO（公開後）：GA4にAIチャネル区分（chatgpt.com等の参照元）を設定する
