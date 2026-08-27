# 王依林 · Wood Wang — AI Product Manager 个人主页

仿照 `wwyilin.github.io` 的 **Apple 设计风格个人主页** 制作的单文件网站：
毛玻璃导航、亮/暗模式自适应、卡片式布局、滚动动画，并内置 **✎ 编辑** 功能（在浏览器里直接改内容，支持导出/导入 JSON）。

- 公开可访问：**谁都可以点进来**，无需登录、无需密码
- 零依赖：单文件 HTML（内联 CSS + JS），GitHub Pages 直接托管

## 目录结构

```
homepage/
├── index.html     # 个人主页（单文件，全部内容）
└── README.md
```

## 本地预览

```bash
cd homepage
python -m http.server 8080
# 浏览器打开 http://127.0.0.1:8080
```

（单文件页面也可以直接双击 index.html 用浏览器打开，但个别浏览器对 file:// 的 localStorage 有限制，推荐用 http 方式预览。）

## GitHub Pages 是怎么弄的？（原理）

GitHub 免费为每个账号提供一个静态网站空间，规则很简单：

1. 建一个名为 **`你的用户名.github.io`** 的仓库（必须叫这个名字）
2. 把网页文件（index.html 等）放到仓库的 `main` 分支（或 `gh-pages` 分支）
3. 在仓库 Settings → Pages → Source 选对应分支 → Save
4. 完成后自动上线：**`https://你的用户名.github.io/`**

> 例：用户名是 `wwyilin` → 仓库名 `wwyilin.github.io` → 网址 `https://wwyilin.github.io/`
>
> 你之前看到的那个 Apple 风主页（WYL394）就是这么部署的——只要把它的 index.html
> 换成我们这份，网址不变，内容就变成你的了。

## 部署步骤（命令行方式）

```bash
# 1. 在 GitHub 网页上新建仓库，命名为 wwyilin.github.io（Public）
#    如果已经存在（放的是旧主页），跳过新建，直接覆盖

# 2. 推送本文件夹
cd homepage
git init
git add .
git commit -m "个人主页 v1.0"
git branch -M main
git remote add origin https://github.com/wwyilin/wwyilin.github.io.git
git push -u origin main

# 3. 等待 1-2 分钟，访问 https://wwyilin.github.io/
```

## 部署步骤（纯网页操作，不用命令行）

1. 打开 https://github.com/new ，仓库名填 `wwyilin.github.io`，选 Public，创建
2. 打开仓库 → Add file → **Upload files** → 把 `homepage/index.html` 拖进去 → Commit
3. 仓库 Settings → 左侧 Pages → Source 选 `Deploy from a branch` → 分支选 `main` → Save
4. 等 1-2 分钟，打开 https://wwyilin.github.io/

## 以后怎么改内容？

**方式一（推荐，网页内直接改）**：打开网站 → 右上角 **✎ 编辑** → 改名字/简介/关于/联系方式 → 保存
（内容存于浏览器 localStorage，同一浏览器有效；可用"导出 JSON"备份，换电脑用"导入 JSON"恢复）

**方式二（改代码）**：修改 `index.html` 里的 `DEFAULT_DATA` 对象，重新推送即可

## 网站里有什么

- Hero：王依林 · Wood Wang · AI Product Manager
- 关于我：AI 产品经理，城乡规划背景
- 技能：AI 产品设计 / 大模型与 RAG / 工程能力 / 3D 与设计
- 项目：Small-Architecture-Exercise（3D×AI 开源插件）、规策智源（RAG 政策检索）
- 平台 & 联系：GitHub / 邮箱 / 电话

© 2026 王依林 · Wood Wang · AI Product Manager
