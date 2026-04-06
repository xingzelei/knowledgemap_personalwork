# 阿兰·图灵知识图谱 (Alan Turing Knowledge Graph)

这是一个关于“计算机科学之父”阿兰·图灵（Alan Turing）的知识图谱构建与可视化项目。

## 项目特性

本项目涵盖了知识图谱构建的几个核心步骤，并在代码中进行了模拟与实现：

- **知识体系构建 (Ontology Construction)**：定义了人物 (Person)、地点 (Location)、机构 (Organization)、概念 (Concept) 和物品 (Artifact) 等实体类型。
- **知识表示 (Knowledge Representation)**：基于 RDF 三元组的思想，构建了节点间的联系（如：`born_in`, `invented`, `student_of`）。
- **实体识别与拓展 (Entity Recognition & Expansion)**：展示了对图灵及其相关实体（如导师阿隆佐·邱奇、图灵机、恩尼格玛密码机）的关联。
- **实体消歧与知识融合 (Entity Disambiguation & Fusion)**：对具有潜在同名或歧义的实体进行了划分（例如将“阿兰·图灵”作为人，与作为奖项的“图灵奖”进行区分）。
- **知识图谱可视化 (Visualization)**：基于 `networkx` 和 `pyvis` 实现了可交互式的力导向关系网络。

## 运行环境与依赖

本项目基于 Python 开发，需要安装以下依赖：

```bash
pip install networkx pyvis
```

## 如何运行

1. 在终端中运行以下命令生成知识图谱：

```bash
python turing_kg.py
```

2. 运行完成后，当前目录下会自动生成一个 `turing_kg.html` 文件。
3. 使用任意现代浏览器（Chrome / Edge / Firefox 等）打开 `turing_kg.html`，即可拖拽并查看互动的知识图谱。

## 文件结构

- `turing_kg.py`: 知识图谱的核心构建与可视化生成脚本。
- `turing_kg.html`: (生成的) 可交互的知识图谱前端展示页面。
- `lib/`: PyVis 相关的本地化前端库文件（部分环境生成时依赖）。