# TouchDesigner 导入与排障

本说明提供排查顺序，不保证 PLY 在所有 TouchDesigner 版本中成功读取。

## 1. 排除路径问题

1. 在 Windows 上建立全英文路径，例如 C:\TD\。
2. 使用英文文件名，例如 td_image_flat_10000pts_ascii.ply。
3. 将 Point File In TOP 的 File 参数设为绝对磁盘路径 C:/TD/td_image_flat_10000pts_ascii.ply 并 Reload。
4. 读取失败时对比 ASCII PLY、Binary PLY、XYZRGB。不同版本可能使用不同的读取方式。

提示：/project1/example_pointcloud 是 TD 内的节点路径，不是硬盘文件路径。

## 2. 确认是否读入点数据

在 Point File In TOP 中检查 Error opening PLY file、Points、Channels。若仍有打开文件错误，首先检查路径与实际输出格式。

正确读取 PLY 不会自动生成三角网格。要在 TD 中看到粒子，需要正确配置点坐标属性映射、点渲染与 Camera/Render 链路。仅看到 cam1/cam2 的空白相机预览，并不等于文件无效。

## 3. 点数量与 TOP 分辨率

150,000 个点至少需要 150,000 个存储位置；512×512 TOP 有 262,144 个像素，256×256 TOP 仅 65,536 个。分辨率仅涉及点数据容量，不会直接修复打开文件错误。

Point File In TOP 可映射点坐标到输出通道；额外 RGB 可按实际版本使用 Point File Select TOP。注意 RGB 0–255 和材质常用 0–1 的归一化。

## 4. 常见症状

| 症状 | 排查方向 |
| --- | --- |
| Error opening PLY file | 路径、文件权限、PLY ASCII/Binary、TD 版本 |
| Points 有数值但 Channels: 0 | 字段属性映射与节点读取状态 |
| 点数据已加载但画面空白 | 点渲染链路、相机、裁剪范围、点大小 |
| 坐标可用但颜色不对 | 字段选择及 0–255 / 0–1 |
| 图像点云看起来很平 | 二维图像无法提供真实物体体积；改用真实 3D GLB |

## 官方参考

- https://docs.derivative.ca/Point_File_In_TOP
- https://docs.derivative.ca/Point_File_Select_TOP

报告问题时请同时提供 TD 版本、文件完整路径、Point File In TOP 的参数及节点 Info、点数与格式。