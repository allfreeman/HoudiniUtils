import os
import hou

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/drive"]


def upload_loaded_file() -> str:
    keyfile_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    folder_id = os.environ.get("GDRIVE_FOLDER_ID")

    if not keyfile_path:
        raise EnvironmentError(
            "Environment variable GOOGLE_APPLICATION_CREDENTIALS is not set."
        )
    if not folder_id:
        raise EnvironmentError(
            "Environment variable GDRIVE_FOLDER_ID is not set."
        )

    creds = service_account.Credentials.from_service_account_file(
        keyfile_path, scopes=SCOPES
    )
    drive_service = build("drive", "v3", credentials=creds)

    load_path = hou.pwd().parm("Loaded_File").evalAsString()
    file_name = os.path.basename(load_path)
    file_metadata = {
        "name": file_name,
        "parents": [folder_id],
    }

    media = MediaFileUpload(load_path, mimetype="application/py")
    uploaded = (
        drive_service.files()
        .create(
            body=file_metadata,
            media_body=media,
            fields="id",
            supportsAllDrives=True,
        )
        .execute()
    )

    file_id = uploaded.get("id")
    print(f"File ID: {file_id}")
    return file_id


if __name__ == "__main__":
    upload_loaded_file()
