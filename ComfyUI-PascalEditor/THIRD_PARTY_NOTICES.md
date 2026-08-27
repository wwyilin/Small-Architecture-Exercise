# 第三方声明（THIRD-PARTY NOTICES）

Small Architecture Exercise 基于以下开源项目构建。根据开源许可协议的要求，
在此保留原作者的版权声明与许可条款。

本产品不隶属于、也不受以下项目的认可，仅为技术性集成使用。

---

## 1. Pascal Editor（3D 建筑编辑器内核）

本项目集成了开源 3D 建筑编辑器 **Pascal Editor**（React Three Fiber / Three.js / Next.js）。

- 上游项目：https://github.com/pascalorg/editor
- 集成方式：静态构建产物（`pascal-editor-ui/`），品牌与界面已完全独立化

```
MIT License

Copyright (c) 2026 Pascal Group Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 2. ComfyUI-PascalEditor（ComfyUI 集成插件）

本插件的集成层逻辑参考了 ComfyUI 社区插件 **ComfyUI-PascalEditor**。

- 上游项目：https://github.com/jtydhr88/ComfyUI-PascalEditor
- 许可：MIT（上游 README 声明）

## 3. 内嵌字体

编辑器界面包含以下开源字体：

| 字体 | 来源 | 许可 |
|------|------|------|
| Geist / Geist Mono | Vercel | SIL Open Font License 1.1 |
| Plus Jakarta Sans | Google Fonts | SIL Open Font License 1.1 |

SIL OFL 允许自由使用、修改与再分发，前提是不得单独出售字体文件，
且需保留版权声明。详细条款见各字体官方仓库。

## 4. 素材资源

`pascal-editor-ui/` 内含 3D 模型（GLB）、材质贴图、HDRI 环境光、音效等资源，
随上游项目以 MIT 许可一并分发。个别资源如存在第三方来源，其权利归原权利人所
有；如您需要完全自主的素材，请参考随附的《素材替换建议》进行替换。

---

**本产品的独立原创部分**（产品品牌、Logo 视觉、文档、集成层代码）版权归 王依林 所有，
以 MIT 许可对外发布，详见根目录 `LICENSE` 文件。
