# Project Value Review · 项目价值评审

**在继续开发之前，先判断下一笔投入值不值得。**

[English](README.md) · [示例评审](examples/software-review.md) · [竞品对照评测](benchmarks/RESULTS.zh-CN.md) · [许可条款（MITNC-1.0）](LICENSE)

一套面向存量项目的只读 [Agent Skill](https://agentskills.io/specification)，适合已经有原型、使用记录或多轮开发历史的项目。它帮助开发者、研究者和独立创作者把“已有成果好不好”和“下一笔投入值不值”拆开判断，提供七档彩色评级、独立置信度以及先盲评再对照的历史校准机制。

> 仓库名：`project-value-review` · 技能调用名：`project-review`（`$project-review`）

## 为什么做这个工具

普通的 AI 评审提示词擅长挑代码问题或夸方向重要，但很少帮你算清一件事：**一个已经很好用的功能，是否真的值得再花几十小时重写？**

在[虚构的软件评审案例](examples/software-review.md)中，三个服务台半年内零误记完成 660 次扫码登记。重写要花 90 小时，一年最多省 4 小时。暂停中的规划保留扫码登记，为跨站归还增加站点标签，一年有望净省 13 小时。完整愿景还要让站点改名后仍能识别物品，前提是各站能读取稳定编号。若各站目录冲突，愿景价值会下降。

| 具体提案 | 当前 | 规划 | 愿景 | 下一笔投入的增量 | 置信度（当前／规划／愿景／增量） | 取舍 |
|---|---|---|---|---|---|---|
| 等效重写扫码登记 | 🔵 高 | 🔵 高 | 🔵 高 | 🟤 极低 | 充分／充分／有限／充分 | 保留原版，停止重写 |
| 跨站归还增加标签 | 🟡 中 | 🟢 较高 | 🔵 高 | 🟢 较高 | 充分／有限／薄弱／有限 | 保持暂停，获准后只试站点标签 |

## 评审会给出什么

完整评审按 **5 组 20 个维度**展开。整体表与模块表都使用四列评级，逐格注明置信度，不计算加权总分。

1. **当前表现**看今天已能做到什么。
2. **现行规划完成后的预期表现**看仍然有效的整条路线图完成后有望做到什么。项目暂停也可以评估这列。
3. **完整产品愿景实现后的潜在价值**看最终形态在明确假设下能带来多大价值，并指出哪些条件会使判断失效。此列不预测交付概率，也不保证用户采用。
4. **下一笔投入的增量价值**比较现在追加某笔投入与最佳可行替代的净收益，计入成本、风险和放弃的机会。

| 分组 | 完整评审的四个判断维度 |
|---|---|
| 需求与个人价值 | 真实需求与需求强度、产品实用价值、个人长期使用、个人学习与能力成长 |
| 研发与运营 | 研发可行性、技术架构与工程质量、长期维护与运营成本、风险与安全性 |
| 创新与验证 | 技术创新性、学术科研价值、证据质量与验证成熟度、技术壁垒与可复制性 |
| 市场与传播 | 市场竞争力、商业化与盈利、项目出售与收购、开源推广 |
| 长期取舍 | 未来发展潜力、战略协同价值、作品集与职业价值、机会成本 |

维护成本越容易承受、风险越可控、他人越难复制同等结果、资源越值得用于本项目，相应的评级越高。其他优势无法抵消未受控的严重风险。详见[各维度七档判据](skills/project-review/references/rating-criteria.md)。验证成熟度衡量项目如何验证主张，置信度反映评审者对判断的把握。结论为负的实验也能有扎实证据。

[八项创新对比](skills/project-review/references/evidence-and-decisions.md)为上述判断提供依据，不额外计分。先比较同一目标下的保留、直接采用、最小适配和完整自研，再看投入这笔时间或资金会放弃什么机会。同一成本只计算一次。

- **模块决策在后：** 将具体模块映射到可观察结果，把**已有成果怎么处置**（保留、复用、退役）和**下一笔投不投**（投入、先验证、暂缓、停止）严格分开，并写明下次复评条件。
- **评级与把握分离。** 采用七档制（🟣 极高、🔵 高、🟢 较高、🟡 中、🟠 较低、🔴 低、🟤 极低），缺少关键依据时标 `⚪ 未验证`，与 `⚪ 未开发`、`➖ 不适用` 分开。愿景价值很高也可以建议暂缓投入。旧三列表的增量对应新版第四列，第三列愿景另评。
- **先独立首评，再校准历史：** 先留存未受旧分影响的判断，再核对过往评审的差异归因，避免盲目沿用过时结论。

## 快速开始

### 通过 skills CLI 安装（Codex）

需 Node.js 22.20+，在目标项目根目录执行以下命令，安装器会将技能复制到 `.agents/skills/project-review`：

~~~sh
npx --yes skills@1.12.2 add ErrorCodeEverywhere/project-value-review --skill project-review -a codex -y --copy
~~~

20 维四列规则在默认分支中。[旧版 v0.1.0-rc.2](https://github.com/ErrorCodeEverywhere/project-value-review/releases/tag/v0.1.0-rc.2) 保留原有量表。

<details>
<summary>手动安装（PowerShell / macOS / Linux）</summary>

将 [skills/project-review](skills/project-review) 整个目录复制到客户端支持的技能目录（如通用目录 `~/.agents/skills/project-review/`），具体防覆盖脚本见 [English README 安装段落](README.md#quick-start)。

</details>

### 启动一次评审

开启全新会话后，直接输入：

> 请用 $project-review 全面评审当前项目，说明保留什么、先验证什么、哪些应暂停、何时复评。保持只读，直接在聊天中回答。

如果要做更干净的历史复评，建议**第一轮只做首评，第二轮再发旧表**；若旧评已提前出现，评审结果会明确披露独立性受限。卸载时请先确认路径及是否为符号链接，仅删除已安装的副本。

## 对照评测与真实边界

已有试点评测使用旧版规则，比较了四个虚构项目及其材料更新和一道开放协同题。下列结果不能证明新版 20 维评审的实际效果。

- **实测结果：** 六种方法在四套核心题的八次决策上完全一致；在开放协同题中，完整版与简化版主动算出了模块交互差，但在接受等价算式的前提下，普通提示词和两套外部技能也覆盖了全部检查项，同时完整版输出篇幅最长。
- **适用边界：** 本次试点**尚未证明它在决策准确率上高于写得清楚的普通提示词**。如果问题简单明确，直接用短提示更省成本；当项目经历多轮迭代、历史结论打架，或需要留下一份跨工程/科研/求职维度、可审计的复盘记录时，这套技能更有价值。

完整过程、对话记录与局限见 [benchmarks/RESULTS.zh-CN.md](benchmarks/RESULTS.zh-CN.md)，早期稳定性与历史校准记录见 [validation/protocol.md](validation/protocol.md)。在仓库根目录运行以下命令可离线复核文档链接、导出脚本与统计记录（不重跑模型）：

~~~sh
python -I -B tools/verify.py
~~~

## 客户端兼容性与离线快照

部分客户端能够发现技能入口，但在默认权限下无法读取相对引用的规则文件。只读是技能工作约定，实际文件权限仍由宿主环境控制。

- **Codex：** 通过了原生发现、规则读取与完整评审。
- **DeepSeek Harness：** 在隔离环境下验证了加载器与原生文件工具读取（未跑模型评分）。
- **Antigravity CLI：** 可发现入口，但在当时测试权限下原生读取被拒；将离线规则文本另行提供后，Gemini 完成了虚构题评审。

在受限客户端中，可用 Python 3.10+ 标准库在本地生成单文件离线快照（命令见 [English README](README.md#client-compatibility--offline-snapshot)），将生成的 `project-review-portable.md` 随评审请求一起交给允许访问的 Agent，并在技能升级后重新导出。

## 文件导航

- **核心规则：** [SKILL.md](skills/project-review/SKILL.md) · [评分标准](skills/project-review/references/rating-criteria.md) · [证据与决策](skills/project-review/references/evidence-and-decisions.md)
- **示例评审：** [软件项目](examples/software-review.md) · [科研课题](examples/research-review.md) · [合作桌游](examples/game-review.md) · [实体产品](examples/physical-product-review.md)
- **评测与文档：** [竞品对照评测](benchmarks/RESULTS.zh-CN.md) · [历史校准实验](validation/protocol.md) · [反馈与贡献](CONTRIBUTING.md) · [版本记录](CHANGELOG.md)

## 许可条款

自 `v0.1.0-rc.2` 起，本项目按 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE) 源码可用许可发布（采用[原始 1.0 文本](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE)并署名本项目版权）。第 2 条排除了 Anthropic 及其中定义的相关主体，同时在第 2(c) 条保留了独立用户为自身非 Anthropic 目的选择工具的权利。由于包含主体排除条款，本许可不符合 [OSI 开源定义第 5 条](https://opensource.org/osd)；此前按 MIT 许可分发的 `v0.1.0-rc.1` 副本仍适用原许可。
