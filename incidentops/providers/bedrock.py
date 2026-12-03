import json
from ..prompts.templates import DIAGNOSIS

class BedrockProvider:
    def __init__(self, model_id):
        import boto3
        from botocore.config import Config
        self.client = boto3.client("bedrock-runtime", config=Config(connect_timeout=5, read_timeout=20, retries={"total_max_attempts":2}))
        self.model_id = model_id

    def diagnose(self, metrics, logs):
        response = self.client.converse(modelId=self.model_id,
            system=[{"text": DIAGNOSIS}],
            messages=[{"role":"user","content":[{"text":json.dumps({"metrics":metrics,"logs":logs})}]}],
            inferenceConfig={"maxTokens":400,"temperature":0})
        return json.loads("".join(x.get("text","") for x in response["output"]["message"]["content"]))
