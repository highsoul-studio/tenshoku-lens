<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-ja-dark.png">
    <img src="docs/images/banner-ja-light.png" alt="tenshoku-lens: 日本での転職を、自分の希望条件で採点する" width="100%">
  </picture>
</p>

<p align="center">
  <a href="README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-en-off-dark.png"><img src="docs/images/lang-en-off-light.png" width="112" height="36" alt="English"></picture></a>
  <a href="README.ko.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ko-off-dark.png"><img src="docs/images/lang-ko-off-light.png" width="112" height="36" alt="한국어"></picture></a>
  <a href="README.ja.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ja-on-dark.png"><img src="docs/images/lang-ja-on-light.png" width="112" height="36" alt="日本語"></picture></a>
  <a href="README.zh.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-zh-off-dark.png"><img src="docs/images/lang-zh-off-light.png" width="112" height="36" alt="中文"></picture></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-141A26" alt="MIT">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-0E8A8A" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/Codex-AGENTS.md-2D5BD3" alt="Codex AGENTS.md">
  <img src="https://img.shields.io/badge/report-EN_·_KO_·_JA_·_ZH-8A4FB7" alt="EN KO JA ZH">
</p>

日本で転職活動をすると、たいてい複数の転職エージェントに同時に登録します。リクルートエージェント、doda、ワークポート、Geekly、マイナビなどがそれぞれメールやスカウト、おすすめ求人を送ってきて、求人票ごとに年収・残業・応募要件の書き方も少しずつ違います。tenshoku-lens は Claude Code と Codex で使うプラグインで、それらを代わりに読み、自分が大事にしている基準で採点して1枚のレポートにまとめます。

## プロンプト1つで始める

空のフォルダで Claude Code を開き、下の文を貼り付けてください。エージェントが足りないものを確認し、インストールの前には必ず確認を取り、準備ができたらインタビューを始めます。

```text
tenshoku-lens を準備して、日本での転職レポートを始めて。1ステップずつ進めて、何かをインストールしたり設定を変えたりする前には必ず私に確認して。

1. プラグイン: tenshoku-lens プラグインが入っているか確認して。なければ次を実行して。
   claude plugin marketplace add highsoul-studio/tenshoku-lens
   claude plugin install tenshoku-lens@tenshoku-lens
   インストール後も /tenshoku-lens:start が使えなければ、Claude Code を再起動してこのプロンプトをもう一度貼るように伝えて。
2. Python: python3 が動くか確認して。動かなければ私のOSに合ったインストール方法を教えて。
3. メール: 私のメールを検索できるか(Gmail または Outlook のコネクタ)確認して。できなければ接続方法を順に案内して待って。接続しない場合はメールをチャットに貼るね。
4. ブラウザ: 求人サイトにログイン済みのブラウザを使えるか確認して(例: Aside、ego lite、Claude in Chrome)。使えなければ選択肢と、それぞれのセットアップ手順の場所を教えて待って。パスワードと認証コードは絶対に入力しないで。ログインは私が自分でする。
5. サイト: 私が使っている転職サイトを聞いて、そのブラウザで1つずつ自分でログインさせて。
6. /tenshoku-lens:start を実行して、日本語でインタビューを始めて。
```

<details>
<summary>Codex で使う場合</summary>

```text
tenshoku-lens を準備して、日本での転職レポートを始めて。1ステップずつ進めて、何かをインストールしたり設定を変えたりする前には必ず私に確認して。

1. このフォルダになければ https://github.com/highsoul-studio/tenshoku-lens を clone して、AGENTS.md を読んでその通りに進めて。
2. python3 が動くか確認して。動かなければ私のOSに合ったインストール方法を教えて。
3. MCP サーバーで私のメール(Gmail または Outlook)を検索できるか確認して。できなければ Codex の設定に追加する方法を順に案内して待って。接続しない場合はメールをチャットに貼るね。
4. 求人サイトにログイン済みのブラウザを使えるか確認して(例: Aside、ego lite)。使えなければ選択肢と、それぞれのセットアップ手順の場所を教えて待って。パスワードと認証コードは絶対に入力しないで。ログインは私が自分でする。
5. 私が使っている転職サイトを聞いて、そのブラウザで1つずつ自分でログインさせて。
6. 日本語でインタビューを始めて。
```

</details>

最後の行の言語を変えれば、インタビューとレポートを英語、韓国語、中国語でも作れます。

## 流れ

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow-ja-dark.png">
  <img src="docs/images/flow-ja-light.png" alt="インタビュー、収集、分析、レポート" width="100%">
</picture>

1. インタビュー。1問ずつ、回答の候補と一緒に聞きます。日本国籍か就労ビザか(在留資格の種類)、希望の仕事、年収、そして残業・年収・自社プロダクト・通勤・職種の優先順位です。順位は40・20・15・15・10点の配点になり、書類通過の可能性20点が加わります。レポートの見た目もここで決めます。
2. 収集。使っている転職エージェントのメールを探し、ログイン済みのブラウザでおすすめ求人とスカウトのページを開きます。読むだけです。
3. 分析。譲れない条件に合わない求人は理由を付けて除外リストへ。残りは採点します。最寄り駅からの通勤時間と、毎月確実にもらえる給与(基本給、固定残業代、固定手当。賞与は除く)も計算します。
4. レポート。すべてを `data.json` にまとめ、小さなスクリプトがどのブラウザでも開ける HTML ファイル1つにします。頼めば、スマホで見られる非公開の Claude アーティファクトにもします。

