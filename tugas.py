"""
GRAPH THEORY - Final Project Discrete Mathematics
Works on Python 3.12+ | streamlit>=1.50, networkx, matplotlib, seaborn, pandas

Run:  streamlit run app.py
"""

import random

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st
from matplotlib.lines import Line2D


# =====================================================================
# STYLING & SMALL UI HELPERS
# =====================================================================
CSS = """
<style>
/* ---------- Page background ---------- */
.stApp {
    background: linear-gradient(135deg, #dbeafe 0%, #ede9fe 45%, #fce7f3 100%);
    background-attachment: fixed;
}
[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2rem; padding-bottom: 130px; max-width: 1400px; }
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp p, .stApp li, .stApp label { color: #1e293b; }

/* ---------- App title (centered) ---------- */
.app-title { text-align: center; margin-bottom: 0.8rem; }
.app-title h1 {
    font-size: 3.2rem; font-weight: 800; letter-spacing: 4px; margin: 0; padding: 0;
    background: linear-gradient(90deg, #4338ca, #db2777);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.app-title p { color: #475569 !important; margin: 0; font-size: 1.05rem; }

/* ---------- Menu banner ---------- */
.banner { border-radius: 18px; padding: 18px 26px; margin: 10px 0 18px 0;
          box-shadow: 0 6px 18px rgba(30,41,59,.18); }
.banner h2, .banner p { color: #ffffff !important; margin: 0; padding: 0; }
.banner p { margin-top: 6px; font-size: 0.98rem; opacity: .95; }

/* ---------- Colored section boxes ---------- */
div[class*="st-key-box_"] {
    background: rgba(255,255,255,.78); border-radius: 18px; padding: 1.1rem 1.4rem;
    margin-bottom: .6rem; box-shadow: 0 4px 14px rgba(30,41,59,.10);
    border-left: 8px solid #6366f1;
}
div[class*="st-key-box_blue"]   { border-left-color:#3b82f6; background:linear-gradient(135deg,rgba(219,234,254,.95),rgba(255,255,255,.85)); }
div[class*="st-key-box_purple"] { border-left-color:#8b5cf6; background:linear-gradient(135deg,rgba(237,233,254,.95),rgba(255,255,255,.85)); }
div[class*="st-key-box_teal"]   { border-left-color:#14b8a6; background:linear-gradient(135deg,rgba(204,251,241,.95),rgba(255,255,255,.85)); }
div[class*="st-key-box_orange"] { border-left-color:#f97316; background:linear-gradient(135deg,rgba(255,237,213,.95),rgba(255,255,255,.85)); }
div[class*="st-key-box_pink"]   { border-left-color:#ec4899; background:linear-gradient(135deg,rgba(252,231,243,.95),rgba(255,255,255,.85)); }
div[class*="st-key-box_green"]  { border-left-color:#22c55e; background:linear-gradient(135deg,rgba(220,252,231,.95),rgba(255,255,255,.85)); }

/* ---------- Colored metric cards ---------- */
div[class*="st-key-card_"] { border-radius: 16px; padding: 14px 18px; box-shadow: 0 6px 16px rgba(0,0,0,.18); }
div[class*="st-key-card_"] * { color: #ffffff !important; }
div[class*="st-key-card_"] [data-testid="stMetricValue"] { font-size: 1.9rem; font-weight: 800; }
div[class*="st-key-card_blue"]   { background: linear-gradient(135deg,#2563eb,#60a5fa); }
div[class*="st-key-card_purple"] { background: linear-gradient(135deg,#7c3aed,#a78bfa); }
div[class*="st-key-card_teal"]   { background: linear-gradient(135deg,#0d9488,#2dd4bf); }
div[class*="st-key-card_green"]  { background: linear-gradient(135deg,#16a34a,#4ade80); }
div[class*="st-key-card_red"]    { background: linear-gradient(135deg,#dc2626,#f87171); }
div[class*="st-key-card_orange"] { background: linear-gradient(135deg,#ea580c,#fb923c); }
div[class*="st-key-card_pink"]   { background: linear-gradient(135deg,#db2777,#f472b6); }

/* ---------- Expanders (hidden guides) ---------- */
[data-testid="stExpander"] {
    background: rgba(255,255,255,.85); border: 1px solid #c4b5fd; border-radius: 12px;
}
[data-testid="stExpander"] summary p { font-weight: 600; color: #4338ca; }

/* ---------- Buttons ---------- */
.stButton button {
    background: linear-gradient(90deg,#4f46e5,#db2777); border: none; border-radius: 12px;
    padding: .5rem 1.2rem;
}
.stButton button p { color: #ffffff !important; font-weight: 700; }
.stButton button:hover { filter: brightness(1.1); }

/* ---------- Tables ---------- */
[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; border: 1px solid #cbd5e1; }

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] { background: linear-gradient(180deg,#1e1b4b,#4338ca); }
[data-testid="stSidebar"] p, [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: #ffffff !important; }
[data-testid="stSidebar"] button { background: rgba(255,255,255,.18); border: 1px solid rgba(255,255,255,.5); }
div[data-testid="stPopoverBody"] { background: #ffffff; }
div[data-testid="stPopoverBody"] p, div[data-testid="stPopoverBody"] h3 { color: #1e293b !important; }

/* ---------- Bottom navigation bar (always visible) ---------- */
div[class*="st-key-bottom_nav"] {
    position: fixed; bottom: 0; left: 0; right: 0; z-index: 1000;
    background: linear-gradient(90deg,#1e1b4b,#4338ca,#7c3aed);
    padding: 10px 24px 6px 24px; box-shadow: 0 -4px 18px rgba(0,0,0,.3);
}
div[class*="st-key-bottom_nav"] [role="radiogroup"] { justify-content: center; gap: 14px; flex-wrap: wrap; }
div[class*="st-key-bottom_nav"] label[data-baseweb="radio"] {
    background: rgba(255,255,255,.15); padding: 6px 18px; border-radius: 999px; margin: 0;
}
div[class*="st-key-bottom_nav"] label[data-baseweb="radio"]:has(input:checked) { background: #ffffff; }
div[class*="st-key-bottom_nav"] label p { color: #ffffff !important; font-weight: 700; }
div[class*="st-key-bottom_nav"] label[data-baseweb="radio"]:has(input:checked) p { color: #312e81 !important; }
</style>
"""


