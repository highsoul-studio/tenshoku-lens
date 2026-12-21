<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-zh-dark.png">
    <img src="docs/images/banner-zh-light.png" alt="tenshoku-lens:在日本跳槽,按你真正想要的条件给职位打分" width="100%">
  </picture>
</p>

<p align="center">
  <a href="README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-en-off-dark.png"><img src="docs/images/lang-en-off-light.png" width="112" height="36" alt="English"></picture></a>
  <a href="README.ko.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ko-off-dark.png"><img src="docs/images/lang-ko-off-light.png" width="112" height="36" alt="한국어"></picture></a>
  <a href="README.ja.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ja-off-dark.png"><img src="docs/images/lang-ja-off-light.png" width="112" height="36" alt="日本語"></picture></a>
  <a href="README.zh.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-zh-on-dark.png"><img src="docs/images/lang-zh-on-light.png" width="112" height="36" alt="中文"></picture></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-141A26" alt="MIT">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-0E8A8A" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/Codex-AGENTS.md-2D5BD3" alt="Codex AGENTS.md">
  <img src="https://img.shields.io/badge/report-EN_·_KO_·_JA_·_ZH-8A4FB7" alt="EN KO JA ZH">
</p>

在日本找工作,通常要同时注册好几家人才中介。Recruit Agent、doda、Workport、Geekly、Mynavi 等各自发来邮件、猎头邀请和"推荐职位",每份招聘信息对年薪、加班和要求的写法也都不太一样。tenshoku-lens 是用于 Claude Code 和 Codex 的插件,替你读完这些内容,按你看重的标准打分,整理成一份报告。

## 用一段提示词开始

在空文件夹里打开 Claude Code,粘贴下面这段。代理会检查缺少什么,安装前先征求你的同意,准备好后开始访谈。

```text
帮我准备 tenshoku-lens,并开始我的日本跳槽报告。一步一步来,安装任何东西或修改任何设置之前都先问我。

1. 插件:检查是否已安装 tenshoku-lens 插件。如果没有,运行
   claude plugin marketplace add highsoul-studio/tenshoku-lens
   claude plugin install tenshoku-lens@tenshoku-lens
   安装后如果 /tenshoku-lens:start 仍不可用,请告诉我重启 Claude Code 并重新粘贴这段提示词。
2. Python:检查 python3 能否运行。不能的话,告诉我适合我系统的安装方法。
3. 邮件:检查你能否搜索我的邮件(Gmail 或 Outlook 连接器)。不能的话,一步步教我连接并等我完成。如果我不想连接,我会把邮件粘贴到对话里。
4. 浏览器:检查你能否使用我已经登录招聘网站的浏览器(例如 Aside、ego lite 或 Claude in Chrome)。不能的话,列出可选项和各自的安装说明,然后等我。绝对不要输入我的密码和验证码,登录由我自己完成。
5. 网站:问我在用哪些招聘网站,让我在那个浏览器里逐个自己登录。
6. 运行 /tenshoku-lens:start,用中文开始访谈。
```

<details>
<summary>使用 Codex 时</summary>

```text
帮我准备 tenshoku-lens,并开始我的日本跳槽报告。一步一步来,安装任何东西或修改任何设置之前都先问我。

1. 如果这个文件夹里没有,就 clone https://github.com/highsoul-studio/tenshoku-lens,读它的 AGENTS.md 并照着做。
2. 检查 python3 能否运行。不能的话,告诉我适合我系统的安装方法。
3. 检查你能否通过 MCP 服务器搜索我的邮件(Gmail 或 Outlook)。不能的话,一步步教我把它加到 Codex 配置里并等我完成。如果我不想连接,我会把邮件粘贴到对话里。
4. 检查你能否使用我已经登录招聘网站的浏览器(例如 Aside 或 ego lite)。不能的话,列出可选项和各自的安装说明,然后等我。绝对不要输入我的密码和验证码,登录由我自己完成。
5. 问我在用哪些招聘网站,让我在那个浏览器里逐个自己登录。
6. 用中文开始访谈。
```

</details>

把最后一行的语言换掉,就能用英语、韩语或日语进行访谈和生成报告。

## 流程

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow-zh-dark.png">
  <img src="docs/images/flow-zh-light.png" alt="访谈、收集、分析、报告" width="100%">
</picture>

1. 访谈。一次问一个问题,并给出候选答案:日本国籍还是持工作签证(哪种在留资格)、想做的工作、年薪,以及加班、年薪、自有产品、通勤、职种的优先顺序。排名会变成 40、20、15、15、10 分的权重,再加上 20 分的简历通过可能性。报告的外观也在这时决定。
2. 收集。在邮件里找你所用中介发来的邮件,再在已登录的浏览器里打开推荐职位和猎头邀请页面。只读取,不操作。
3. 分析。违反你底线条件的职位连同原因放进排除列表,其余职位打分。同时计算从你家附近车站出发的通勤时间,以及每月确定能拿到的工资(基本工资、固定加班费和固定津贴,不含奖金)。
4. 报告。所有内容汇总到 `data.json`,一个小脚本把它生成为任何浏览器都能打开的 HTML 文件。如果你提出要求,Claude 还会把它做成可以在手机上查看的私密 Artifact。

