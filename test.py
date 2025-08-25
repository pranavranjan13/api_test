from euriai import EuriaiClient

client = EuriaiClient(
    api_key="euri-bd68bff2f837d6c075c04355e38a540694a9bb979ac9f4d3da2dd18e06c779d2",
    model="gpt-4.1-nano"
)

response = client.generate_completion(
    prompt="Write a short poem about artificial intelligence.",
    temperature=0.7,
    max_tokens=300
)

print(response)