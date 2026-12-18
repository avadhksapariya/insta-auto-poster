import time
import requests

from app.core.exceptions import ServiceUnavailableError

GRAPH_API_BASE = "https://graph.facebook.com/v27.0"


def publish_image_to_instagram(
    ig_user_id: str, access_token: str, public_image_url: str, caption: str
) -> dict:
    # 1. Create Media Container
    create_url = f"{GRAPH_API_BASE}/{ig_user_id}/media"
    res = requests.post(
        create_url,
        data={
            "image_url": public_image_url,
            "caption": caption,
            "access_token": access_token,
        },
        timeout=30,
    ).json()

    creation_id = res.get("id")
    if not creation_id:
        raise ServiceUnavailableError(
            message="Failed to create Instagram media container", data=res
        )

    # Brief pause for Meta servers to fetch and process the image
    time.sleep(5)

    # 2. Publish Container
    publish_url = f"{GRAPH_API_BASE}/{ig_user_id}/media_publish"
    pub_res = requests.post(
        publish_url,
        data={
            "creation_id": creation_id,
            "access_token": access_token,
        },
        timeout=30,
    ).json()

    return pub_res
