from azure.ai.ml import MLClient
from azure.ai.ml.entities import Data
from azure.identity import DefaultAzureCredential

ml_client = MLClient(
    DefaultAzureCredential(),
    subscription_id="SUB_ID",
    resource_group_name="RG_NAME",
    workspace_name="WS_NAME"
)

data = Data(
    path="./salary_v2",
    type="mltable",
    name="salary-v2-data"
)

ml_client.data.create_or_update(data)
