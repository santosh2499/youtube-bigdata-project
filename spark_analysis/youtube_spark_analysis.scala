import org.apache.spark.sql.functions._

val youtubeDF = spark.read
  .option("header","true")
  .option("inferSchema","true")
  .csv("hdfs://master:8020/youtube/raw/USvideos.csv")

val topViews = youtubeDF
  .select("title", "channel_title", "views")
  .orderBy(desc("views"))
  .limit(10)

val engagementDF = youtubeDF
  .withColumn(
    "engagement",
    (col("likes") + col("comment_count")) / col("views")
  )
  .select("title", "channel_title", "views", "likes", "comment_count", "engagement")

topViews
  .coalesce(1)
  .write
  .mode("overwrite")
  .option("header","true")
  .csv("hdfs://master:8020/youtube/output/top_views")

engagementDF
  .coalesce(1)
  .write
  .mode("overwrite")
  .option("header","true")
  .csv("hdfs://master:8020/youtube/output/engagement")
