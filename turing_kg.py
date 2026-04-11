import spacy
import networkx as nx
from pyvis.network import Network
import re

# ==========================================
# 1. 载入模型 - 使用机器学习(NLP)方法进行实体抽取与句法分析
# 请确保终端环境已安装： pip install spacy networkx pyvis
# 并且下载了中文模型： python -m spacy download zh_core_web_sm
# ==========================================
try:
    nlp = spacy.load("zh_core_web_sm")
except OSError:
    print("Spacy中文模型未找到！请在终端运行: python -m spacy download zh_core_web_sm")
    exit()

def read_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

# ==========================================
# 2. 实体消歧字典 (Entity Disambiguation)
# 将文本中指代同一对象的不同表述统一映射为标准实体
# 从而进行知识体系融合
# ==========================================
ENTITY_RESOLUTION_MAP = {
    "图灵": "阿兰·图灵",
    "Alan Turing": "阿兰·图灵",
    "Turing Machine": "图灵机",
    "Turing Test": "图灵测试",
    "Enigma machine": "恩尼格玛密码机",
    "Bombe": "炸弹机",
    "Computer Science": "计算机科学",
    "Artificial Intelligence": "人工智能",
    "英国政府": "英国"
}

def disambiguate_entity(entity_text):
    """实体消歧与同义词融合：将别名/英文名映射为标准中文实体名称"""
    for key, canonical in ENTITY_RESOLUTION_MAP.items():
        if key.lower() in entity_text.lower() or entity_text.lower() in key.lower():
            return canonical
    return entity_text

# ==========================================
# 3. 实体抽取、识别、拓展及关系抽取 (ML Extraction & Relation)
# 利用 Spacy 依存句法分析(Dependency Parsing)提取主谓宾三元组
# 结合命名实体识别(NER)补充实体属性
# ==========================================
def extract_triples(text):
    doc = nlp(text)
    triples = []
    
    # (A) 通过机器学习句法分析，抽取关系 (S-V-O)
    for sent in doc.sents:
        subjects = []
        objects = []
        verbs = []
        
        for token in sent:
            # 找到谓语动词
            if token.dep_ == 'ROOT' or token.pos_ == 'VERB':
                verbs.append(token)
            # 找到主语
            if 'subj' in token.dep_:
                subjects.append(token)
            # 找到宾语
            if 'obj' in token.dep_:
                objects.append(token)
                
        # 尝试组合围绕同一个谓语动词的主语和宾语
        for v in verbs:
            subjs = [w for w in subjects if w.head == v]
            objs = [w for w in objects if w.head == v]
            if subjs and objs:
                for s in subjs:
                    for o in objs:
                        # 实体识别和拓展: 通过寻找节点的子树(subtree)，扩充词汇为完整短语
                        subj_text = "".join([t.text for t in s.subtree])
                        obj_text = "".join([t.text for t in o.subtree])
                        
                        # 清理标点和冗余空白
                        subj_text = re.sub(r'[^\w\s\u4e00-\u9fa5]', '', subj_text).strip()
                        obj_text = re.sub(r'[^\w\s\u4e00-\u9fa5]', '', obj_text).strip()
                        
                        # 若清理后非空，进行实体融合与消歧
                        if subj_text and obj_text:
                            subj_clean = disambiguate_entity(subj_text)
                            obj_clean = disambiguate_entity(obj_text)
                            
                            # 过滤由于短语过长导致的无意义长句 (简化知识表示)
                            if len(subj_clean) < 15 and len(obj_clean) < 25:
                                triples.append((subj_clean, v.text, obj_clean))
                            
    # (B) 结合 ML NER(命名实体识别) 进行知识体系构建
    # 将模型识别出的类别作为该实体的属性补充进去
    mapping = {
        "PERSON": "人物", "ORG": "组织机构", "LOC": "地点", 
        "GPE": "国家/城市", "DATE": "日期时间", "EVENT": "事件起因"
    }
    for ent in doc.ents:
        ent_clean = disambiguate_entity(ent.text)
        label_cn = mapping.get(ent.label_, "概念词汇")
        # 避免把太长的短语全当成实体
        if len(ent_clean) < 15:
            triples.append((ent_clean, "实体类型为", label_cn))

    return list(set(triples)) # 去重返回

# ==========================================
# 4. 知识表示与体系构建 (Graph Representation)
# 基于 NetworkX 构建有向图结构
# ==========================================
def build_knowledge_graph(triples):
    G = nx.DiGraph()
    for subj, rel, obj in triples:
        # 添加节点
        G.add_node(subj, title=f"实体: {subj}", group=1)
        G.add_node(obj, title=f"实体: {obj}", group=2)
        # 添加关系边
        G.add_edge(subj, obj, title=rel, label=rel)
    return G

# ==========================================
# 5. 知识图谱可视化 (Graph Visualization)
# 基于 pyvis
# ==========================================
def visualize_graph(G, output_file):
    # 初始化交互式网络图
    net = Network(height='800px', width='100%', directed=True, bgcolor='#222222', font_color='white')
    net.force_atlas_2based(gravity=-50) # 设置力导向物理引擎以保证节点分散
    
    # 导入 nodes 和 edges
    net.from_nx(G)
    
    # 保存并导出HTML
    net.save_graph(output_file)
    print(f"知识图谱可视化成功！图形内容已保存至: {output_file}")
    print("您可以直接在浏览器中打开该 HTML 文件查看交互图谱。")

if __name__ == "__main__":
    text_filepath = 'tuling.txt'
    
    print(f"[{text_filepath}] 开始读取数据...")
    text_data = read_text(text_filepath)
    
    print("\n-------------------------------------------")
    print("阶段 1 & 2: 执行机器学习实体识别、关系抽取与实体拓展...")
    kg_triples = extract_triples(text_data)
    print(f"-> 抽取完成，共获取去重知识三元组 {len(kg_triples)} 条。")
    
    print("\n-------------------------------------------")
    print("阶段 3: 执行实体消歧、知识表示与体系架构融合...")
    G = build_knowledge_graph(kg_triples)
    print(f"-> 知识网络构建完毕：全图共有 {G.number_of_nodes()} 个节点以及 {G.number_of_edges()} 条关系边。")
    
    print("\n-------------------------------------------")
    print("阶段 4: 进行图谱可视化渲染...")
    output_html = 'turing_kg.html'
    visualize_graph(G, output_html)
    print("🌟 流程结束。")
00