# Shadowrocket 分流规则

Clash Verge / Mihomo 用户请看 [Clash 规则集和使用方法](#clash-verge--mihomo)。原有 Shadowrocket 订阅路径不变。

共 25 个上游规则集和 6 个自定义规则集，按现有策略组命名。使用前请确认配置中已有对应的代理分组。GitHub 使用 PROXY。

将以下内容放在现有配置的 `[Rule]` 开头，替换相应的上游规则集引用。保留原配置中的其他规则和兜底策略。

```ini
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/ai.list,AI
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/youtube.list,YouTube
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Netflix.list,Netflix
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Disney.list,Disney+
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Spotify.list,Spotify
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Telegram.list,Telegram
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/PayPal.list,PayPal
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Twitter.list,Twitter
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Facebook.list,Facebook
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Amazon.list,Amazon
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/GitHub.list,PROXY
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Microsoft.list,微软服务
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Google.list,谷歌服务
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Apple.list,苹果服务
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/BiliBili.list,哔哩哔哩
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/TikTok.list,TikTok
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/game.list,游戏平台
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/NetEaseMusic.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Baidu.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/DouBan.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/WeChat.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Sina.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Zhihu.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/XiaoHongShu.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/DouYin.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/kk.list,DIRECT,extended-matching
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/Social.list,PROXY
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/Media.list,PROXY
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/Developer.list,PROXY
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/Network.list,PROXY
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/Proxy.list,PROXY
```

## 自定义规则

[kk.list](custom/kk.list) 中的域名按 DIRECT 处理，前面的服务规则优先。编辑 [AI.list](custom/AI.list) 可以补充 Meta Muse 等 AI 域名，运行同步后会合并进 [ai.list](rules/ai.list)。Meta 登录与账号中心也可能供其他 Meta 服务使用。

在 custom 目录中添加规则，每行一条，例如 `DOMAIN-SUFFIX,example.com`。在对应文件已有实际规则后，把下面相应的引用放在其他规则集之前。

```ini
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/Reject.list,REJECT
RULE-SET,https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/custom/Direct.list,DIRECT
```

## 同步与来源

GitHub Actions 每天按 UTC 20:17 计划运行，也可手动运行 Sync public rules。同步 rules 目录及其中的 Clash 版本。客户端需要更新规则集才能读到新内容。

源文件来自 [Perfect-Rules](https://github.com/n0de-sudo/Perfect-Rules) 和 [ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)（后者采用 [GPL-2.0](LICENSE-ios_rule_script)）。原始规则归各自作者所有。

- [ai.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/ai.list)
- [youtube.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/youtube.list)
- [Netflix.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Netflix.list)
- [Disney.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Disney.list)
- [Spotify.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Spotify.list)
- [Telegram.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Telegram.list)
- [PayPal.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/PayPal.list)
- [Twitter.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Twitter.list)
- [Facebook.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Facebook.list)
- [Amazon.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Amazon.list)
- [GitHub.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/GitHub.list)
- [Microsoft.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Microsoft.list)
- [Google.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Google.list)
- [Apple.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/Apple.list)
- [BiliBili.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/BiliBili.list)
- [TikTok.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/TikTok.list)
- [game.list](https://raw.githubusercontent.com/n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/game.list)
- [NetEaseMusic.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/NetEaseMusic/NetEaseMusic.list)
- [Baidu.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Baidu/Baidu.list)
- [DouBan.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/DouBan/DouBan.list)
- [WeChat.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/WeChat/WeChat.list)
- [Sina.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Sina/Sina.list)
- [Zhihu.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Zhihu/Zhihu.list)
- [XiaoHongShu.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/XiaoHongShu/XiaoHongShu.list)
- [DouYin.list](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/DouYin/DouYin.list)

## 维护域名

custom 目录的同名服务文件在同步时自动合入 rules 并按行去重。AI.list 对应 ai.list。Social、Media、Developer、Network、Proxy 分别用于社交通讯、媒体、开发工具、网络检测和其他代理请求，直接由客户端引用。


## Clash Verge / Mihomo

[规则文件](rules/Clash/) · [数量与跳过项](rules/Clash/counts.json) · [自动同步记录](https://github.com/kizen88/Shadowrocket-Rules/actions/workflows/sync.yml)

所有文件均为 classical 类型的 YAML 规则集，不含节点。下面是给已有配置的引用示例，`Proxy` 需对应已有代理组。请将规则放在兜底规则前，保留其他需要的规则。

```yaml
rule-providers:
  kk-ai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/kizen88/Shadowrocket-Rules/main/rules/Clash/ai.yaml
    path: ./ruleset/kizen88/ai.yaml
    interval: 86400
rules:
  - RULE-SET,kk-ai,Proxy,no-resolve
```

- 每天 UTC 20:17 的 Sync public rules 任务会先同步上游与手工补充，再生成 Clash 版本，一起提交。也可在 Actions 中手动运行。客户端按自己的间隔拉取更新。
- 继续在 `custom/` 维护手工条目。服务规则合入同名上游列表，`custom/AI.list` 合入 `rules/ai.list`。独立列表 kk、Social、Media、Developer、Network、Proxy 分别生成同名 YAML。预留的 Direct、Reject 空模板不发布。
- 不要编辑生成的 `rules/Clash/` 文件。主清单的来源、授权和顺序见上文。HOST 系列转为 DOMAIN 系列，地址段按 IP 版本归类，去掉源策略名。USER-AGENT 和 URL-REGEX 不等价于域名匹配，仅保留在原始文件，按文件统计跳过数量。
- 使用 Python 3 运行 `python3 scripts/test_clash.py` 可离线测试。运行 `python3 scripts/clash.py` 从已合并的本地列表重新生成。运行 `python3 scripts/sync.py` 会访问上游并合入手动规则。遇到未知格式、无有效规则或下载失败时任务报错，仓库保留上次成功的版本。
