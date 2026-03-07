# Project Architecture

This project implements a Big Data analytics pipeline for YouTube video statistics.

## Architecture

1. Dataset stored in HDFS
2. Spark performs distributed analytics
3. Results stored back into HDFS
4. Streamlit UI visualizes results

## Components

Master Node:
- NameNode
- ResourceManager
- Spark Master

Worker Nodes:
- DataNode
- NodeManager
- Spark Worker

Pipeline:

Dataset → HDFS → Spark Processing → HDFS Output → Streamlit Dashboard
