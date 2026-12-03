# 記事の入れ方（手順メモ）

通信ライン（R-15）の静的サイト `telecom_site` に記事を追加する手順です。
公開は「GitHubへpush → Cloudflare Pagesが自動ビルド・公開」の流れで、手作業のデプロイはありません。

## 1. 記事ファイルを作る

- 置き場所：`src/content/articles/<slug>.md`（slugは英小文字とハイフン。例：`oya-sumaho-seikyusho-3ten.md`）
- 先頭に次のfrontmatterを付ける（`src/content.config.ts` のスキーマが正本）:

```yaml
---
title: "記事タイトル"
description: "検索結果と一覧に出る1〜2文の説明"
pillar: "親のスマホ代"        # 3つの柱のどれか：親のスマホ代 / 実家の通信まるごと / ガラケー終了対応
pubDate: 2026-12-01
checkedDate: 2026-12-01        # 料金・条件を公式情報で確認した日（必須・本文の信頼の根拠）
draft: false                   # 下書きの間は true。本番公開時に false
author: "……"                   # 任意。記事の著者名（Article構造化データに入る）
summary:                       # 任意だが原則入れる。記事冒頭の「結論ボックス」（結論と主要な数値）
  - "……"
faq:                           # 任意。ある場合だけFAQセクション＋FAQPage構造化データが出る
  - q: "……"
    a: "……"
howtoSteps:                    # 任意。手順記事の場合だけ入れる（手順セクション＋HowTo構造化データ）
  - name: "……"
    text: "……"
sources:                       # 任意。記事末尾の出典リスト（公式ページ等）
  - label: "……"
    url: "https://……"
sheetSteps:                    # 印刷用「手順シート」の当日の段取り（店頭でそのまま使える短文）
  - "……"
sheetBring:                    # 手順シートの「持っていくもの」
  - "……"
---
```

## 2. 本文の書き方（テンプレートの部品）

- **AIフレンドリーの型（新規サイト標準仕様）**：このサイトはAI検索・AIアシスタントに引用される側に回る設計。
  - 結論と主要な数値は冒頭に置く（frontmatterの `summary` が結論ボックスとして自動表示される）
  - 比較は文章ではなく表にする。出典（`sources`）と更新日・確認日を必ず明示する
  - 構造化データ（Article／パンくず）はテンプレートが自動付与する。`faq`／`howtoSteps` をfrontmatterに入れた記事には FAQPage／HowTo も自動で付く（データが無い記事には出ない）
  - `public/llms.txt` の「記事」節に、公開した記事を1本ずつ追記する（タイトル・URL・結論と数値を含む1文要約）
  - `public/robots.txt` は主要AIクローラー（GPTBot／ClaudeBot／PerplexityBot等）を明示許可済み。変更しない
- **表（請求書チェック・比較）**：Markdown表を `<div class="table-wrap"> … </div>` で囲むと、スマホで横スクロールできる形になる。比較表には企画の決まりとして次の列を入れる：
  - キャッシュバックの受取方法・時期・手続きの手間（実質額ではなく「手続き込みの総コスト」で比べる）
  - 店頭申込の可否
- **手順**：番号付きリスト（`1.` `2.` …）で書くと、自動で大きな丸番号が付く。
- **キャリアメールの節**：乗り換え手順の記事には「メールアドレスはどうなるか」の節を必ず入れる（SSRで番号と同格の離脱障壁と判明）。
- **PR表記**：記事レイアウトが自動で冒頭にPR開示を出す。本文側で消したり弱めたりしない。
- **確認日の更新**：料金・条件を直したら `checkedDate` と `updatedDate` を更新する。

確認用の見本：`src/content/articles/template-sample.md`（draft: true のまま。テンプレートの見え方確認専用で、一覧には出ない）。

## 公開前チェック（独自性4点・必須）

記事の独自性は、書き手の経験談ではなくAI側の調査で作る（2026-12-03採用の記事制作標準）。公開前に次の4点をすべて確認し、1つでも欠けた記事は公開に回さない。

- [ ] 公式情報を徹底的に調べたか（一次情報のURLと確認日が素材・出典に残っているか）
- [ ] 情報の根拠が記事内で明確か（出典・更新日が明示されているか）
- [ ] 独自の確認手順が記事に含まれているか（公式情報の要約だけで終わっていないか）
- [ ] 調査で迷った点・未確認の点が記事に正直に反映されているか（未確認の数字を断定に変えていないか）

## 3. ローカルで確認する

```bash
cd ~/workspace/telecom_site
npm install   # 初回だけ
npm run build # dist/ に出力。エラーが出たらpushしない
npm run preview
```

## 4. 公開する

```bash
git add -A && git commit -m "記事：<タイトル>" && git push
```

push後、Cloudflare Pagesが自動でビルドし、`https://<project>.pages.dev` に反映される（通常1〜3分）。
ビルド失敗はCloudflareダッシュボードの Deployments で確認する。

## 5. 公開後の登録（初回だけ）

- Search Console（ut98777）へプロパティ追加とサイトマップ送信、Bing Webmaster Toolsへの登録。
  サイトマップは `@astrojs/sitemap` で自動生成される（`/sitemap-index.xml`、robots.txtから参照済み）。
- TODO（公開後）：GA4プロパティを作成し、AIチャネル区分（chatgpt.com等の参照元でAI経由の流入を分ける設定）を最初から入れること（イマウリバで設定済みの方式と同じ）。
