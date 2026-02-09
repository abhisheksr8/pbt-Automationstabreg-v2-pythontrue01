from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from argparse import Namespace
from prophecy.test import BaseTestCase
from prophecy.test.utils import *
from automationstabregpbt_v2_pythontrue01.graph.concat_customer_config_fields import *
from automationstabregpbt_v2_pythontrue01.config.ConfigStore import *


class concat_customer_config_fieldsTest(BaseTestCase):

    def test_unit_test_(self):
        dfIn0 = createDfFromResourceFiles(
            self.spark,
            'test/resources/data/automationstabregpbt_v2_pythontrue01/graph/concat_customer_config_fields/in0/schema.json',
            'test/resources/data/automationstabregpbt_v2_pythontrue01/graph/concat_customer_config_fields/in0/data/test_unit_test_.json',
            'in0'
        )
        dfOut = createDfFromResourceFiles(
            self.spark,
            'test/resources/data/automationstabregpbt_v2_pythontrue01/graph/concat_customer_config_fields/out/schema.json',
            'test/resources/data/automationstabregpbt_v2_pythontrue01/graph/concat_customer_config_fields/out/data/test_unit_test_.json',
            'out'
        )
        dfOutComputed = concat_customer_config_fields(self.spark, dfIn0)
        assertDFEquals(
            dfOut.select("phone", "email", "customer_id", "first_name", "last_name"),
            dfOutComputed.select("phone", "email", "customer_id", "first_name", "last_name"),
            self.maxUnequalRowsToShow
        )

    def setUp(self):
        BaseTestCase.setUp(self)
        import os
        fabricName = os.environ['FABRIC_NAME']
        Utils.initializeFromArgs(
            self.spark,
            Namespace(
              file = f"configs/resources/automationstabregpbt_v2_pythontrue01/{fabricName}.json",
              config = None,
              overrideJson = None,
              defaultConfFile = None
            )
        )
