# 📊 YouTube Video Analytics using Hadoop and Spark

## 📌 Project Overview
This project analyzes **YouTube video statistics** such as views, likes, and engagement
using **Big Data technologies**.

We built a complete pipeline using:
- **Apache Hadoop (HDFS)**
- **Apache Spark**
- **Streamlit (UI Dashboard)**

The system runs on a **multi-node cluster** with one master node and two worker nodes.

---

## 👥 Team Details
- **Team Size:** 3 members  
- **Role Distribution:**  
  - Cluster setup & configuration  
  - Spark analytics  
  - UI development  

---

## 🧱 System Architecture
- **1 Master Node**
  - NameNode
  - ResourceManager
  - Spark Master
- **2 Worker Nodes**
  - DataNode
  - NodeManager
  - Spark Worker

---

## ⚙️ Technologies Used
- Apache Hadoop 3.x
- Apache Spark 3.x
- HDFS
- YARN
- Scala (Spark Shell)
- Python
- Streamlit
- Ubuntu 24.04 (VM)

---

## 📂 Dataset
- **Source:** Public YouTube Trending Video Statistics dataset
- **Format:** CSV
- **Storage:** HDFS (`/youtube/raw/`)

---

## 🔍 Analytics Performed
- Top 10 videos by **views**
- Engagement score calculation:




youtube-bigdata-project/
│
├── README.md
├── .gitignore
│
├── spark_analysis/
│   └── youtube_spark_analysis.scala
│
├── ui/
│   └── youtube_dashboard.py
│
├── youtube_ui_data/
│   ├── top_views.csv
│   └── engagement.csv
│
├── docs/
│   └── project_architecture.md
│
└── screenshots/
    ├── hadoop_cluster.png
    ├── spark_ui.png
    ├── streamlit_dashboard.png




---

## 📊 Analytics Performed
- Top 10 videos by views
- Engagement score calculation
- Spark DataFrame analytics
- Results stored back into HDFS

---

## 🖥 UI Dashboard
A Streamlit-based dashboard is used to visualize:
- Top viewed videos
- Engagement statistics
- Key metrics

---

## ▶️ How to Run

### Hadoop
```bash
start-dfs.sh
start-yarn.sh


###Spark
spark-shell


###UI
source ui-env/bin/activate
streamlit run youtube_dashboard.py


👨‍💻 Author
Santosh Kumar
Angad
Rudra

Save & exit.


