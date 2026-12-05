# Changelog

## 2.5.1 — Public repository preparation
- 从单文件页面整理为公共仓库结构，保留图像和 GLB 点云转换功能。
- 修正网页版本标识不一致，以及粒子数量变动后未重新生成的问题。
- 增加 README、格式限制与 TouchDesigner 排障说明、测试脚本。
- 明确未完成 TouchDesigner 全版本兼容验证。

## 2.5 — ASCII filenames
- 导出文件名规范为 ASCII，减少部分软件对 Unicode 路径的兼容问题。

## 2.4 — Export formats
- 增加 ASCII PLY、Binary PLY 和 XYZRGB 文本导出。

## 2.3 — High-poly solid fill
- 改进实体填充空间索引和内存控制，解除早期约 38 万面的固定阈值。

## 2.2 — GLB triangle cap
- 模型导入上限提高至 150 万三角面。

## 2.0 — GLB support
- 增加 GLB 表面、实体填充和模拟厚层采样。