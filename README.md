# YouTube Video Analytics using Hadoop and Spark

## Project Overview
This project performs distributed analytics on YouTube video statistics using
Apache Hadoop and Apache Spark. The results are visualized using a Streamlit dashboard.

## Technologies Used

- Apache Hadoop (HDFS, YARN)
- Apache Spark
- Python
- Streamlit
- Scala
- Ubuntu Linux
- VirtualBox

## Cluster Setup

- 1 Master Node
- 2 Worker Nodes
- Hadoop distributed file system
- Spark standalone cluster

## Dataset

Public YouTube trending video dataset containing:

- Video title
- Channel
- Views
- Likes
- Comments

## Spark Analytics

The Spark program performs:

- Top 10 videos by views
- Engagement score calculation

Engagement formula:
(likes + comment_count) / views



Results are saved into HDFS.

## UI Dashboard

A Streamlit dashboard displays:

- Top viewed videos
- Engagement analysis
- Charts and metrics

## How to Run

Start Hadoop:
start-dfs.sh
start-yarn.sh


Start Spark:
start-master.sh
start-worker.sh


Run UI:
source ui-env/bin/activate
streamlit run ui/youtube_dashboard.py



## Project Structure

youtube-bigdata-project/
├── spark_analysis/
├── ui/
├── youtube_ui_data/
├── docs/
├── screenshots/
└── README.md



## Author
\n
Santosh Kumar
Angad Aheer
Rudra Verma
