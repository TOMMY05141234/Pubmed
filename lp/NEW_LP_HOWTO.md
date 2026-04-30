# LP 高速量産 ガイド

## 新しいLPを追加する手順（3分）

1. `configs/sample_supplement.py` をコピーして `configs/your_product.py` を作る
2. `CONFIG` の各値を書き換える（日本語でOK）
3. `app.py` の `LP_ROUTES` に1行追加する

```python
LP_ROUTES = {
    "supplement": "sample_supplement",
    "new_product": "your_product",   # ← 追加
}
```

4. `python lp/app.py` を起動して `http://localhost:5001/lp/new_product` で確認

## カスタマイズできる主な変数

| 変数 | 説明 |
|------|------|
| `brand_color` | メインカラー（例: `#6C63FF`） |
| `accent_color` | アクセントカラー・CTAボタン色 |
| `cta_url` | アフィリンク（UTMパラメータ付きで） |
| `hero_title_line1/2` | メインキャッチコピー |
| `pains` | 悩みリスト（icon/title/textで追加） |
| `benefits` | ベネフィット（icon/title/text） |
| `steps` | ステップ説明 |
| `testimonials` | 口コミ（name/role/quote） |
| `faqs` | FAQ（q/a） |

## Google広告対応チェックリスト

- [ ] `meta_title` にキーワードを含める
- [ ] `cta_url` に UTM パラメータを追加（`utm_source=google&utm_medium=cpc&utm_campaign=xxx`）
- [ ] フッターの「特定商取引法」「プライバシーポリシー」ページを用意する
- [ ] 薬機法に注意：「痩せる」→「体重管理をサポート」などに言い換える
- [ ] `<head>` の Google Ads コンバージョンタグのコメントを外してタグIDを入れる

## ホスティング例

- **Vercel / Netlify**: `lp/templates/lp_base.html` を静的HTMLとして出力してデプロイ
- **VPS + nginx**: このFlaskアプリをそのままデプロイ
- **Cloudflare Pages**: configをJSONにすれば静的生成も可能
