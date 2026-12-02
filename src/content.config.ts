import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/articles' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    // e.g. "親のスマホ代" / "実家の通信まるごと" / "ガラケー終了対応"
    pillar: z.string(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    // Date the prices/conditions in the article were verified against official sources.
    checkedDate: z.coerce.date(),
    draft: z.boolean().default(false),
    // Author name shown in the Article JSON-LD. Defaults to the site
    // editorial name in ArticleLayout when omitted.
    author: z.string().optional(),
    // Eyecatch image (site-relative path under public/, generated abstract
    // art with the article title). Shown at the top of the article and
    // used as the article's og:image.
    image: z.string().optional(),
    // Conclusion / key numbers shown in a box at the very top of the
    // article (AI-friendly form: conclusion and figures first).
    // One string per line.
    summary: z.array(z.string()).default([]),
    // FAQ entries. When present, they are rendered as a visible FAQ
    // section AND emitted as FAQPage JSON-LD. Omit when there is no FAQ.
    faq: z
      .array(z.object({ q: z.string(), a: z.string() }))
      .default([]),
    // Procedure steps for a visible "手順" section AND HowTo JSON-LD.
    // `name` is a short step title, `text` the instruction. Omit when
    // the article is not a procedure.
    howtoSteps: z
      .array(z.object({ name: z.string(), text: z.string() }))
      .default([]),
    // Sources cited by the article (official pages etc.), rendered as a
    // visible source list at the end of the article.
    sources: z
      .array(z.object({ label: z.string(), url: z.string().url().optional() }))
      .default([]),
    // Short lines shown in the printable one-page procedure sheet.
    sheetSteps: z.array(z.string()).default([]),
    sheetBring: z.array(z.string()).default([]),
  }),
});

export const collections = { articles };