def box(color: str, uid: str):
    """A colored section box. color: blue/purple/teal/orange/pink/green."""
    return st.container(key=f"box_{color}_{uid}")


def card(col, color: str, uid: str, label: str, value, help_text: str):
    """A colored metric card placed inside a column."""
    with col:
        with st.container(key=f"card_{color}_{uid}"):
            st.metric(label, value, help=help_text)


def banner(title: str, desc: str, c1: str, c2: str):
    st.markdown(
        f'<div class="banner" style="background:linear-gradient(120deg,{c1},{c2})">'
        f"<h2>{title}</h2><p>{desc}</p></div>",
        unsafe_allow_html=True,
    )


def guide(title: str, text: str):
    """Hidden note: only visible after the user clicks it."""
    with st.expander(f"💡 {title}"):
        st.markdown(text)


# =====================================================================
# MENU 1: GRAPH VISUALIZATION & PROPERTIES
# =====================================================================
def menu_1_graph_app():
    banner(
        "📊 Menu 1: Graph Visualization & Properties",
        "Analyze a random graph: generate it, read its key metrics (density, connectivity, "
        "average degree), and inspect its adjacency matrix and distance-matrix heatmap.",
        "#4338ca", "#7c3aed",
    )
    guide(
        "What can I do on this page? (click to open)",
        """
This page creates a **random graph** (dots = *nodes*, lines = *edges*) and explains it with numbers and tables.

1. Choose how many nodes and edges you want in the **Graph Controls** box.
2. Press **Generate Random Graph** to get a new random layout.
3. Read the colored **metric cards**, the **graph picture**, the **adjacency matrix** and the **distance heatmap**.
4. Open any 💡 note or ❔ icon next to a feature to see what it does.
""",
    )

    # ---------------- Controls ----------------
    with box("blue", "m1_controls"):
        st.subheader("⚙️ Graph Controls")
        k1, k2, k3 = st.columns([2, 2, 1])
        n = k1.slider(
            "Number of Nodes (|V|)", 4, 20, 8,
            help="How many dots (vertices) the graph has. Range: 4 to 20.",
        )
        m_req = k2.slider(
            "Number of Edges (|E|)", 4, 40, 12,
            help="How many lines (edges) connect the nodes. Range: 4 to 40. "
                 "It is automatically limited to |V|(|V|-1)/2 for a simple graph.",
        )
        k3.write("")
        k3.write("")
        regenerate = k3.button(
            "Generate Random Graph", type="primary",
            help="Creates a new random graph with the same number of nodes and edges.",
        )
        guide(
            "How do these controls work?",
            """
- **Number of Nodes (|V|):** the number of dots in the graph.
- **Number of Edges (|E|):** the number of lines between dots.
- **Generate Random Graph:** same sizes, but a *different* random arrangement of edges.
- **Edge validation:** a *simple undirected graph* (no loops, no double edges) can have at most
  `|V| × (|V| − 1) / 2` edges. If you pick more, the app lowers |E| to that maximum and shows a message.
- The graph stays the same while you scroll or open notes. It only changes when you press the button
  or move a slider.
""",
        )

    # ---------------- Edge validation ----------------
    max_edges = n * (n - 1) // 2
    m = m_req
    if m_req > max_edges:
        m = max_edges
        st.error(
            f"A simple undirected graph with |V| = {n} can have at most "
            f"|V|(|V|-1)/2 = {max_edges} edges. |E| was adjusted from {m_req} to {m}."
        )

    # ---------------- Graph kept in session_state ----------------
    params = (n, m)
    if (
        regenerate
        or "m1_graph" not in st.session_state
        or st.session_state.get("m1_params") != params
    ):
        seed = random.randint(0, 10**6)
        g = nx.gnm_random_graph(n, m, seed=seed)
        st.session_state["m1_graph"] = g
        st.session_state["m1_pos"] = nx.spring_layout(g, seed=seed)
        st.session_state["m1_params"] = params

    G: nx.Graph = st.session_state["m1_graph"]
    pos = st.session_state["m1_pos"]
    n_nodes, n_edges = G.number_of_nodes(), G.number_of_edges()

    # ---------------- Metric cards ----------------
    st.subheader("📌 Key Graph Metrics")
    c1, c2, c3, c4, c5 = st.columns(5)
    connected = nx.is_connected(G)
    card(c1, "blue", "m1_nodes", "Total Nodes (|V|)", n_nodes,
         "Number of dots (vertices) in the graph.")
    card(c2, "purple", "m1_edges", "Total Edges (|E|)", n_edges,
         "Number of lines (edges) in the graph.")
    card(c3, "teal", "m1_density", "Graph Density", round(nx.density(G), 3),
         "Share of possible edges that actually exist: 0 = no edges, 1 = every pair is connected.")
    card(c4, "green" if connected else "red", "m1_conn", "Connected?", "YES" if connected else "NO",
         "YES = you can travel from any node to any other node. NO = the graph is split into separate parts.")
    card(c5, "orange", "m1_deg", "Average Node Degree", round(2 * n_edges / n_nodes, 2),
         "Average number of edges touching one node = (2 × |E|) / |V|.")
    guide(
        "What do these metric cards mean?",
        """
| Card | Meaning |
|---|---|
| **Total Nodes (|V|)** | How many dots the graph has. |
| **Total Edges (|E|)** | How many lines the graph has. |
| **Graph Density** | Edges that exist ÷ edges that *could* exist. Near 0 = sparse, near 1 = crowded. |
| **Connected?** | **YES** if every node can reach every other node, **NO** if the graph is in separate pieces. |
| **Average Node Degree** | On average, how many neighbors each node has. |
""",
    )

    # ---------------- Graph plot + adjacency matrix ----------------
    left, right = st.columns(2)
    with left:
        with box("purple", "m1_plot"):
            st.subheader("🕸 Graph Plot")
            fig, ax = plt.subplots(figsize=(6, 5))
            nx.draw_networkx_edges(G, pos, ax=ax, edge_color="gray", width=1.5)
            nx.draw_networkx_nodes(G, pos, ax=ax, node_color="skyblue", node_size=650, edgecolors="black")
            nx.draw_networkx_labels(G, pos, ax=ax, font_size=10, font_weight="bold")
            ax.axis("off")
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
            guide(
                "How do I read the graph picture?",
                "Each **blue circle** is a node and the number inside is its ID. Each **gray line** is an edge "
                "linking two nodes. Positions come from a *spring layout*, which only makes the picture readable; "
                "distances on screen have no meaning.",
            )

    with right:
        with box("teal", "m1_adj"):
            st.subheader("🔢 Adjacency Matrix")
            adj = nx.to_pandas_adjacency(G, dtype=int)
            labels = [f"Node {i}" for i in adj.index]
            adj.index = labels
            adj.columns = labels
            st.dataframe(adj, width="stretch")
            guide(
                "How do I read the adjacency matrix?",
                "Rows and columns are nodes. A cell is **1** if the row node and the column node are directly "
                "connected by an edge, otherwise **0**. The table is symmetric (the graph is undirected) and the "
                "diagonal is always 0 (no self-loops). The sum of a row equals that node's degree.",
            )

    # ---------------- Distance matrix & heatmap ----------------
    with box("orange", "m1_heat"):
        st.subheader("🔥 Distance Matrix & Heatmap")
        lengths = dict(nx.all_pairs_shortest_path_length(G))
        nodes = list(G.nodes())
        dist = pd.DataFrame(lengths).T.reindex(index=nodes, columns=nodes)
        dist = dist.fillna(-1).astype(int)  # -1 = no path (disconnected pair)
        dist.index = [f"Node {i}" for i in nodes]
        dist.columns = [f"Node {i}" for i in nodes]

        if not connected:
            st.warning("The graph is disconnected: unreachable node pairs are stored as -1 and left blank in the heatmap.")

        side = max(5, min(12, 0.55 * n_nodes + 2))
        fig2, ax2 = plt.subplots(figsize=(side, side * 0.8))
        sns.heatmap(
            dist, annot=True, fmt="d", cmap="YlGnBu", mask=(dist == -1),
            linewidths=0.5, linecolor="white",
            cbar_kws={"label": "Shortest path length (hops)"}, ax=ax2,
        )
        ax2.set_title("All-Pairs Shortest Path Length (Distance Matrix)")
        fig2.tight_layout()
        st.pyplot(fig2)
        plt.close(fig2)
        guide(
            "How do I read the heatmap?",
            "Each cell shows the **minimum number of edges** you must follow to get from the row node to the "
            "column node. Darker colors mean longer distances. The diagonal is 0 (a node to itself). "
            "**Blank cells** (shown as -1 in the data) mean there is no path because the graph is disconnected.",
        )

    with st.expander("📘 Theory: graph properties used in this menu"):
        st.markdown(
            r"""
- **Simple undirected graph:** no loops, no multi-edges; maximum edges $\binom{|V|}{2}=\frac{|V|(|V|-1)}{2}$.
- **Density:** $D=\frac{2|E|}{|V|(|V|-1)}$, the fraction of possible edges that exist.
- **Average degree:** by the Handshaking Lemma, $\sum \deg(v)=2|E|$, hence $\bar d=\frac{2|E|}{|V|}$.
- **Connectivity:** a graph is connected if a path exists between every pair of vertices.
- **Adjacency matrix:** $A_{ij}=1$ if $\{i,j\}\in E$, else $0$ (symmetric for undirected graphs).
- **Distance matrix:** $D_{ij}$ = length of the shortest path from $i$ to $j$ (BFS for unweighted graphs).
"""
        )


