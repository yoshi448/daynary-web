# Daynary Web

iPhone・iPad用のライフログアプリDaynaryの公式サイトです。GitHub Pagesが `main` のルートをそのまま配信します。`.nojekyll` を維持し、ビルドせずに読めるHTML、共通CSS、ローカル画像を使います。

サイトには外部パッケージ、実行するJavaScript、Cookie、広告、トラッカー、解析SDKを追加しません。トップの `application/ld+json` は検索用のデータです。アプリはFirebase AnalyticsとCrashlyticsを利用しています。サイト側の計測方針と分けて扱い、公開前に必ずアプリの実装・ストア申告・ポリシー本文の整合を確認してください。

## 公開URL

| ページ | 日本語 | English |
| --- | --- | --- |
| トップ | [日本語](https://yoshi448.github.io/daynary-web/) | [English](https://yoshi448.github.io/daynary-web/en/) |
| 1日の行動を記録する方法 | [日本語](https://yoshi448.github.io/daynary-web/guides/daily-activity-log/) | [English](https://yoshi448.github.io/daynary-web/en/guides/daily-activity-log/) |
| タイマーを使わずに時間を記録する方法 | [日本語](https://yoshi448.github.io/daynary-web/guides/time-tracking-without-timer/) | [English](https://yoshi448.github.io/daynary-web/en/guides/time-tracking-without-timer/) |
| 日記が続かない人のためのライフログ | [日本語](https://yoshi448.github.io/daynary-web/guides/life-log-without-diary/) | [English](https://yoshi448.github.io/daynary-web/en/guides/life-log-without-diary/) |
| 何に時間を使っているか調べる方法 | [日本語](https://yoshi448.github.io/daynary-web/guides/where-time-goes/) | [English](https://yoshi448.github.io/daynary-web/en/guides/where-time-goes/) |
| 毎日の生活リズムを可視化する方法 | [日本語](https://yoshi448.github.io/daynary-web/guides/daily-routine/) | [English](https://yoshi448.github.io/daynary-web/en/guides/daily-routine/) |
| 睡眠時間と日中の活動を比較する方法 | [日本語](https://yoshi448.github.io/daynary-web/guides/sleep-and-activities/) | [English](https://yoshi448.github.io/daynary-web/en/guides/sleep-and-activities/) |

次の3ページは同一URLに両言語を掲載し、英語のリンクからは `#english` に移動します。

- [プライバシーポリシー](https://yoshi448.github.io/daynary-web/privacy/)
- [利用規約](https://yoshi448.github.io/daynary-web/terms/)
- [サポート](https://yoshi448.github.io/daynary-web/support/)

[サイトマップ](https://yoshi448.github.io/daynary-web/sitemap.xml) は上記17件を収録します。エラー用の `404.html` はインデックス対象外です。

## ローカル確認

リポジトリ内で次を実行し、[ローカルのトップ](http://127.0.0.1:8000/daynary-web/) を開きます。公開環境に合わせて `/daynary-web/` を起点にします。隣のリポジトリは配信しません。

```sh
preview=$(mktemp -d)
ln -s "$PWD" "$preview/daynary-web"
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$preview"
# Ctrl+C で停止後、一時リンクと空ディレクトリを片付ける
unlink "$preview/daynary-web"
rmdir "$preview"
```

- 幅320・390・768・1440pxで見出し、画面の切り出し、表、言語切替、FAQとメニューのキーボード操作を確認します。
- 読み込み時の外部通信、画像・CSSのエラー、アンカーのずれを確認します。英語と日本語の同じ記事を往復し、既存ページの `#japanese`、`#english`、サポートの `#delete-data` も確認します。
- App StoreのアプリIDは `6807365304` です。ストア、規約内のApple標準EULA、購読管理、問い合わせ先のリンクを別々に確認します。

## 更新方法

1. 各 `index.html` の `<title>`、`<meta name="description">`、`<main>` 内を直接編集します。ガイドを増やすときは `guides/{slug}/` と `en/guides/{slug}/` に同名で用意し、両トップと関連記事からリンクします。プランと操作名は日米の公開ストアとリリース済みの実装に照合します。
2. 共通のヘッダー、フッター、SEO設定は [tools/sync.py](tools/sync.py)、スタイルは [assets/styles.css](assets/styles.css) で管理します。`python3 tools/sync.py`（Python 3.9以上、標準ライブラリのみ）でこれらのHTMLと `sitemap.xml` を同期します。共通文書の英語本文末尾にある `nav.document-links` の中身も自動更新されます。生成結果を一緒にコミットします。公開サーバーではPythonを使いません。
3. `python3 tools/sync.py --check` で保存済みHTMLを検査します。日英のガイドの対応、必須6テーマのファイルと両トップからのリンク、本文と共通部分の内部リンク、アンカー、画像、CSSへの参照、SVGの参照先、OGP画像、再生成差分を確認します。404画面のリンクも対象です。エラーは終了コードと対象ファイルで報告します。ファイルの書き換えや外部通信はありません。続けて `git diff --check` とブラウザでの表示・外部遷移を確認します。トップ2件の構造化データはSchema.orgのSoftwareApplicationです。未確認の評価やレビューを補わないでください。
4. 配信先のホスト設定は [ホスト直下のrobots.txt](https://yoshi448.github.io/robots.txt) で確認します。このリポジトリの `robots.txt` はプロジェクト配下にあり、ホスト全体のクロールを制御できません。

### プライバシーポリシー

アプリ本体の公開原稿 `docs/legal/PRIVACY_POLICY.md` と日英のアプリ内説明を基に、最終更新日と本文を両言語で合わせます。第3節のHealthKitの保存先、第5節の計測、第8節の第三者サービスは、利用規約・サポートの補足と両トップのFAQも同時に確認します。アプリの実装・Privacy Manifest、Firebaseの設定、日米のストア申告を照合し、申告側に差分がある場合は別途対応します。Webの更新だけではApp Store Connectの回答は変わりません。

### 画像

`assets/{ja,en}-{day,edit,copy,week}.webp` は本体1.0.11のiPhone 17 Pro Max Simulatorで架空データを表示した記録・編集・前日コピー・統計画面です。更新時は日英同じ内容で撮影し、個人情報を含めず、縦横比・画像寸法・代替テキストとCSSの表示範囲を確認します。ガイドの図は記録例を説明するHTMLです。

アプリアイコンは本体のAppIcon、ストアバッジは[Appleの配布素材](https://developer.apple.com/app-store/marketing/guidelines/)を使用しています。見た目を変えたときは共有用画像 `assets/share-{ja,en}.jpg`（1200×630）も見直します。

### App Storeリンクと効果測定

通常は地域指定のない [DaynaryのストアURL](https://apps.apple.com/app/id6807365304) を使用します。公式サイト用のキャンペーンリンクがApp Store Connectで発行された場合は、対象のアプリIDと地域制限の有無を確認し、次の手順で切り替えます。

1. トップと全ガイドの `<main>` 内で、記録例直後の `a.guide-store`、`a.badge`、ダウンロード用の `a.button` のリンク先を発行済みURLへ置き換えます。HTML内の `&` は `&amp;` とし、トークンは自作しません。
2. JSON-LD、プライバシーに関する案内、購読管理は通常URLのままにします。日英のリンクから同じアプリに到達し、クエリが保持されることを確認します。
3. 公開前後を同じ30日単位で比較し、初回ダウンロードと国別推移を見ます。App Store Connectの参照元アプリがChatGPTの流入、Web参照元や公式サイト専用キャンペーンの流入、判別できない流入を区別します。公式サイト経由だけでは、その前の検索やAIの紹介元は特定できません。
