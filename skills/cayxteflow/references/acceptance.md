# 怎么验收

1. **确认要验的版本。** 读 `FLOW.md`、项目里写好的要求、运行说明及当前 Git 状态。记录提交和未提交改动。首次验收且没有 `FLOW.md` 时，按模板建立记录，用现有要求与本次验收范围填写检查清单。
2. **找到并运行检查。** 在项目根目录运行 `python3 "$skill/scripts/find_checks.py" .`（`$skill` 是安装后 Skill 的绝对路径）。它列出 `package.json`、`pyproject.toml`、`Makefile` 中可识别的 test、build、lint 命令。结合 README、实际脚本和验收清单核对候选命令，去掉等价重复项。核对脚本及其前置步骤，执行项目已有且与本次范围相关的检查。记录命令、退出状态、关键输出和现场操作结果。依赖安装和部署留给用户。检查若依赖这些动作，记为「没测」并写明原因。
3. **给网站拍两种尺寸。** 使用项目已有的开发命令在本地启动网站，或使用用户授权的可访问地址。对每个验收页面执行下面的命令，给不同页面分配不同截图目录。含横向滚动或 HTTP 错误的输出仍是有效证据，要继续生成报告。脚本的状态 `1` 表示至少一个尺寸没通过，`0` 仍需检查 JSON 里的每个尺寸。
4. **交付报告和证据。** 把每条要求填入 `results.json`，写实际经过和证据路径，没有证据写「没测」和原因。按下面命令生成项目根目录的 `report.html`。报告内嵌两种尺寸的截图，分享前核对其中可见的测试数据和地址。更新 `FLOW.md` 中的进度、证据、待决项与下一步，交付报告路径和未通过或待补测的项。只有每条必需检查都有通过证据，才标为完成。

```sh
mkdir -p .flow-artifacts
node "$skill/scripts/shots.mjs" . 'http://localhost:8000/' .flow-artifacts/home > .flow-artifacts/home.json
```

在 375 和 1440 px 的视口比较页面的 `scrollWidth` 和 `clientWidth`。没有 Playwright 或 Chromium 时，将相关尺寸记为「没测」，转述脚本给出的手动安装命令，继续其他检查和报告。没有适用网页时省略截图步骤。验收完关闭为本次临时启动的服务。

```json
{
  "project": "咖啡店官网",
  "version": "本次验收的 Git 提交或工作区说明",
  "checks": [
    {"id": "AC-01", "check": "首页显示菜单", "status": "通过", "result": "首页显示三款咖啡，截图见下方。"}
  ]
}
```

```sh
python3 "$skill/scripts/render_report.py" .flow-artifacts/results.json report.html --shots .flow-artifacts/home.json
```

有多个页面时追加 `--shots` 参数。没有截图结果时省略该参数，每个没测的要求仍在 `results.json` 中写明原因。改需求时只重跑受影响的检查。原证据只用于仍适用的要求，注明其版本和路径。
