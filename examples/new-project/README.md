# 从一句需求到交付

虚构需求「做一个统计桌游报名候补人数的小工具。」

## 立项与验收

使用者是桌游活动组织者。首版从本地报名文本计算候补人数，供组织者判断是否加桌。每行一个报名状态，`waitlist` 表示候补。范围为本地命令行统计，非目标包括账号、通知和在线报名。交互只有文件输入和数字输出，可直接实现。

| 需求 | 任务 | 验收 | 预期 |
| --- | --- | --- | --- |
| REQ-01 统计候补人数 | TASK-01 | AC-01 传入示例文件 | 输出 `2` |
| REQ-01 统计候补人数 | TASK-01 | AC-02 传入空文件 | 输出 `0` |

## 任务与实现交接

TASK-01 的输入为以下状态约定及 [signups.txt](signups.txt)。负责路径是 `count_waitlist.py`，无上游任务。读取 UTF-8 文本，逐行去除首尾空白，按约定统计小写 `waitlist`。交付命令行入口和下列可复跑的检查。样例由虚构状态组成。

从仓库根目录运行以下命令复核随附实现。两项验收均通过时退出码为 `0`，任一项失败时返回非零退出码。要体验从零启动，可以只给 Agent 一句需求，再逐步比较本页产物。

```sh
(
  set -eu
  demo=$(mktemp -d)
  cp -R examples/new-project "$demo/work"
  cd "$demo/work"
  sample_count=$(python3 count_waitlist.py signups.txt)
  test "$sample_count" = 2
  : > empty.txt
  empty_count=$(python3 count_waitlist.py empty.txt)
  test "$empty_count" = 0
)
```

## 验收与续接

候选版本是本例的 `count_waitlist.py` 和 `signups.txt`。验收预期为 AC-01 输出 `2`、AC-02 输出 `0`。执行时记录实际输出和退出状态。批量性能和各平台文件编码属于未执行项。是否增加桌数是组织者的人工决定。下次新增状态前，先更新 REQ-01 的状态约定，并加上对应输入样例。
