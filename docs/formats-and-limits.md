# 格式与算法限制

## PLY ASCII

示例：

    ply
    format ascii 1.0
    element vertex 2
    property float x
    property float y
    property float z
    property uchar red
    property uchar green
    property uchar blue
    end_header
    0 0 0 255 0 0
    1 0 0 0 255 0

## PLY Binary little-endian

Header 同样使用 ASCII，之后每点 15 字节：3 × float32 XYZ + 3 × uint8 RGB，按 little-endian 存储。

## XYZRGB

第一行是 x y z red green blue，后续每行六个字段。部分软件需要去掉第一行，或单独配置字段映射；XYZ 兼容性并不统一。

## 图片到点云

- 平面模式保留像素对应的 RGB；所有点处于同一平面。
- 浮雕模式根据明暗构造相对深度。
- 厚层模式对 Z 做随机化或偏移，属于视觉模拟。
- **上述效果均不是可靠的单目三维重建。**

## GLB 到点云

- 支持普通未压缩的 glTF 2.0 Binary GLB 三角网格。
- 不支持 Draco、Meshopt、KTX 等需要专门解码器的压缩扩展。
- 表面模式根据三角形面积采样。
- 内部填充依赖封闭、合法的网格及射线奇偶规则；非流形、开放边、相交/重叠网格或反向面可能造成错误填充。
- 内部点颜色依据表面近似插值，不是三维纹理。
- 厚层点云会偏离原始网格边界。

## 当前程序限制

| 资源 | 当前限值 |
| --- | --- |
| 粒子数 | 1,000–2,000,000 |
| GLB 三角面 | 最多 1,500,000 |
| GLB 文件大小 | 最多 220 MiB |
| 图片采样像素 | 约 24,000,000 |
| 单张内嵌纹理 | 采样约 10,000,000 像素预算 |

最大导入面数与最大点数不代表两者同时在所有浏览器设备上都能成功。大模型仍可能耗尽浏览器内存。