# =====================================================================
# MENU 2: JAVA ISLAND SHORTEST PATH
# =====================================================================
# (longitude, latitude)
JAVA_CITIES = {
    "Serang": (106.15, -6.12), "Jakarta": (106.85, -6.21), "Bogor": (106.80, -6.60),
    "Bekasi": (107.00, -6.24), "Karawang": (107.34, -6.32), "Purwakarta": (107.44, -6.55),
    "Subang": (107.76, -6.57), "Bandung": (107.61, -6.91), "Sumedang": (107.92, -6.86),
    "Garut": (107.91, -7.21), "Tasikmalaya": (108.22, -7.33), "Cirebon": (108.55, -6.71),
    "Indramayu": (108.32, -6.33), "Brebes": (109.04, -6.87), "Tegal": (109.14, -6.87),
    "Purwokerto": (109.23, -7.42), "Cilacap": (109.01, -7.73), "Pekalongan": (109.68, -6.89),
    "Kebumen": (109.65, -7.67), "Magelang": (110.22, -7.47), "Semarang": (110.42, -6.97),
    "Salatiga": (110.50, -7.33), "Yogyakarta": (110.37, -7.80), "Bantul": (110.33, -7.89),
    "Surakarta": (110.82, -7.57), "Ngawi": (111.45, -7.40), "Madiun": (111.52, -7.63),
    "Kediri": (112.02, -7.82), "Surabaya": (112.75, -7.25), "Malang": (112.63, -7.98),
    "Probolinggo": (113.22, -7.75), "Jember": (113.70, -8.17), "Banyuwangi": (114.37, -8.22),
}

