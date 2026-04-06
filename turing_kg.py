import networkx as nx
from pyvis.network import Network

def build_turing_knowledge_graph():
    # 1. 实例化图对象 (表示知识图谱)
    kg = nx.DiGraph()

    # 2. 知识体系构建与实体识别 (此处以硬编码模拟从文本抽取的实体)
    entities = {
        "Alan Turing": {"type": "Person", "title": "阿兰·图灵", "color": "#E08E36"},
        "London": {"type": "Location", "title": "伦敦", "color": "#57C7E3"},
        "Bletchley Park": {"type": "Organization", "title": "布莱切利园", "color": "#8DBA43"},
        "Cambridge": {"type": "Organization", "title": "剑桥大学国王学院", "color": "#8DBA43"},
        "Turing Machine": {"type": "Concept", "title": "图灵机", "color": "#F35F5F"},
        "Turing Test": {"type": "Concept", "title": "图灵测试", "color": "#F35F5F"},
        "Enigma": {"type": "Artifact", "title": "恩尼格玛密码机", "color": "#9E7AE6"},
        "Turing Award": {"type": "Award", "title": "图灵奖", "color": "#F3E15F"},
        "Alonzo Church": {"type": "Person", "title": "阿隆佐·邱奇", "color": "#E08E36"}
    }

    # 3. 实体融合与消歧 (模拟)
    # 假设文本中出现了 "图灵"，经过实体消歧，我们将其合并到主节点 "Alan Turing"
    # 假设系统识别到 "Turing" 也有可能是 "Turing Award"，我们建立了两个完全不同的独立节点来消歧。
    
    # 添加节点到知识图谱中
    for entity_id, attrs in entities.items():
        kg.add_node(entity_id, label=attrs["title"], group=attrs["type"], color=attrs["color"], title=f"Type: {attrs['type']}")

    # 4. 知识表示：构建三元组 (关系)
    triples = [
        ("Alan Turing", "born_in", "London"),
        ("Alan Turing", "educated_at", "Cambridge"),
        ("Alan Turing", "worked_at", "Bletchley Park"),
        ("Alan Turing", "invented", "Turing Machine"),
        ("Alan Turing", "proposed", "Turing Test"),
        ("Alan Turing", "cracked", "Enigma"),
        ("Alan Turing", "student_of", "Alonzo Church"),
        ("Turing Award", "named_after", "Alan Turing") # 拓展与消歧的体现
    ]

    # 将三元组关系加入到图中
    for head, relation, tail in triples:
        kg.add_edge(head, tail, label=relation, title=relation)

    return kg

def visualize_graph(kg, output_file="turing_kg.html"):
    # 创建 PyVis 网络用于可视化
    # directed=True 表示有向图图谱
    net = Network(height="750px", width="100%", bgcolor="#222222", font_color="white", directed=True)
    
    # 将 NetworkX 图转换为 PyVis 图
    net.from_nx(kg)
    
    # 配置物理引擎（让节点自动排布得更好看）
    net.repulsion(node_distance=150, central_gravity=0.2, spring_length=150, spring_strength=0.05, damping=0.09)
    
    # 生成 HTML 文件
    net.write_html(output_file)
    print(f"知识图谱可视化已生成: {output_file}")

if __name__ == "__main__":
    turing_graph = build_turing_knowledge_graph()
    visualize_graph(turing_graph, "turing_kg.html")
