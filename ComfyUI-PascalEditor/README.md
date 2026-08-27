# Small Architecture Exercise

轻松愉快地构建一个小的建筑，满足你的休闲时光。

一个将 3D 建筑编辑器直接集成到 ComfyUI 工作流中的插件：在节点内设计建筑（墙体、楼板、屋顶、门窗、家具、材质、光照），运行工作流时自动截取 3D 视口画面输出为图片，可直接用于 img2img、ControlNet 等下游 AI 节点。

## 功能特性

- **完整的 3D 建筑编辑器** — 在 ComfyUI 节点中直接创建和编辑建筑、墙体、地板、天花板、屋顶、门窗、楼梯、围栏和区域
- **截图输出** — 运行工作流时自动捕获当前 3D 视口画面作为 IMAGE 输出，可直接用于 img2img、ControlNet 等
- **可配置分辨率** — 节点上的 width/height 控制输出图片大小（中心裁切 + LANCZOS 缩放，不拉伸变形）
- **3D 模型导出** — 通过节点按钮导出 GLB、STL 或 OBJ 格式的 3D 模型
- **场景保存和加载** — 将建筑布局保存为 JSON 文件，随时重新加载
- **全屏模式** — 在全屏对话框中打开编辑器，获得更好的编辑体验
- **顶部菜单** — ComfyUI 顶部菜单栏快捷访问按钮
- **可折叠 UI** — 侧边栏和工具栏可折叠/拖拽，最大化视口空间

## 安装

将此仓库克隆到 ComfyUI 的 `custom_nodes` 目录：

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/wwyilin/Small-Architecture-Exercise.git
```

重启 ComfyUI，**Small Architecture Exercise** 节点将出现在 `Small Architecture` 分类下。

## 使用方法

### 作为节点使用

1. 将 **Small Architecture Exercise** 节点添加到工作流
2. 在嵌入的 3D 编辑器中设计建筑
3. 将 `image` 输出连接到下游节点（如 Preview Image、img2img、ControlNet）
4. 运行工作流 — 当前视口画面会自动捕获并输出

### 节点按钮

| 按钮 | 功能 |
|------|------|
| Export GLB | 下载 GLB 格式的 3D 模型 |
| Export STL | 下载 STL 格式的 3D 模型 |
| Export OBJ | 下载 OBJ 格式的 3D 模型 |
| Save Build | 将当前场景保存为 JSON 文件 |
| Load Build | 加载之前保存的 JSON 场景 |
| Fullscreen | 在全屏对话框中打开编辑器 |

### 顶部菜单

点击 ComfyUI 顶部菜单栏中的 **Small Architecture** 按钮，在全屏对话框中打开编辑器。

### 直接访问

通过浏览器直接访问：`http://127.0.0.1:8188/pascal-editor/`

> 提示：无需 ComfyUI 也可独立运行网页版，见下方「独立网页版」。

## 独立网页版（无需 ComfyUI）

`pascal-editor-ui/` 目录是完整的静态构建产物，配合 `serve_standalone.py` 即可独立在浏览器中运行：

```bash
python serve_standalone.py                    # 本地 127.0.0.1:8188
python serve_standalone.py --host 0.0.0.0     # 局域网共享
```

浏览器访问 `http://127.0.0.1:8188/pascal-editor/`。

## 开发

### 环境要求

- Node.js 18+
- Python 3.9+（可选，仅独立网页版需要）

### 构建插件扩展

```bash
npm install
npm run build
```

### 重新构建编辑器 UI

编辑器内核由上游开源项目构建，本插件直接集成其静态产物。如需重建编辑器 UI，请参考上游项目的构建说明，然后将构建输出覆盖到本插件的 `pascal-editor-ui/` 目录。

## 关于

- 产品名：Small Architecture Exercise
- 作者：王依林
- 版本：1.0.0
- 许可证：MIT

## 开源合规

本产品集成了开源 3D 建筑编辑器内核（MIT 许可）与社区插件（MIT 许可），
并在 THIRD_PARTY_NOTICES.md 中按协议要求保留了原作者版权声明。
产品品牌、Logo、文档及集成层代码均为独立原创，版权归王依林所有。
