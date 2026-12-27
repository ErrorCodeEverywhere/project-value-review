# Project Value Review · 项目价值评审

**在继续开发之前，先判断下一笔投入值不值得。**

[English](README.md) · [评审案例](examples/software-review.md) · [竞品对照与回答](benchmarks/RESULTS.zh-CN.md) · [MIT + NO CLAUDE · MITNC-1.0](LICENSE)

适合已经有原型、用户记录或几轮开发历史的项目。仓库名是 `project-value-review`，调用名保留 `$project-review`。

## 一个值得保留、却不值得重写的功能

虚构借用服务台半年内完成 660 次扫码登记，没有误记。重写要花 90 小时，最多省 4 小时。跨站归还却每周有 5 次需要主管代办。给同名物品加站点标签，若试点效果持续，扣除 12 小时投入后预计一年净省 13 小时。

下表只摘两行。当前和预期都看志愿者能否独立完成任务。增量比较未来一年投入与最好的可行替代。置信度依次对应三列。

| 具体提案 | 当前表现 | 现行规划预期 | 追加投入价值 | 置信度 | 取舍 |
|---|---|---|---|---|---|
| 等效重写扫码登记 | 🔵 高 | 🔵 高 | 🟤 极低 | 充分／充分／充分 | 保留原版，停止重写 |
| 跨站归还增加标签 | 🟡 中 | 🟢 较高 | 🟢 较高 | 充分／有限／有限 | 限定投入，跨周期复核 |

七档依次为 🟣 极高、🔵 高、🟢 较高、🟡 中、🟠 较低、🔴 低、🟤 极低。⚪ 未验证、⚪ 未开发、➖ 不适用不参与排序。完整评审先看个人、产品、工程、创新、科研、竞争、盈利、出售、开源和职业价值，再按模块给出行动和复评条件。理论潜力单列，不计总分。

## 如何使用

**从 GitHub 安装到当前项目。** 先确认项目内没有同名技能。在项目根目录执行下面的命令，需 Node.js 22.20 或以上版本。安装器会自动从默认分支复制到 `.agents/skills/project-review`。版本号固定的是安装器。要固定技能版本，可以下载 [v0.1.0-rc.2 源码](https://github.com/ErrorCodeEverywhere/project-value-review/releases/tag/v0.1.0-rc.2) 后手动安装。

~~~sh
npx --yes skills@1.12.2 add ErrorCodeEverywhere/project-value-review --skill project-review -a codex -y --copy
~~~

**手动安装及调用**

1. 只复制 [skills/project-review](skills/project-review) 整个目录到客户端支持的用户级技能目录。支持通用目录的客户端可使用 `~/.agents/skills/project-review/`。确认入口和两个相对引用都能读。已有同名技能或目录联接时先核对来源，避免覆盖。[安装命令](README.md#run-it)
2. 开一个新会话，直接说“请用 $project-review 全面评审当前项目，说明保留什么、先验证什么、哪些应暂停、何时复评。保持只读，直接在聊天中回答。”
3. 如需独立复评，第一轮先不给旧分，只交付首评。第二轮再发旧表。已经看到旧评时，应披露独立性的限制。
4. 卸载前核实路径并保留个人改动，只移除自己安装的副本。遇目录联接先确认目标，不要删除共享原件。

### 客户端找到了技能，却读不全

Codex 通过了本地评审。DeepSeek Harness 只验证到加载器和原生工具。Antigravity CLI 能发现入口，但本次严格权限下拒绝读取。Gemini 在另行提供完整通用规则后完成了虚构题评分。以上是特定环境记录，不保证各版本的自动加载。

可用 [README 中的离线导出命令](README.md#when-a-client-can-see-the-skill-but-cannot-read-it)生成单个 Markdown，将它和授权范围内的题面交给其他 Agent。只需 Python 3.10 或以上版本的标准库。快照不自动跟随升级。常规评审不要求执行脚本。只读是工作约定，文件权限仍由宿主负责。

## 和普通提示词相比，测出了什么？

六种方法在四个虚构案例及材料更新后的八次决定上全部一致。另一道开放题中，完整版与简化版都主动算出了模块交互差。接受等价算式时，普通提示词和两套竞品也拿到了全部检查项。完整版的回答最长。**本次没有证明它能提高决策准确率。**

问题简单时，先用一句清楚的提示。项目跨过多次改版、旧评相互冲突或希望保留长期复查依据时，可以试用这套方法。[查看评测结果和限制](benchmarks/RESULTS.zh-CN.md)

## 许可证

从 `v0.1.0-rc.2` 起，项目采用 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE)，属于源码可用许可。第 2 条排除了 Anthropic 及许可中定义的相关主体。第 2(c) 条保留了独立用户为自身、非 Anthropic 目的选择工具的权利。再分发时须保留许可通知与排除条款，具体以[许可全文](LICENSE)为准。

本版采用[原始 1.0 文本](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE)，仅替换项目版权署名。新版不提供另选标准 MIT 的选项，且不符合 [OSI 开源定义第 5 条](https://opensource.org/osd)。[已发布的 v0.1.0-rc.1](https://github.com/ErrorCodeEverywhere/project-value-review/blob/v0.1.0-rc.1/LICENSE) 仍按 MIT 许可提供，原有授权不受本次变更影响。

## 文件导航

- [技能入口](skills/project-review/SKILL.md) · [评分标准](skills/project-review/references/rating-criteria.md) · [证据和决策](skills/project-review/references/evidence-and-decisions.md)
- [科研课题](examples/research-review.md) · [合作桌游](examples/game-review.md) · [实体产品](examples/physical-product-review.md)
- [历史校准实验](validation/protocol.md) · [反馈与贡献](CONTRIBUTING.md) · [版本记录](CHANGELOG.md)

在仓库根目录运行 `python -I -B tools/verify.py` 可离线核对结构、导出、案例算术和记录。复算不会重新调用模型。公开反馈请只使用虚构或确实获准公开的材料。
