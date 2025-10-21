# 安装和使用指南

## 依赖安装

在使用 duck-duck-scrape-py 之前，需要安装必要的依赖包：

```bash
# 安装核心依赖
pip install httpx lxml beautifulsoup4 python-dateutil typing-extensions

# 或者安装项目（在项目目录中）
pip install -e .

# 开发环境安装（包括测试和格式化工具）
pip install -e ".[dev]"
```

## 快速测试

1. **测试基础功能**：
   ```bash
   python3 test_simple.py
   ```

2. **测试完整搜索功能**（需要网络连接和 httpx）：
   ```bash
   python3 examples/basic_usage.py
   ```

## 基本使用示例

### 1. Web 搜索

```python
import asyncio
from duckduckgo_scrape import search

async def search_example():
    try:
        results = await search("Python编程")
        print(f"找到 {len(results.results)} 个结果:")

        for i, result in enumerate(results.results[:3], 1):
            print(f"{i}. {result.title}")
            print(f"   URL: {result.url}")
            print(f"   描述: {result.description}")
            print()

    except Exception as e:
        print(f"搜索错误: {e}")

asyncio.run(search_example())
```

### 2. 图片搜索

```python
import asyncio
from duckduckgo_scrape import search_images, ImageSearchOptions, ImageSize

async def image_search_example():
    try:
        options = ImageSearchOptions(size=ImageSize.MEDIUM)
        results = await search_images("可爱猫咪", options)

        print(f"找到 {len(results)} 张图片:")
        for i, img in enumerate(results[:3], 1):
            print(f"{i}. {img.title}")
            print(f"   图片URL: {img.image}")
            print(f"   尺寸: {img.width}x{img.height}")
            print()

    except Exception as e:
        print(f"图片搜索错误: {e}")

asyncio.run(image_search_example())
```

### 3. 高级搜索选项

```python
import asyncio
from duckduckgo_scrape import search, SearchOptions, SafeSearchType, SearchTimeType

async def advanced_search():
    try:
        options = SearchOptions(
            safe_search=SafeSearchType.STRICT,
            time=SearchTimeType.WEEK,
            locale="zh-CN"
        )

        results = await search("机器学习", options)
        print(f"找到 {len(results.results)} 个最近一周的结果")

        for result in results.results:
            print(f"- {result.title}")

    except Exception as e:
        print(f"高级搜索错误: {e}")

asyncio.run(advanced_search())
```

## 故障排除

### 常见问题

1. **ModuleNotFoundError: No module named 'httpx'**
   ```bash
   pip install httpx
   ```

2. **搜索返回空结果**
   - 检查网络连接
   - 确认搜索查询格式正确
   - 尝试更换搜索词汇

3. **VQD token 获取失败**
   - 这是正常现象，系统会自动重试
   - 如果持续失败，可能被 DuckDuckGo 限制，稍后重试

4. **Unicode 编码问题**
   ```python
   # 在搜索前确保字符串编码正确
   query = "Python编程".encode('utf-8').decode('utf-8')
   ```

## 项目结构

```
duck-duck-scrape-py/
├── src/duckduckgo_scrape/
│   ├── __init__.py              # 主模块导入
│   ├── types.py                 # 类型定义
│   ├── core/
│   │   ├── __init__.py
│   │   ├── client.py            # HTTP客户端
│   │   ├── search.py            # 搜索功能
│   │   └── utils.py             # 工具函数
│   ├── search_types/            # 搜索类型特定功能
│   └── spices/                  # "spice" API功能
├── examples/
│   └── basic_usage.py           # 基本使用示例
├── tests/                       # 测试文件
├── pyproject.toml              # 项目配置
├── README.md                   # 项目文档
└── INSTALL.md                  # 安装说明
```

## 下一步开发

1. **完善 Spice API**：添加股票、天气、字典等功能
2. **优化性能**：改进并发处理和缓存机制
3. **增强解析**：支持更多 DuckDuckGo 搜索结果格式
4. **添加测试**：完整的单元测试和集成测试

## 许可证

MIT License