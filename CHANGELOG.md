## 2026-12-25 · e39d34c · 修复根站同步剥掉四语友链译文

- 根站友链机器人 `1d1a52d` 直接把中文渲染区块写进 en/ja/ko 生成页，剥掉整套本地化卡片与分类文案，`verify_i18n.py` 判红 `VERIFY FAIL (428)`。
- 按 `scripts/i18n-data.tsv` 重跑 `i18n_build.py` 重建三语页，84 行改动逐项还原 126 处译文；根站同步真源 `7433a22` 已把本站标为 `noAutoSync: true`，避免复发。
- 全量校验全绿：`verify_i18n.py` 568 键 / 4 页 + 5/5 故障注入，`verify-friendlinks.mjs`、`verify-friend-cards.mjs`、`verify-readme-i18n.mjs` 均通过。

## 2026-12-22 · d25d961 · 重做四语切换栏 UI

- 旧语言栏是贴着视口左上角的裸 12px 胶囊串，与正文 `wrap` 不对齐、没有语义标签和当前语言指示。
- 改为与正文同宽的顶栏：左侧地球图标 + 本地化「语言 / Language / 言語 / 언어」，右侧胶囊分段控件；当前语言白底绿字 + 圆点 + `aria-current="page"`，悬停浅绿、键盘焦点可见，≤520px 自动铺满一行。生成器 `scripts/i18n_build.py` 统一注入 CSS 与菜单，四语页同步重建。
- 顺带补齐友链自动同步新增但字典缺失的 20 条 en/ja/ko 译文（含 hosts 文件科普、分类计数），避免重建判红。
- 全量校验通过：`verify_i18n.py` 568 键 / 4 页 + 5/5 故障注入，`verify-friendlinks.mjs`、`verify-friend-cards.mjs`、`verify-readme-i18n.mjs` 全绿。

## 2026-12-15 · d16753e · 友链区套用根仓库分类模板

- 站长统一模板：把本站友链区从旧平铺网格换成根仓库的四分类卡片模板——教程·工具·理财 / 安全·维权·应急 / 社会事件·公共议题 / 数据·观察·随笔，左侧 sticky 分类导航（手机端横排），组内按加入时间从旧到新。
- 本站不推本站：剔除指向本站自身的友链卡片，分类计数与导航计数相应减 1；"查看源码"按钮仍指向本站仓库。
- 顺带修复 i18n 基线：补齐友链卡片与分类文案的 en/ja/ko 字典条目并重建四语页，i18n 校验转绿。
- 全量校验通过（friendlinks / friend-cards / i18n / readme-i18n）。

## 2026-12-10 · 新增 Android 每日打卡提醒友链

- 全站友链区新增 https://github.com/dujeongil-galaxy/android-daily-checkin-reminder，与账号下其他仓库相互挂链；多语页面按语种显示卡片文案。
- 该仓库为纯 Android 源码、无 GitHub Pages，按约定挂 GitHub 仓库页。

## 2026-12-10 · 新增 Visa / Mastercard 多币种余额账本友链

- 全站友链区新增 https://github.com/dujeongil-galaxy/visa-mastercard-balance-ledger，与账号下其他仓库相互挂链；多语页面按语种显示卡片文案。
- WorkBuddy 托管项目按站长约定只挂 GitHub 仓库页，不挂托管域名。

# CHANGELOG

## 2026-12-10 · b966259 · 全站源码按钮 + 暴力年检链接修正

- 每个网页挂指向本仓库 GitHub 的源码按钮（a[data-src-btn="1"]），四语文案；新增 verify-friendlinks.mjs 断言 + 故障注入（删按钮必判红）。
- 友链清单里暴力年检从 Pages 改 GitHub 仓库链接。

## 2026-12-10 · ca81d79 · 全站统一友链卡片

- 所有网页页脚统一为卡片式友链（17 个账号内项目互推，按页面语言显示四语文案，跳过本站自身）。
- 删除此前批量插入的纯文字链区块；全站禁止 qpet，新增 scripts/verify-friendlinks.mjs 机器断言（含故障注入）。

## 2026-12-06 · 友链卡片网格（f9e2c97）

- 友链从单列列表改为三列自适应卡片网格（圆角、边框、悬停反馈），链接与文案不变。
- 新增 `scripts/verify-friend-cards.mjs`：校验卡片结构与安全外链属性，并注入故障确认判红。


## 2026-12-10 · 修复 CI 潜在爆红（i18n 生成页不同步）

- 根因：i18n-data.tsv 新增友链文案后未重跑 i18n_build.py，en 生成页 `&` 未转义为 `&amp;`，与字典不同步。
- 修复：重跑 `python scripts/i18n_build.py` 生成 en 页；推送前跑通全部校验。
