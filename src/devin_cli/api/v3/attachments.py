from pathlib import Path
from urllib.parse import quote
from devin_cli.api.client import client

def upload_file(file_path: str):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
        
    with open(path, "rb") as f:
        files = {"file": f}
        # client.post handles Content-Type removal for files
        # The client will inject /organizations/{org_id}/ if configured
        return client.post("attachments", files=files)

def download_attachment(uuid: str, name: str):
    return client.get(f"attachments/{uuid}/{quote(name, safe='')}")
