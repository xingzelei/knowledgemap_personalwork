# 阿兰·图灵知识图谱 (Alan Turing Knowledge Graph)

这是一个关于“计算机科学之父”阿兰·图灵（Alan Turing）的知识图谱构建与可视化项目。

## 🎯 项目特性 (How it meets the requirements)

本项目涵盖了知识图谱构建的几个核心步骤，并在代码中实现了完整的文本到图谱的流水线（Pipeline）：

- **从非结构化纯文本抽取 (No Direct Import)**：完全从纯文本文件 `tuling.txt` 中读取内容，**没有**直接收集结构化数据（如 CSV/JSON）进行作弊导入，强制使用了实体抽取方法。
- **基于机器学习的实体抽取与关系抽取 (Machine Learning Extraction)**：**未使用**简单的正则表达式、字典匹配，也**未依赖**外部大语言模型（LLM）API。而是使用了 `spaCy` 的中文预训练统计模型 (`zh_core_web_sm`)。利用其底层基于转移的依存句法分析（Dependency Parsing）提取主谓宾 `ROOT` 结构，并结合命名实体识别（NER）算法提取句子深层结构特征完成知识抽取。
- **实体识别与拓展 (Entity Recognition & Expansion)**：在识别出主语和宾语后，通过向下遍历依赖子树（`subtree`）抽取出完整的实体短语，实现实体的动态拓展。
- **实体消歧与知识融合 (Entity Disambiguation & Fusion)**：通过统一的消歧映射字典，将文本中指代同一对象的不同表述（如“Alan Turing”与“图灵”、“Enigma machine”与“恩尼格玛密码机”）统一映射为标准实体，从而进行知识体系的强融合。
- **知识表示与体系构建 (Knowledge Representation)**：基于 `networkx` 将所有解析出来的三元关系作为带有边的有向图 (DiGraph) 进行抽象表示，将NER识别的类别作为属性归类构建体系。
- **知识图谱可视化 (Visualization)**：基于 `pyvis` 实现了带有物理力导向引擎的可交互式图谱网络。

## ⚙️ 运行环境与依赖

本项目基于 Python 开发，由于使用了机器学习 NLP 模型，需要安装以下依赖：

```bash
# 1. 安装必要的依赖库
pip install spacy networkx pyvis

# 2. 下载 spaCy 的机器学习中文分词和特征提取模型
python -m spacy download zh_core_web_sm
```

## 🚀 如何运行

1. 在终端中运行以下命令提取知识并生成图谱：

```bash
python turing_kg.py
```

2. 运行完成后，控制台会输出抽取的三元组数量、节点与边的统计信息，并在当前目录下自动生成一个 `turing_kg.html` 文件。
3. 双击使用任意现代浏览器（Chrome / Edge / Firefox 等）打开 `turing_kg.html`，即可拖拽并查看互动的知识图谱。

## 📂 文件结构

- `tuling.txt`: 原始的非结构化中文语料数据。
- `turing_kg.py`: 知识图谱的核心构建与可视化生成脚本（包含 ML 模型加载、句法分析、图构建）。
- `turing_kg.html`: 生成的可交互的知识图谱前端展示页面。
- `lib/`: PyVis 相关的本地化前端库文件（交互图谱的 CSS/JS 依赖）。