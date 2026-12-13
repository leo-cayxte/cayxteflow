# 咖啡店官网

## 从一份菜单开工

在 `new/` 中加载 CAYXTE Flow，输入 `开工 做一个能在手机上查看菜单和价格的咖啡店官网`。目录只有一份虚构的菜单表。确认要求与检查清单后再实现。

## 查出手机上的问题

在 `broken/` 中启动 `python3 -m http.server 8000 --bind localhost`。用已加载的 CAYXTE Flow，输入 `验收`。如果项目中已有 Playwright 和 Chromium，报告会有 375 和 1440 px 两张截图。菜单固定三列，每列 132 px，加上两道 8 px 的间隔共 412 px。手机屏幕只有 375 px，页面被撑到 412 px，会左右晃；电脑上看不出问题，所以通过。

在案例副本中修复时，让菜单在窄屏下自动排成一列。例如把 `.menu` 的列宽改成下面这样，再次输入 `验收`。

```css
.menu { grid-template-columns: repeat(auto-fit, minmax(min(100%, 132px), 1fr)); }
```

两次验收分别看 `report.html` 中的实际结果和 `FLOW.md`。也可以打开新会话，加载 Skill 后输入 `接着干`，或输入 `改需求 加一个营业时间`。
