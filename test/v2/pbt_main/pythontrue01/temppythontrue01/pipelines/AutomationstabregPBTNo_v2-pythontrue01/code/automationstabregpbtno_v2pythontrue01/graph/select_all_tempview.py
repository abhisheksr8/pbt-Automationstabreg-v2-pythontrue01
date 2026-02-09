from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from automationstabregpbtno_v2pythontrue01.config.ConfigStore import *
from automationstabregpbtno_v2pythontrue01.functions import *

def select_all_tempview(spark: SparkSession, in0: DataFrame) -> (DataFrame):

    try:
        registerUDFs(spark)
    except NameError:
        print("registerUDFs not working")

    in0.createOrReplaceTempView("in0")
    df1 = spark.sql("select * from in0")

    return df1
