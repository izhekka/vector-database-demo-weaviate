import weaviate
from weaviate.classes.config import Configure
from weaviate.connect import executor

from data import products_data

COLLECTION_NAME = "Product"

with weaviate.connect_to_local() as client:
    print("Successfully connected to Weaviate")

    if not executor.result(client.collections.exists(COLLECTION_NAME)):
        products = client.collections.create(
            name=COLLECTION_NAME,
            vector_config=Configure.Vectors.text2vec_transformers(
                vectorize_collection_name=True,
            ),
        )
        print(f"Created collection '{COLLECTION_NAME}'")
    else:
        products = client.collections.get(COLLECTION_NAME)
        print(f"Using existing collection '{COLLECTION_NAME}'")

    products_batch = list(
        map(lambda product: {
            "name": product["name"],
            "section": product["section"],
            "family": product["family"],
            "fit": product["fit"],
            "composition": product["composition"],
            "color": product["color"],
        }, products_data)
    )

    products.data.insert_many(products_batch)
    print(f"Successfully inserted {len(products_batch)} products")
