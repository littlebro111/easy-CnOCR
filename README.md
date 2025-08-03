# easy-CnOCR

一个基于 [CnOCR](https://github.com/breezedeus/CnOCR) 的OCR图像处理工具，支持对单个图像文件或整个目录中的图像进行批量OCR识别，并将结果保存到文本文件中。

## 功能特点

- 基于强大的 CnOCR 库实现OCR识别
- 支持多种图像格式（PNG, JPG, JPEG, BMP, GIF）
- 批量处理整个目录中的图像文件
- 支持处理单个图像文件
- 可自定义选择 OCR 检测和识别模型
- 自动保存 OCR 结果到文本文件
- 结果文件包含文件序号和分隔标识，便于查看

## 安装依赖

```bash
pip install cnocr[ort-cpu]
pip install cnocr[ort-gpu]
```

注意：如果在 IDE（如 PyCharm）中运行时遇到模型加载问题，请使用命令行运行程序，模型将自动下载。

## 使用方法

### 基本使用

1. 将需要处理的图像文件放入 `./img` 目录中
2. 运行程序：

```bash
python ocr.py
```

3. OCR 结果将保存在 `output.txt` 文件中

### 支持的模型

以下列出了部分常用模型，完整模型列表请参见：https://cnocr.readthedocs.io/zh-cn/latest/models/

#### 检测模型
- `ch_PP-OCRv5_det` (默认)
- `ch_PP-OCRv5_det_server`
- `en_PP-OCRv3_det`
- `db_resnet34`
- `db_mobilenet_v3`
- `db_shufflenet_v2`

#### 识别模型
- `densenet_lite_136-gru` (推荐，默认)
- `scene-densenet_lite_136-gru`
- `doc-densenet_lite_136-gru`
- `ch_PP-OCRv5`
- `ch_PP-OCRv5_server`
- `en_PP-OCRv4`
- `chinese_cht_PP-OCRv3`
- `japan_PP-OCRv3`
- `korean_PP-OCRv3`
- `latin_PP-OCRv3`
- `arabic_PP-OCRv3`

## 关于 CnOCR

本项目基于 [cnocr](https://github.com/breezedeus/cnocr) 实现，cnocr 是一个开源的Python OCR工具包，支持多种语言的文本识别，具有准确率高、使用简单等特点。

## 注意事项

1. 首次运行时，程序会自动下载所选模型，需要网络连接
2. 如果在 IDE 中运行遇到模型加载问题，请使用命令行运行
3. 处理大量图像时，请确保有足够的磁盘空间和内存
4. 推荐使用 `densenet_lite_136-gru` 识别模型，兼容性最好