## 报告界面

下面的截图使用随附的示例数据,人物和公司都是虚构的。

<img src="docs/images/light-zh.png" alt="报告总览" width="100%">

<table>
  <tr>
    <td width="40%"><img src="docs/images/dark-zh.png" alt="深色模式下的公司卡片"></td>
    <td width="40%"><img src="docs/images/matrix-zh.png" alt="条件匹配度与通过可能性"></td>
    <td width="20%"><img src="docs/images/mobile-zh.png" alt="手机界面"></td>
  </tr>
</table>

报告包含个人概况、各网站上个人资料的检查(例如过时的当前年薪)、公司卡片、条件匹配度×通过可能性散点图、通勤时间、招聘下限与实际保障金额的对比、可排序的排名和详情面板、按原因分组的已排除职位,以及下一步要做的事。

界面语言有英语、韩语、日语和简体中文,可选自动、浅色和深色主题。不需要的部分可以隐藏:

```json
"display": { "lang": "zh", "theme": "dark", "hide": ["commute"] }
```

公司备注、排除原因等数据里的文字,由代理用你选择的语言书写。各语言的示例在 `skills/report/references/`(`sample.zh.json`、`sample.ko.json`、`sample.ja.json`,英语为 `sample.json`)。

## 需要准备什么

| | 什么 | 为什么 |
|---|---|---|
| 代理 | Claude Code(或 Codex) | 进行访谈和分析 |
| 邮件 | 在你自己的 Claude 设置里连接的 Gmail 或 Outlook 连接器 | 查找中介邮件。也可以直接粘贴邮件 |
| 浏览器 | [Aside](https://aside.com)、[ego lite](https://lite.ego.app/)([GitHub](https://github.com/citrolabs/ego-lite))或 Claude in Chrome | 读取已登录的网站。代理通过命令行操作 Aside 和 ego lite。也可以提供 PDF、截图或复制的正文 |
| Python 3 | | 生成 HTML 报告。没有的话,打开模板页面粘贴 `data.json` |

## 手动安装

Claude Code:

```text
/plugin marketplace add highsoul-studio/tenshoku-lens
/plugin install tenshoku-lens@tenshoku-lens
```

然后运行 `/tenshoku-lens:start`。想用下载的文件夹试用,可以用 `claude --plugin-dir ./tenshoku-lens`。

Codex 和其他代理:clone 本仓库并用代理打开。`AGENTS.md` 写明了按什么顺序读哪些文件。

## 生成的文件

代理会在当前文件夹里创建 `tenshoku/`:

| 文件 | 内容 |
|---|---|
| `tenshoku/config.json` | 访谈回答和评分表 |
| `tenshoku/jobs.json` | 从每份招聘信息中提取的事实 |
| `tenshoku/data.json` | 报告所需的全部数据 |
| `tenshoku/tenshoku-report.html` | 报告 |

收到新邮件后,让它再收集一次即可。它会添加新职位,更新已有职位的状态(已投递、未通过、已撤回),并重新生成报告。

## 在手机上查看

对它说"把报告做成 Artifact,我想在手机上看",Claude 就会在你的账号里创建一个私密的 [Artifact](https://code.claude.com/docs/en/artifacts) 并给你链接。在手机上登录同一个 Claude 账号即可打开。重新生成报告后,同一个链接的内容会更新。前提是 Claude Code 已登录 claude.ai 账号,且所用套餐支持 Artifact。不满足条件或使用 Codex 时,你会得到 HTML 文件。

## 你的数据,以及代理不会做的事

`tenshoku/` 里有你的工作经历、年薪和投递状态,`.gitignore` 会把它排除在提交之外。代理读取的邮件和招聘信息会发送给你使用的 AI 服务(如 Claude、ChatGPT)。生成的报告是一个 HTML 文件,不会把数据发送到任何地方。如果你要求做成 Artifact,包括年薪和投递状态在内的整份报告会保存在你的 claude.ai 账号里。除非你自己分享,否则只有你能看到。大多数招聘信息禁止向第三方提供,请只把报告用于自己查看。

代理不会替你登录,也不会输入密码或验证码。除非你针对某个职位明确提出并确认,否则它不会投递、撤回或回复任何人。OpenWork 等公司点评网站的条款禁止自动收集,所以它不会收集;你可以自己手写公司备注。它也不会编造招聘信息里没有的数字。

## 仓库结构

```
.claude-plugin/        plugin.json, marketplace.json
skills/
  start/               入口和准备检查
  interview/           访谈和评分表
  collect/             读取邮件和已登录的招聘网站
  analyze/             打分、排除、通勤、实际工资
  report/              数据结构、示例、HTML 模板、构建脚本
AGENTS.md              给 Codex 等其他代理的同一流程
docs/images/           横幅和截图(仅示例数据)
```

## 参与贡献

欢迎提交 Issue 和 Pull Request。请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

[MIT](LICENSE) © 2026 HIGHSOUL STUDIO