# Approximate road distances (km) between neighboring cities
JAVA_ROADS = [
    ("Serang", "Jakarta", 90), ("Serang", "Bogor", 110),
    ("Jakarta", "Bogor", 55), ("Jakarta", "Bekasi", 25),
    ("Bogor", "Bekasi", 50), ("Bogor", "Purwakarta", 100), ("Bogor", "Bandung", 120),
    ("Bekasi", "Karawang", 45), ("Karawang", "Purwakarta", 40), ("Karawang", "Subang", 70),
    ("Purwakarta", "Subang", 45), ("Purwakarta", "Bandung", 60),
    ("Subang", "Bandung", 50), ("Subang", "Sumedang", 70), ("Subang", "Cirebon", 100),
    ("Subang", "Indramayu", 80), ("Bandung", "Sumedang", 45), ("Bandung", "Garut", 65),
    ("Sumedang", "Cirebon", 65), ("Sumedang", "Garut", 55),
    ("Garut", "Tasikmalaya", 55), ("Tasikmalaya", "Purwokerto", 120),
    ("Tasikmalaya", "Cilacap", 100), ("Cirebon", "Indramayu", 50),
    ("Cirebon", "Brebes", 55), ("Brebes", "Tegal", 15), ("Tegal", "Pekalongan", 60),
    ("Tegal", "Purwokerto", 70), ("Purwokerto", "Cilacap", 55),
    ("Purwokerto", "Kebumen", 65), ("Cilacap", "Kebumen", 70),
    ("Kebumen", "Yogyakarta", 100), ("Kebumen", "Magelang", 90),
    ("Pekalongan", "Semarang", 95), ("Semarang", "Salatiga", 50),
    ("Salatiga", "Magelang", 45), ("Magelang", "Yogyakarta", 45),
    ("Yogyakarta", "Bantul", 15), ("Salatiga", "Surakarta", 55),
    ("Yogyakarta", "Surakarta", 65), ("Surakarta", "Ngawi", 90),
    ("Ngawi", "Madiun", 35), ("Madiun", "Kediri", 85),
    ("Kediri", "Surabaya", 120), ("Kediri", "Malang", 105),
    ("Surabaya", "Malang", 95), ("Surabaya", "Probolinggo", 100),
    ("Malang", "Probolinggo", 80), ("Probolinggo", "Jember", 90),
    ("Jember", "Banyuwangi", 110),
]


@st.cache_resource
def build_java_graph() -> nx.Graph:
    G = nx.Graph()
    for city, (lon, lat) in JAVA_CITIES.items():
        G.add_node(city, pos=(lon, lat))
    for a, b, w in JAVA_ROADS:
        G.add_edge(a, b, weight=w)
    return G


