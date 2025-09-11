from azure.storage.blob import BlobServiceClient
from azure.core.exceptions import ResourceExistsError

# Replace with your Azure Storage account connection string
connection_string = "your_connection_string_here"

# Name of the container you want to create
container_name = "my-container"

try:
    # Create a BlobServiceClient
    blob_service_client = BlobServiceClient.from_connection_string(connection_string)

    # Create a container client
    container_client = blob_service_client.create_container(container_name)

    print(f"Container '{container_name}' created successfully.")

except ResourceExistsError:
    print(f"Container '{container_name}' already exists.")
except Exception as e:
    print(f"Error: {e}")
