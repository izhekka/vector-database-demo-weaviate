import weaviate
from weaviate.classes.query import MetadataQuery

with weaviate.connect_to_local() as client:
    print("Successfully connected to Weaviate")

    products = client.collections.get("Product")

    response = products.query.near_text(
        query="Red T-Shirt",
        return_metadata=MetadataQuery(distance=True),
        limit=2,
        return_properties=["name", "family", "color"],
    )

    for item in response.objects:
        print(item.properties)
        print(item.metadata.distance)