def menu_2_shortest_path():
    banner(
        "🗺️ Menu 2: Java Island Shortest Path",
        "Pick two cities on Java Island and find the shortest road route between them "
        "using Dijkstra's Algorithm on a weighted graph of 33 cities.",
        "#0d9488", "#2563eb",
    )
    guide(
        "What can I do on this page? (click to open)",
        """
Here every **city is a node** and every **road is an edge** whose weight is its length in **kilometers**.

1. Choose an **Origin City** and a **Destination City**.
2. The app finds the route with the smallest total distance (**Dijkstra's Algorithm**).
3. See the total distance, the route as text, the highlighted map, and a step-by-step table.
""",
    )

    G = build_java_graph()
    cities = list(JAVA_CITIES.keys())
    pos = {c: JAVA_CITIES[c] for c in cities}

    with box("purple", "m2_controls"):
        st.subheader("🧭 Choose Your Trip")
        c1, c2 = st.columns(2)
        origin = c1.selectbox(
            "Origin City", cities, index=cities.index("Bantul"),
            help="The city where your trip starts.",
        )
        dest = c2.selectbox(
            "Destination City", cities, index=cities.index("Sumedang"),
            help="The city where your trip ends. It must differ from the origin.",
        )
        show_all = st.checkbox(
            "Show distance labels (km) on all routes", value=False,
            help="Off: only the chosen route shows distances (cleaner map). On: every road shows its distance.",
        )
        guide(
            "How do these controls work?",
            """
- **Origin City / Destination City:** the start and end of your trip. They must be two *different* cities,
  otherwise a warning appears.
- **Show distance labels (km) on all routes:** turn on to see the length of *every* road. It is off by default
  so the map stays clean; the distances of the selected route are always shown in red.
""",
        )

    if origin == dest:
        st.warning("Origin and Destination are identical. Please select two different cities.")
        return

    # ---------------- Dijkstra (cached in session_state) ----------------
    key = (origin, dest)
    if st.session_state.get("m2_key") != key:
        path = nx.dijkstra_path(G, origin, dest, weight="weight")
        total = nx.dijkstra_path_length(G, origin, dest, weight="weight")
        st.session_state["m2_key"] = key
        st.session_state["m2_result"] = (path, total)
    path, total = st.session_state["m2_result"]
    path_edges = list(zip(path[:-1], path[1:]))

    st.subheader("📌 Route Summary")
    m1, m2, m3 = st.columns(3)
    card(m1, "red", "m2_dist", "Total Shortest Distance", f"{total:,.0f} km",
         "Sum of all road segments on the best route.")
    card(m2, "orange", "m2_cities", "Cities Visited", len(path),
         "Number of cities on the route, including origin and destination.")
    card(m3, "blue", "m2_segments", "Road Segments", len(path_edges),
         "Number of road links (edges) between consecutive cities on the route.")
    st.success("**Route:** " + " → ".join(path))
    guide(
        "What do these cards mean?",
        """
- **Total Shortest Distance:** the smallest possible total kilometers from origin to destination.
- **Cities Visited:** how many cities you pass, counting the first and the last.
- **Road Segments:** how many separate road links you drive (always *cities − 1*).
- **Route:** the cities in order, separated by arrows.
""",
    )

    # ---------------- Map ----------------
    with box("blue", "m2_map"):
        st.subheader("🗺️ Java Island Map")
        fig, ax = plt.subplots(figsize=(14, 6))
        path_set = {frozenset(e) for e in path_edges}
        other_edges = [e for e in G.edges() if frozenset(e) not in path_set]

        nx.draw_networkx_edges(G, pos, edgelist=other_edges, ax=ax, edge_color="#D0D3D4", width=1.0, alpha=0.6)
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, ax=ax, edge_color="#FF2B2B", width=4.0)

        transit = path[1:-1]
        others = [c for c in cities if c not in path]
        nx.draw_networkx_nodes(G, pos, nodelist=others, ax=ax, node_color="#5DADE2", node_size=180)
        nx.draw_networkx_nodes(G, pos, nodelist=transit, ax=ax, node_color="#FF7F50", node_size=300)
        nx.draw_networkx_nodes(G, pos, nodelist=[origin], ax=ax, node_color="#2ECC71", node_size=520, edgecolors="black")
        nx.draw_networkx_nodes(G, pos, nodelist=[dest], ax=ax, node_color="#C0392B", node_size=520, edgecolors="black")

        label_pos = {c: (x, y + 0.11) for c, (x, y) in pos.items()}
        nx.draw_networkx_labels(G, label_pos, ax=ax, font_size=7, font_weight="bold")

        if show_all:
            nx.draw_networkx_edge_labels(
                G, pos, ax=ax, edge_labels={e: f"{G[e[0]][e[1]]['weight']}" for e in other_edges},
                font_size=6, font_color="gray", rotate=False, bbox=dict(alpha=0, pad=0),
            )
        nx.draw_networkx_edge_labels(
            G, pos, ax=ax, edge_labels={e: f"{G[e[0]][e[1]]['weight']} km" for e in path_edges},
            font_size=8, font_color="#B00000", font_weight="bold", rotate=False,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.8, pad=0.5),
        )

        legend = [
            Line2D([0], [0], marker="o", color="w", markerfacecolor="#2ECC71", markersize=12, label="Origin City"),
            Line2D([0], [0], marker="o", color="w", markerfacecolor="#C0392B", markersize=12, label="Destination City"),
            Line2D([0], [0], marker="o", color="w", markerfacecolor="#FF7F50", markersize=10, label="Transit City"),
            Line2D([0], [0], marker="o", color="w", markerfacecolor="#5DADE2", markersize=8, label="Other City"),
            Line2D([0], [0], color="#FF2B2B", lw=4, label="Shortest Path"),
        ]
        ax.legend(handles=legend, loc="upper right")
        ax.set_title(f"Shortest Path: {origin} → {dest} (Total {total:,.0f} km)", fontsize=13, fontweight="bold")
        ax.set_aspect("equal", adjustable="datalim")
        ax.axis("off")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
        guide(
            "How do I read the map?",
            """
City positions use real longitude/latitude, so the picture has the shape of Java (west on the left, east on the right).

- 🟢 **Green circle:** origin city. 🔴 **Dark red circle:** destination city.
- 🟠 **Orange circles:** transit cities you pass on the way. 🔵 **Light-blue circles:** cities not used.
- **Thick red line:** the shortest path, with each segment's distance in km.
- **Thin gray lines:** all other roads (add distances with the checkbox above).
""",
        )

    # ---------------- Breakdown table ----------------
    with box("teal", "m2_table"):
        st.subheader("📋 Detailed Route Breakdown")
        rows, cum = [], 0
        for i, (a, b) in enumerate(path_edges, start=1):
            w = G[a][b]["weight"]
            cum += w
            rows.append({
                "Step": i, "From City": a, "To City": b,
                "Segment Distance (km)": w, "Cumulative Distance (km)": cum,
            })
        st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
        guide(
            "How do I read this table?",
            "Each row is one part of the trip. **Segment Distance** is the length of that single road; "
            "**Cumulative Distance** is the running total, so the last row equals the Total Shortest Distance.",
        )

    with st.expander("📘 Theory: Dijkstra's Algorithm"):
        st.markdown(
            r"""
Dijkstra's algorithm finds the shortest path from a source in a graph with **non-negative edge weights**.

1. Set $d(s)=0$ and $d(v)=\infty$ for all other vertices.
2. Repeatedly pick the unvisited vertex $u$ with smallest $d(u)$ and mark it visited.
3. Relax each edge $(u,v)$: if $d(u)+w(u,v)<d(v)$, update $d(v)$ and remember $u$ as the predecessor.
4. Stop when the destination is visited; follow predecessors back to rebuild the path.

With a binary heap the complexity is $O((|V|+|E|)\log|V|)$.
Distances here are approximate road distances, intended for learning purposes.
"""
        )


