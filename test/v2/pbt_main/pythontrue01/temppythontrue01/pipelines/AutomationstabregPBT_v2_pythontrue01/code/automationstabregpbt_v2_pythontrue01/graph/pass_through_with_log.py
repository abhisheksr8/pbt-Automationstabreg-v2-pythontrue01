from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from automationstabregpbt_v2_pythontrue01.config.ConfigStore import *
from automationstabregpbt_v2_pythontrue01.functions import *

def pass_through_with_log(spark: SparkSession, in0: DataFrame) -> DataFrame:
    print("Successfully Executed Son.")
    out0 = in0

    return out0
