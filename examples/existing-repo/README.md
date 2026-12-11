# 在已有仓库中接续

虚构请求「按仓库现有规格修复候补状态的大小写处理，执行相关测试并记下结果。」

[起始仓库 README](starter/README.md) 指向已有的[报名统计规格](starter/docs/signup-spec.md)和[任务表](starter/docs/tasks.md)。直接使用其中的 `REG-04`、`T-08` 和 `CHECK-04`。目标路径为 `count_waitlist.py`。交付是在该路径做最小修改，并把检查结果写回 `docs/tasks.md`。

从仓库根目录运行以下命令。命令将完整 Skill 安装到临时仓库的 `.agents/skills/`，并通过该仓库的本地排除规则让安装目录留在示例差异之外。

```sh
demo=$(mktemp -d)
cp -R examples/existing-repo/starter "$demo/work"
mkdir -p "$demo/work/.agents/skills"
cp -R skills/cayxteflow "$demo/work/.agents/skills/"
cd "$demo/work"
git init -q
printf '\n/.agents/skills/\n' >> .git/info/exclude
git add README.md docs count_waitlist.py mixed.txt
git -c user.name=Demo -c user.email=demo@example.invalid commit -qm baseline
python3 count_waitlist.py mixed.txt
```

起始输出为 `1`。从该目录打开 Codex，调用 `$cayxteflow` 并提交虚构请求。手动复跑时，可将判断改为 `line.strip().casefold() == "waitlist"`。再次运行同一条命令应输出 `2`。用 `git status --short` 和 `git diff` 核对修复及原任务表更新，保留原规格和原目录结构。

可写回任务表的结果示例「CHECK-04，`python3 count_waitlist.py mixed.txt`，修复前 1，修复后 2。仅覆盖样例中的状态。批量输入性能未执行。是否纳入下一版由项目维护者决定。」