# =====================================================================
# MENU 3: GNN DEMO
# =====================================================================
def gnn_presets(name: str, seed: int):
    if name == "Small Social/Referral Graph":
        G = nx.Graph([(0, 1), (0, 2), (1, 2), (1, 3), (3, 4), (4, 5), (3, 5)])
    elif name == "City Hub Graph":
        G = nx.Graph([(0, 1), (0, 2), (0, 3), (0, 4), (4, 5), (5, 6), (3, 6)])
    else:  # Random Small Graph
        rng = random.Random(seed)
        n = rng.randint(5, 8)
        while True:
            G = nx.gnm_random_graph(n, n + rng.randint(1, 3), seed=rng.randint(0, 10**6))
            if nx.is_connected(G):
                break
    return G


def make_features(G: nx.Graph, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    max_deg = max(dict(G.degree()).values()) or 1
    data = {
        n: [int(rng.integers(1, 10)), round(G.degree(n) / max_deg, 2), round(float(rng.random()), 2)]
        for n in sorted(G.nodes())
    }
    return pd.DataFrame(data, index=["activity_score", "degree_norm", "signal"]).T


def fmt(v) -> str:
    return "[" + ", ".join(f"{x:.2f}" for x in v) + "]"


def aggregate(vecs: np.ndarray, how: str) -> np.ndarray:
    if len(vecs) == 0:
        return np.zeros(vecs.shape[1] if vecs.ndim == 2 else 3)
    return {"Mean": vecs.mean(0), "Sum": vecs.sum(0), "Max": vecs.max(0)}[how]


def menu_3_gnn_demo():
    banner(
        "🧠 Menu 3: Graph Neural Networks (GNN) Demo",
        "Learn how a GNN lets every node collect information from its neighbors, then play with a "
        "live neighborhood-aggregation simulation.",
        "#db2777", "#7c3aed",
    )

    # ---------------- 1. Educational section ----------------
    with box("blue", "m3_edu"):
        st.header("1. What is a Graph Neural Network?")
        st.markdown(
            """
**Why GNNs for graphs?** Standard neural networks expect fixed-size grids or tables (images, rows).
Graphs are irregular: every node has a different number of neighbors (varying degree) and there is
no natural node ordering. GNNs process each node using *its own neighborhood*, so they work on any graph shape.

**Node embeddings.** Each node starts with initial features (e.g. a numeric vector such as
`[activity_score, degree_norm, signal]`). A GNN learns a denser numerical representation, the
*embedding*, that captures both the node's own attributes and its position in the local graph.

**Message passing & neighborhood aggregation** (repeated at every layer):
1. **Message:** each neighbor sends a message derived from its current feature/embedding.
2. **Aggregate & update:** the target node aggregates incoming messages (**Mean**, **Sum**, or **Max**)
   and updates its embedding, e.g. combining its previous state with the aggregated signal, optionally
   through a non-linearity such as **ReLU**.

**Depth:** with 1 layer a node sees its **1-hop** neighbors; with 2 layers, information has travelled
two edges, giving a **2-hop receptive field** (neighbors of neighbors).
"""
        )
        guide(
            "Explain it in everyday words",
            """
Imagine a group chat. Every person (node) has some personal information (features). In each round, everybody
**listens to their friends** (neighbors), **summarizes** what they heard, and **updates their own opinion**.
After one round you know about your friends; after two rounds you also know about *friends of friends*.
That is exactly what a GNN does with numbers.
""",
        )

    # ---------------- 2. Simulation setup ----------------
    st.header("2. Interactive Neighborhood Aggregation Simulation")
    guide(
        "How to use this simulation (click to open)",
        """
1. Pick a **graph preset** and look at the **feature table** (the starting numbers of every node).
2. Choose a **Target Node**: the node that will collect information.
3. Choose how neighbors are combined (**Mean / Sum / Max**), how many **hops**, and whether to show only the
   aggregated signal or the **updated embedding**.
4. Compare the **graph picture** with the **step-by-step math** below it.
""",
    )

    with box("purple", "m3_setup"):
        st.subheader("🧩 Graph & Feature Setup")
        s1, s2 = st.columns([3, 1])
        preset = s1.selectbox(
            "Sample graph preset",
            ["Small Social/Referral Graph", "City Hub Graph", "Random Small Graph (5-8 nodes)"],
            help="Choose the example graph used in the simulation.",
        )
        if "m3_seed" not in st.session_state:
            st.session_state["m3_seed"] = 42
        s2.write("")
        s2.write("")
        if s2.button("🔄 Regenerate features", help="Creates new random starting values for every node."):
            st.session_state["m3_seed"] += 1
        seed = st.session_state["m3_seed"]

        G = gnn_presets(preset, seed)
        X = make_features(G, seed)
        st.session_state["m3_graph"] = G
        st.session_state["m3_features"] = X

        st.markdown("**Initial node features**")
        st.dataframe(X.rename(index=lambda i: f"Node {i}"), width="stretch")
        guide(
            "What are these presets and features?",
            """
- **Small Social/Referral Graph:** friends who refer each other. **City Hub Graph:** one busy hub (node 0) linked
  to many nodes. **Random Small Graph:** a random connected graph with 5-8 nodes.
- **activity_score:** how active the node is (1-9). **degree_norm:** number of neighbors divided by the largest
  number of neighbors in the graph. **signal:** a random value between 0 and 1.
- **Regenerate features** gives every node new random starting numbers (the graph shape stays the same,
  except for the random preset).
""",
        )

    with box("teal", "m3_controls"):
        st.subheader("🎛️ Simulation Controls")
        k1, k2, k3, k4 = st.columns(4)
        target = k1.selectbox(
            "Target Node", sorted(G.nodes()),
            help="The node that collects (aggregates) information from its neighbors.",
        )
        agg_name = k2.selectbox(
            "Aggregation function", ["Mean", "Sum", "Max"],
            help="How neighbor vectors are combined: average, total, or element-wise maximum.",
        )
        hops = 1 if k3.radio(
            "Message passing", ["1 Hop", "2 Hops"], horizontal=True,
            help="1 Hop: only direct neighbors. 2 Hops: neighbors of neighbors also contribute.",
        ) == "1 Hop" else 2
        rule = k4.radio(
            "Output", ["Neighbor Aggregation Only", "Updated Node Embedding"],
            help="Aggregation Only: show just the neighbors' combined signal. "
                 "Updated Embedding: mix the node's own vector with that signal and apply ReLU.",
        )
        use_update = rule == "Updated Node Embedding"
        guide(
            "What does each control do?",
            """
- **Target Node:** the node we follow in detail.
- **Aggregation function:** **Mean** = average of neighbor vectors; **Sum** = add them up; **Max** = keep the
  largest value for each feature.
- **Message passing:** **1 Hop** uses direct neighbors only; **2 Hops** repeats the process a second time, so
  information from neighbors-of-neighbors reaches the target.
- **Output:** **Neighbor Aggregation Only** shows just the combined neighbor signal.
  **Updated Node Embedding** also mixes in the node's own previous vector: `ReLU(0.5·self + 0.5·aggregated)`
  (ReLU turns negative numbers into 0).
""",
        )

    # ---------------- Run message passing ----------------
    H = [{n: X.loc[n].to_numpy(dtype=float) for n in G.nodes()}]
    for _ in range(hops):
        prev, new = H[-1], {}
        for v in G.nodes():
            nbrs = list(G.neighbors(v))
            agg = aggregate(np.array([prev[u] for u in nbrs]), agg_name)
            new[v] = np.maximum(0.5 * prev[v] + 0.5 * agg, 0) if use_update else agg
        H.append(new)

    hop1 = set(G.neighbors(target))
    hop2 = set()
    if hops == 2:
        for u in hop1:
            hop2 |= set(G.neighbors(u))
        hop2 -= hop1 | {target}

    # ---------------- Visualization ----------------
    pos = nx.spring_layout(G, seed=7)
    colors = [
        "gold" if n == target else "#FF7F50" if n in hop1 else "#58D68D" if n in hop2 else "#D5D8DC"
        for n in G.nodes()
    ]
    sizes = [1100 if n == target else 700 for n in G.nodes()]

    fig, ax = plt.subplots(figsize=(7, 5))
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#AEB6BF", width=1.5)
    msg1 = [(u, target) for u in hop1]
    msg2 = [(w, u) for u in hop1 for w in G.neighbors(u) if w in hop2] if hops == 2 else []
    D = nx.DiGraph()
    D.add_nodes_from(G.nodes())
    D.add_edges_from(msg1 + msg2)
    if msg1:
        nx.draw_networkx_edges(D, pos, edgelist=msg1, ax=ax, edge_color="red", width=3, arrows=True,
                               arrowsize=22, node_size=sizes, connectionstyle="arc3,rad=0.08")
    if msg2:
        nx.draw_networkx_edges(D, pos, edgelist=msg2, ax=ax, edge_color="#2E86C1", width=2.5, arrows=True,
                               arrowsize=18, node_size=sizes, style="dashed", connectionstyle="arc3,rad=0.08")
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=colors, node_size=sizes, edgecolors="black")
    nx.draw_networkx_labels(G, pos, ax=ax, font_weight="bold")
    legend = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor="gold", markeredgecolor="black", markersize=16, label="Target node"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#FF7F50", markersize=11, label="1-hop neighbor"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#58D68D", markersize=11, label="2-hop neighbor"),
        Line2D([0], [0], color="red", lw=3, label="Message (layer 1)"),
    ]
    if hops == 2:
        legend.append(Line2D([0], [0], color="#2E86C1", lw=2.5, ls="--", label="Message (layer 2)"))
    ax.legend(handles=legend, loc="best", fontsize=8)
    ax.set_title(f"Target node {target}: {agg_name} aggregation, {hops} hop(s)")
    ax.axis("off")
    fig.tight_layout()

    gcol, tcol = st.columns([3, 2])
    with gcol:
        with box("orange", "m3_graph"):
            st.subheader("🕸 Message Flow")
            st.pyplot(fig)
            guide(
                "How do I read this picture?",
                "🟡 **Gold** = target node. 🟠 **Orange** = 1-hop neighbors (direct friends). "
                "🟢 **Green** = 2-hop neighbors (only when 2 Hops is selected). Gray = not involved. "
                "**Red arrows** show layer-1 messages flowing into the target; **blue dashed arrows** show "
                "layer-2 messages flowing into the 1-hop neighbors.",
            )
    plt.close(fig)

    with tcol:
        with box("green", "m3_result"):
            st.subheader("✅ Result")
            st.markdown(f"**Before (initial):** `{fmt(H[0][target])}`")
            st.markdown(f"**After {hops} layer(s):** `{fmt(H[-1][target])}`")
            st.caption(
                "Update rule: h' = ReLU(0.5·h_self + 0.5·aggregated)" if use_update
                else "Output = aggregated neighbor signal only"
            )
            guide(
                "What does the result show?",
                "**Before** is the target's starting vector. **After** is its new vector once the chosen number of "
                "message-passing layers is finished. Comparing them shows how much the neighborhood changed the node.",
            )

    # ---------------- Step-by-step breakdown ----------------
    with box("pink", "m3_steps"):
        st.subheader("🧮 Step-by-step breakdown (target node)")
        guide(
            "How do I read the breakdown?",
            "Each layer lists the vectors the target **receives** from its neighbors, shows the calculation "
            "(Sum, Mean or Max) and then the new vector. In layer 2 the neighbor vectors are the *layer-1 results*, "
            "which is how 2-hop information reaches the target.",
        )
        for layer in range(1, hops + 1):
            prev = H[layer - 1]
            nbrs = sorted(G.neighbors(target))
            vecs = np.array([prev[u] for u in nbrs]) if nbrs else np.zeros((0, 3))
            with st.expander(f"Layer {layer}: node {target} aggregates from {len(nbrs)} neighbor(s)", expanded=True):
                if layer == 2:
                    st.caption("Neighbor vectors below are already layer-1 embeddings (they carry 2-hop information).")
                if not nbrs:
                    st.info("This node has no neighbors, so the aggregated message is the zero vector.")
                else:
                    st.dataframe(
                        pd.DataFrame(vecs, index=[f"Node {u}" for u in nbrs],
                                     columns=["activity_score", "degree_norm", "signal"]).round(2),
                        width="stretch",
                    )
                    if agg_name == "Sum":
                        st.markdown(f"**Sum:** `{' + '.join(fmt(v) for v in vecs)}` = `{fmt(vecs.sum(0))}`")
                    elif agg_name == "Mean":
                        st.markdown(f"**Mean:** `({' + '.join(fmt(v) for v in vecs)}) / {len(nbrs)}` = `{fmt(vecs.mean(0))}`")
                    else:
                        st.markdown(f"**Max (element-wise):** over {', '.join(fmt(v) for v in vecs)} = `{fmt(vecs.max(0))}`")
                agg = aggregate(vecs, agg_name)
                if use_update:
                    self_v = prev[target]
                    mix = 0.5 * self_v + 0.5 * agg
                    st.markdown(f"**Self vector:** `{fmt(self_v)}`")
                    st.markdown(
                        f"**Update:** ReLU(0.5·`{fmt(self_v)}` + 0.5·`{fmt(agg)}`) = ReLU(`{fmt(mix)}`) "
                        f"= **`{fmt(H[layer][target])}`**"
                    )
                else:
                    st.markdown(f"**Layer {layer} output:** **`{fmt(H[layer][target])}`**")

    with st.expander("📘 Theory: GNN layer formula"):
        st.markdown(
            r"""
A generic message-passing layer:

$$h_v^{(k)}=\sigma\Big(W\cdot \mathrm{COMBINE}\big(h_v^{(k-1)},\ \mathrm{AGG}_{u\in\mathcal N(v)}\ h_u^{(k-1)}\big)\Big)$$

- `AGG` ∈ {Mean, Sum, Max} is **permutation-invariant**: neighbor order does not matter.
- Mean is degree-normalized, Sum grows with degree, Max keeps the strongest signal per feature.
- This demo omits the learnable weights $W$ to keep the arithmetic visible.
"""
        )


