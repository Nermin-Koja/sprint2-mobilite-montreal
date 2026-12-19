"""AI-generated (Claude). Copy bronze files from gs://<GCS_BUCKET>/bronze/ to local disk."""
from . import config


def pull_bronze() -> int:
    from google.cloud import storage
    n = 0
    for blob in storage.Client().list_blobs(config.GCS_BUCKET, prefix="bronze/"):
        if blob.name.endswith("/"):
            continue
        dest = config.DATA / blob.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        blob.download_to_filename(dest)
        n += 1
    return n