## レポートの画面

下の画面は同梱のサンプルデータです。人物も会社もすべて架空です。

<img src="docs/images/light-ja.png" alt="レポートの全体" width="100%">

<table>
  <tr>
    <td width="40%"><img src="docs/images/dark-ja.png" alt="ダークモードの企業カード"></td>
    <td width="40%"><img src="docs/images/matrix-ja.png" alt="条件の合致度と通過の可能性"></td>
    <td width="20%"><img src="docs/images/mobile-ja.png" alt="スマートフォン表示"></td>
  </tr>
</table>

レポートには、プロフィールの要約、サイトごとのプロフィール点検(古いままの現年収など)、企業カード、条件の合致度×通過の可能性の散布図、通勤時間、求人の下限額と実際の保証額の比較、並べ替えできるランキングと詳細パネル、理由別の除外求人、次にやることが入ります。

画面の言語は英語、韓国語、日本語、中国語(簡体字)で、自動・ライト・ダークのテーマを選べます。不要なセクションは隠せます。

```json
"display": { "lang": "ja", "theme": "dark", "hide": ["commute"] }
```

企業メモや除外理由など、データの中の文章はエージェントが選んだ言語で書きます。言語別のサンプルは `skills/report/references/` にあります(`sample.ja.json`、`sample.ko.json`、`sample.zh.json`、英語は `sample.json`)。

## 必要なもの

| | 何を | なぜ |
|---|---|---|
| エージェント | Claude Code(または Codex) | インタビューと分析を進めます |
| メール | 自分の Claude の設定で接続した Gmail または Outlook のコネクタ | 転職エージェントのメールを探します。メールを貼り付けても使えます |
| ブラウザ | [Aside](https://aside.com)、[ego lite](https://lite.ego.app/)([GitHub](https://github.com/citrolabs/ego-lite))、Claude in Chrome | ログイン済みのサイトを読みます。Aside と ego lite はエージェントが CLI で操作します。PDF・スクリーンショット・本文のコピーでも渡せます |
| Python 3 | | HTML レポートを作ります。なければテンプレートを開いて `data.json` を貼り付けます |

## 手動でインストールする

Claude Code:

```text
/plugin marketplace add highsoul-studio/tenshoku-lens
/plugin install tenshoku-lens@tenshoku-lens
```

そのあと `/tenshoku-lens:start` を実行します。ダウンロードしたフォルダで試すなら `claude --plugin-dir ./tenshoku-lens` を使います。

Codex などほかのエージェント: このリポジトリを clone してエージェントで開きます。どのファイルをどの順で読むかは `AGENTS.md` に書いてあります。

## 作られるファイル

エージェントは今のフォルダに `tenshoku/` を作ります。

| ファイル | 中身 |
|---|---|
| `tenshoku/config.json` | インタビューの回答とスコア表 |
| `tenshoku/jobs.json` | 求人ごとに抜き出した事実 |
| `tenshoku/data.json` | レポートに必要なすべてのデータ |
| `tenshoku/tenshoku-report.html` | レポート |

新しいメールが届いたら、もう一度収集するよう頼んでください。新しい求人を足し、既存の求人の状態(応募済み、不合格、辞退)を更新してレポートを作り直します。

## スマホで見る

「スマホで見たいからレポートをアーティファクトにして」と頼むと、Claude が自分のアカウントに非公開の[アーティファクト](https://code.claude.com/docs/en/artifacts)を作り、リンクを返します。スマホで同じ Claude アカウントにログインして開いてください。レポートを作り直すと、同じリンクの中身が更新されます。アーティファクトを使えるプランの claude.ai アカウントで Claude Code にログインしている必要があります。使えない場合や Codex では、HTML ファイルで受け取ります。

## データの扱いと、エージェントがしないこと

`tenshoku/` には職歴、年収、応募状況が入り、`.gitignore` でコミットから外れます。エージェントが読んだメールと求人の内容は、使っている AI サービス(Claude、ChatGPT など)に送られます。できあがったレポートは HTML ファイル1つで、どこにもデータを送りません。アーティファクトを頼んだ場合は、年収や応募状況を含むレポート全体が自分の claude.ai アカウントに保存されます。自分で共有しない限り、見られるのは自分だけです。求人票の多くは第三者提供が禁止されているので、レポートは本人の検討用にだけ使ってください。

エージェントは代わりにログインせず、パスワードや認証コードも入力しません。特定の求人について自分で頼んで確認するまで、応募・辞退・返信はしません。OpenWork などの企業口コミサイトは規約で自動収集が禁止されているので収集しません。企業メモは自分で書き足せます。求人票にない数字を作ることもしません。

## リポジトリの構成

```
.claude-plugin/        plugin.json, marketplace.json
skills/
  start/               入口と準備の確認
  interview/           インタビューとスコア表
  collect/             メールとログイン済み求人サイトの読み取り
  analyze/             採点、除外、通勤、実際の給与
  report/              データスキーマ、サンプル、HTML テンプレート、ビルドスクリプト
AGENTS.md              Codex などほかのエージェント向けの同じ手順
docs/images/           バナーとスクリーンショット(サンプルデータのみ)
```

## コントリビュート

Issue と Pull Request を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を見てください。

## ライセンス

[MIT](LICENSE) © 2026 HIGHSOUL STUDIO