# =====================================================================
# MAIN
# =====================================================================
MENUS = {
    "📊 Menu 1: Graph Properties": menu_1_graph_app,
    "🗺️ Menu 2: Java Shortest Path": menu_2_shortest_path,
    "🧠 Menu 3: GNN Demo": menu_3_gnn_demo,
}


def main():
    st.set_page_config(
        page_title="Final Project Discrete Mathematics - Graph Theory",
        page_icon="🕸",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown(CSS, unsafe_allow_html=True)

    # Menu bar fixed at the bottom of the screen (always visible; position set by CSS)
    with st.container(key="bottom_nav"):
        choice = st.radio(
            "Navigation", list(MENUS), horizontal=True,
            label_visibility="collapsed", key="nav_choice",
        )

    # Centered application title
    st.markdown(
        '<div class="app-title"><h1>🕸 GRAPH THEORY</h1>'
        "<p>Final Project Discrete Mathematics</p></div>",
        unsafe_allow_html=True,
    )
    guide(
        "How to use this app (click to open)",
        """
- **Switch pages** with the menu bar fixed at the **bottom** of the screen.
- Look for **💡 notes** under each feature: click them to read a short explanation (they stay hidden otherwise).
- Hover over or tap the **❔ icons** next to sliders, buttons and cards for a quick tooltip.
- **📘 Theory** notes at the end of each page explain the discrete-mathematics ideas behind it.
""",
    )

    MENUS[choice]()

    # Pop-up credits at the very bottom of the sidebar
    st.sidebar.markdown("## 🕸 GRAPH THEORY")
    st.sidebar.write("Use the bar at the bottom of the screen to change pages.")
    with st.sidebar.popover("ℹ️ Info Kelompok"):
        st.markdown("### Final Project Discrete Mathematics")
        st.markdown("**Topic:** GRAPH THEORY")
        st.markdown("**Lecturer:** Dr. Edwin Setiawan Nugraha, S.Si., M.Sc.")
        st.divider()
        st.markdown(
            "1. **Ammar Haikal Amin** (021202600008)\n"
            "2. **Excellent Lennoel Runtuk** (021202600047)\n"
            "3. **Neysa Mayluya Kesita Sinaga** (021202600012)"
        )


if __name__ == "__main__":
    main()
