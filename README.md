# CHROMA CLOUD

**Image & GLB → Colored Point Clouds · 图片 / GLB 转彩色点云**

CHROMA CLOUD 是一个无需后端的单文件浏览器工具。它将 PNG/JPG/WebP 图片或标准 glTF 2.0 GLB 模型采样为带 RGB 颜色的点云，导出 PLY / XYZ 文件。所有输入在浏览器本地处理。

![CHROMA CLOUD GLB 点云界面预览（缩略图）](assets/preview-glb-solid.png)

## 快速开始

1. 下载 [index.html](index.html)，使用 Chrome 或 Edge 打开（也可以将静态文件托管在 GitHub Pages）。
2. 选择图片转 PLY 或 GLB 3D 转 PLY。
3. 导入文件，选择粒子数量与采样模式，点击生成点云。
4. 旋转、缩放预览，选择 PLY ASCII、PLY Binary 或 XYZRGB 下载。

不需要软件安装、服务端部署、账号或云端模型。

## 核心功能

| 来源 | 支持能力 |
| --- | --- |
| 图片 | 常规浏览器图片格式、原始 RGB、透明区域过滤、近黑背景过滤、保持长宽比 |
| 图片形态 | 平面、明暗浮雕、模拟厚层；**不能由单张照片恢复真实三维几何** |
| GLB 3D 模型 | 网格表面采样、封闭网格内部填充、厚层模拟 |
| 模型颜色 | 标准材质 Base Color、内嵌贴图、顶点颜色；内部粒子颜色属近似值 |
| 粒子数 | 1,000 至 2,000,000 点 |
| 格式 | PLY ASCII / Binary Little-Endian、六列 XYZRGB 文本 |
| 界面 | 上传、点云生成、实时 WebGL 预览、旋转缩放、一键导出 |

模型大小上限约 220 MiB，最多 1,500,000 个三角面；浏览器对图片采样像素的内部限制约 2,400 万。以上为程序限额，并不保证任何设备都能在最高限额下正常处理。

## TouchDesigner 与格式兼容

PLY 包含 x、y、z（float32）及 red、green、blue（unsigned byte 0–255）六个点属性。二进制版使用 little-endian。导出文件名自动转为英文 ASCII，避免部分软件的 Unicode 路径问题。

**TouchDesigner 兼容性尚未在所有版本中完成实机验证**。若出现 Error opening PLY file，请先核实文件绝对路径、ASCII/Binary 选择、TouchDesigner 版本和 Point File In TOP 的参数；仅凭 Camera COMP 预览空白不能认定 PLY 损坏。请看 [TouchDesigner 导入排障](docs/touchdesigner.md)。

参阅 [格式与性能限制](docs/formats-and-limits.md)、[版本记录](CHANGELOG.md)、[测试说明](tests/README.md)。

## 测试与开发

应用为原生 HTML/CSS/JavaScript，无运行时 npm 依赖。可运行：

    python -m unittest discover -s tests -p 'test_*.py' -v
    python tests/make_test_assets.py
    python tests/check_export.py path/to/export.ply

测试脚本依赖 Python 标准库；浏览器端仍需按具体文件在 Chrome/Edge 测试。

## 授权

当前仓库公开可浏览，但**尚未指定开源许可证**，因此公开不自动授予复制、修改、再分发或商业使用权限。仓库所有者确认授权条款后，可另行添加 LICENSE。

---

### English

CHROMA CLOUD is a local-first, standalone HTML utility for sampling RGB point clouds from images and uncompressed embedded GLB models. It supports surface, solid, and shell sampling, adjustable points, WebGL preview, and PLY/XYZRGB export. Simulated image thickness is not genuine 3D reconstruction. TouchDesigner interoperability is version-dependent; no universal compatibility claim is made.