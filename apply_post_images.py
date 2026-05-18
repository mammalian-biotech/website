#!/usr/bin/env python3
"""Upload images and apply them to a Ghost post — feature image + in-post images."""

import hmac
import hashlib
import base64
import binascii
import json
import time
import urllib.request
import urllib.error
import sys
import os

GHOST_URL = "http://localhost:2370"
API_KEY = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"
ASSETS = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/assets/posts"


def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    header = base64.urlsafe_b64encode(json.dumps({"alg": "HS256", "kid": key_id, "typ": "JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat": iat, "exp": iat + 300, "aud": "/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()


def upload_image(image_path, ref):
    token = make_token()
    boundary = "----Boundary7MA4YWxkTrZu0gW"
    filename = os.path.basename(image_path)
    with open(image_path, "rb") as f:
        data = f.read()
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        f"Content-Type: image/png\r\n\r\n"
    ).encode() + data + (
        f"\r\n--{boundary}\r\n"
        f'Content-Disposition: form-data; name="ref"\r\n\r\n'
        f"{ref}\r\n"
        f"--{boundary}--\r\n"
    ).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/images/upload/",
        data=body,
        headers={
            "Authorization": f"Ghost {token}",
            "Accept-Version": "v5.0",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["images"][0]["url"]


def get_post(post_id):
    token = make_token()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/posts/{post_id}/?formats=html",
        headers={"Authorization": f"Ghost {token}", "Accept-Version": "v5.0"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["posts"][0]


def update_post(post_id, updated_at, feature_image, html):
    token = make_token()
    payload = json.dumps({
        "posts": [{
            "feature_image": feature_image,
            "html": html,
            "updated_at": updated_at,
        }]
    }).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/posts/{post_id}/?source=html",
        data=payload,
        headers={
            "Authorization": f"Ghost {token}",
            "Accept-Version": "v5.0",
            "Content-Type": "application/json",
        },
        method="PUT",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["posts"][0]


def img_card(url, caption=""):
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="kg-card kg-image-card"><img src="{url}" class="kg-image" alt="">{cap}</figure>'


def main():
    post_id   = "6a070df3fb28743db65d61ac"
    post_slug = "the-end-of-industrial-slaughter"

    image_dir = f"{ASSETS}/{post_slug}"

    print("Uploading feature image...")
    feature_url = upload_image(f"{image_dir}/feature.png", f"{post_slug}-feature")
    print(f"  → {feature_url}")

    print("Uploading meatpacking image...")
    meatpacking_url = upload_image(f"{image_dir}/meatpacking.png", f"{post_slug}-meatpacking")
    print(f"  → {meatpacking_url}")

    print("Uploading cultivation image...")
    cultivation_url = upload_image(f"{image_dir}/cultivation.png", f"{post_slug}-cultivation")
    print(f"  → {cultivation_url}")

    print("\nFetching current post content...")
    post = get_post(post_id)
    updated_at = post["updated_at"]
    current_html = post.get("html") or ""

    paragraphs = current_html.split("</p>")
    mid = len(paragraphs) // 2

    first_half  = "</p>".join(paragraphs[:mid]) + "</p>"
    second_half = "</p>".join(paragraphs[mid:])

    new_html = (
        first_half
        + img_card(meatpacking_url)
        + second_half
        + img_card(cultivation_url)
    )

    print("Updating post...")
    result = update_post(post_id, updated_at, feature_url, new_html)
    print(f"\nDone.")
    print(f"  Feature image: {result['feature_image']}")
    print(f"  Post URL: http://localhost:2370{result['url']}")


if __name__ == "__main__":
    main()
