# CAYXTE Flow

给独立开发者和小团队使用的 Agent Skill。拿到一句项目设想时，把它整理为范围、任务和可验证的交付。接手续做时，从仓库已有规格、任务和测试继续。

## 在 Agent 中安装

取得完整的 `cayxteflow` 文件夹。从本仓库安装时，使用 `skills/cayxteflow` 目录。安装时保留 `SKILL.md`、`references/` 和 `assets/` 的相对位置。

在 macOS 或 Linux 终端运行以下命令，把两个路径替换为解压或取得的 Skill 目录及目标项目根目录。然后从表中选择一条安装命令。Windows 也可按表中的目录用资源管理器复制完整文件夹。

```sh
skill_source="/path/to/cayxteflow"
project="/path/to/project"

install_skill() {
  target="$project/$1"
  test -f "$skill_source/SKILL.md" &&
    test ! -e "$target/cayxteflow" &&
    mkdir -p "$target" &&
    cp -R "$skill_source" "$target/"
}
```

| Agent | 安装命令 | 在目标项目中调用 |
| --- | --- | --- |
| Codex | `install_skill .agents/skills` | 在 Codex 新会话中输入 `$cayxteflow`，或从 `/skills` 选择。 [Codex 文档](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `install_skill .claude/skills` | 从项目根目录启动 Claude Code，输入 `/cayxteflow`，再附上任务。 [Claude Code 文档](https://code.claude.com/docs/en/skills) |
| OpenCode | `install_skill .opencode/skills` | 从项目根目录启动 OpenCode，在对话中明确请它加载并使用 `cayxteflow`。 [OpenCode 文档](https://opencode.ai/docs/skills/) |
| Cursor 编辑器 | `install_skill .cursor/skills` | 打开项目，在 Agent 对话输入 `/`，搜索并选择 `cayxteflow`。 [Cursor 版本说明](https://cursor.com/changelog/2-4) |
| Gemini CLI | `install_skill .gemini/skills` | 在已信任的项目中启动 Gemini CLI，用 `/skills list` 确认识别，然后在对话中明确请它使用 `cayxteflow`。 [Gemini CLI 文档](https://geminicli.com/docs/cli/skills/) |
| VS Code 的 GitHub Copilot | `install_skill .github/skills` | 打开项目并选择 Copilot 会话，在聊天输入 `/`，选择 `cayxteflow`。 [VS Code 文档](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) |
| DeepSeek Harness | `install_skill .dsh/skills` | 从项目打开 DeepSeek Harness，输入 `/cayxteflow`，或从 `/` 菜单选择。 [发现路径](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md) · [调用方式](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/client/ui-skill/README.md) |

装好后，入口应位于所选路径下的 `cayxteflow/SKILL.md`。Gemini CLI 也可从目标项目运行 `gemini skills install "$skill_source" --scope workspace`，并按提示确认安装。

使用 DeepSeek Harness 的无界面入口时，安装路径相同。配置模型后，在目标项目运行 `dsh headless '/cayxteflow 读取项目情况，先交付计划。'`。 [DeepSeek Harness CLI 文档](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/cli-help.md)

### WorkBuddy 桌面端

1. 准备只包含完整 `cayxteflow` 文件夹的 Skill ZIP。上传包应只包含 Skill 目录，项目源码和案例仓库可单独保留。
2. 在左侧打开「专家 · 技能 · 连接器」，进入「技能」，选择「添加技能」→「上传技能」，导入 ZIP。
3. 在「已安装」确认技能已启用。新建任务时选中要处理的项目目录，在对话中明确请 WorkBuddy 使用 `cayxteflow`，然后给出任务。 [WorkBuddy 文档](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

macOS 或 Linux 可在 Skill 文件夹所在目录执行以下命令生成上传包。

```sh
zip -r cayxteflow-workbuddy.zip cayxteflow/ -x '*/.DS_Store' '*/__pycache__/*'
```

### WorkBuddy Code CLI

在项目根目录对应的 `.codebuddy/skills/` 安装完整目录，可用 `install_skill .codebuddy/skills`。从该项目启动 `codebuddy`，输入 `/cayxteflow` 并附上任务。也可在终端使用 `codebuddy -p '/cayxteflow 读取项目情况，先交付计划。'`。 [WorkBuddy Code CLI 技能文档](https://www.workbuddy.cn/docs/cli/skills)

### OpenCode 识别排查

保留项目级 `.opencode/skills/cayxteflow/SKILL.md`，从目标项目开启会话并让 Agent 按名称加载。OpenCode v2.4.4 的 `opencode api --standalone GET /api/skill` 冷启动时可能提前返回空列表。本地验证中，已启动的服务随后能列出项目 Skill 并读取正文。排查时连接已启动的服务或在项目会话中确认，避免仅凭冷启动空列表重复安装。 [OpenCode 上游记录](https://github.com/anomalyco/opencode/issues/63221)

### 卸载、验证与升级

Codex CLI 已完成本地加载和两条案例实跑。Gemini CLI 已实测安装并列出 Skill。OpenCode v2.4.4 已通过启动完成的服务验证列表和正文读取。DeepSeek Harness 0.2.2-rc.5 的后台入口和 WorkBuddy 5.5.4 随附的 Code CLI 已用本地测试模型验证安装、调用和卸载。WorkBuddy 桌面上传和桌面会话待实测。Claude Code、Cursor 和 VS Code Copilot 的步骤已核对官方文档。

临时试用结束后，从安装路径移除对应的 `cayxteflow` 目录。WorkBuddy 桌面上传的副本在「已安装」中通过「…」→「卸载」移除。关闭原会话并新建会话，确认同名 Skill 已从列表消失。保留长期使用的副本时，每个宿主只保留一个该 Skill 的有效安装位置。

如果找不到技能，核对目录层级、当前项目、工作区信任状态和同名副本。升级前将旧目录移到宿主扫描路径之外，再复制完整新版。已有规格、任务和验收记录继续放在项目原位置。

## 从哪里开始

先通过所用 Agent 的调用方式选中 Skill，再发送以下请求。

| 当前情况 | 请求示例 | 参考案例 |
| --- | --- | --- |
| 只有一句想法 | 我想做一个统计桌游报名候补人数的小工具。先写首版范围、需求和验收标准。 | [从一句需求到交付](examples/new-project/README.md) |
| 已有仓库和规格 | 按仓库现有规格修复候补状态的大小写处理，执行相关测试并记下结果。 | [在已有仓库中接续](examples/existing-repo/README.md) |

完整路径是立项与范围、需求与验收、按需设计或技术方案、任务与实现交接、验收与复盘。小改动可以直接关联既有需求、修改和测试。只需分析、方案或提示词时，可以直接交付对应产物。

首次实现交付时同步实际用法与验收结果。开发中收到明确的新要求时，先更新原规格和受影响的任务、验收标准，再按新口径实现。

[Skill 入口](skills/cayxteflow/SKILL.md)提供工作步骤和模板入口。Skill 只需要读取项目材料，宿主可用时按本次授权写文件或运行验证。项目状态可以用普通文本维护。已有 Spec Kit 等工具产出的规格也可直接沿用。 [Agent Skills 规范](https://agentskills.io/specification)

CAYXTE Flow Pro 面向已有多个 Agent 参与交付的团队，提供任务编排、工作区交接、候选提交汇总、失败恢复及独立复核模板。

## 许可证

本仓库随附的公版 Skill、模板、文档和示例按 MIT 许可证发布。Pro 单独授权。 [MIT 许可证](LICENSE)
