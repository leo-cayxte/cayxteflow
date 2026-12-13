---
name: cayxteflow
description: 做网站、App 或小工具时用。AI 说做完了要验收、换会话要接着做、中途改需求时用。
license: MIT
metadata:
  version: "0.2.0"
---

# CAYXTE Flow

| 口令 | 做什么 |
| --- | --- |
| `开工 <一句话需求>` | 写清做什么、不做什么和每条要求的检查方法，建立 `FLOW.md`。等用户确认后再写代码。 |
| `验收` | 运行项目检查。网站再截手机和电脑两种尺寸的图，检查横向滚动。生成 `report.html` 和更新 `FLOW.md`，把报告交给用户。 |
| `接着干` | 读 `FLOW.md` 和 Git 状态，用三行汇报进度、待决定的事和下一步。继续做下一项，直到做完或需要用户决定。 |
| `改需求 <新要求>` | 先改清单，把受影响的检查标为「需要重测」，再改代码并重跑这些检查。 |

没有口令时，按用户意图与项目现状选最贴近的做法，确实无法判断时再问。

开工、接着干和改需求时，读[项目怎么往下做](references/project-workflow.md)并使用 [FLOW.md 模板](assets/templates/FLOW.md)。验收或重测时，读[怎么验收](references/acceptance.md)并实际执行。
