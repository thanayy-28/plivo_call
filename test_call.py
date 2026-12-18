import os
import plivo
from dotenv import load_dotenv

load_dotenv()
client = plivo.RestClient(os.getenv("PLIVO_AUTH_ID"), os.getenv("PLIVO_AUTH_TOKEN"))

response = client.calls.create(
    from_=os.getenv("FROM_NUMBER"),
    to_=os.getenv("TO_NUMBER"),
    answer_url="https://s3.amazonaws.com/static.plivo.com/answer.xml",
    answer_method="GET",
)
print(response)