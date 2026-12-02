# Cloudflare Pages 接続手順（Ownerの1回だけの操作）

サイト：ちいかわ発売日カレンダー（想定URL：https://chiikawa-calendar.pages.dev）
リポジトリ：eigoyuyu-ship-it/chiikawa-calendar

コード・リポジトリ・ビルド設定はすべて準備済みで、残っているのは
**Owner本人のCloudflareダッシュボードでのPagesプロジェクト作成（GitHub連携）**だけです。
GitHub連携は通信系サイトのときに全リポジトリ許可で接続済みのため、今回はプロジェクト作成のみで完了します。

出典：Cloudflare公式ドキュメント（Pages の Git integration / Astro framework guide、2026-12-01確認）

## 手順（所要 約3分、スマホでも可）

1. **Cloudflareダッシュボードを開く**
   - https://dash.cloudflare.com/ にログインする（アカウント作成は不要、前回作成済み）。

2. **Pagesプロジェクトを作り、GitHubとつなぐ**
   - **Workers & Pages** → **Create application** → **Pages** → **Connect to Git**
   - リポジトリ一覧から **`chiikawa-calendar`** を選ぶ。

3. **ビルド設定を入れる**（値はこのリポジトリの構成どおり）

   | 項目 | 値 |
   | --- | --- |
   | Project name | `chiikawa-calendar`（これがそのまま `chiikawa-calendar.pages.dev` になります） |
   | Production branch | `main` |
   | Framework preset | `Astro`（選ぶと下2つが自動で入ります） |
   | Build command | `npm run build` |
   | Build output directory | `dist` |
   | Environment variable | `NODE_VERSION` = `22` |

4. **Save and Deploy** を押す。1〜3分で初回デプロイが終わり、`https://chiikawa-calendar.pages.dev` で公開されます。

## デプロイ後にこちら（Muse側）でやること

- 公開URLが想定と異なる場合は、`astro.config.mjs` の `site` と `public/robots.txt` のURLを実URLに差し替えてpush
- GA4の測定IDを設定し、Search Console（ut98777）とBing Webmaster Toolsへ登録
