from strands import Agent
from strands.models import BedrockModel

# Use a model that doesn't require approval
agent = Agent(
    model=BedrockModel(
        model_id="amazon.titan-text-express-v1",  # This model is generally available
        region_name="us-east-1"
    )
)

response = agent("Explain DevOps in one sentence")
print(response)
