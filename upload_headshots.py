#!/usr/bin/env python3

import hmac
import hashlib
import base64
import binascii
import json
import time
import subprocess
import urllib.request
import urllib.error

DB = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/website/content/data/ghost-local.db"

GHOST_URL = "http://localhost:2370"
API_KEY = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"
ASSETS = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/assets/people"

EMPLOYEES = [
    {"slug": "alex-rios",       "id": "2e16c7e7f7512524c6004c1e", "updated_at": "2026-05-15 14:15:42.068+00:00"},
    {"slug": "elena-markovic",  "id": "b0a49f3419baa197a67dc2d5", "updated_at": "2026-05-15 14:15:42.068+00:00"},
    {"slug": "kenji-watanabe",  "id": "d0362c50a89b37cef277951d", "updated_at": "2026-05-15 14:15:42.068+00:00"},
    {"slug": "maya-chen",       "id": "7c5a9e5682b7258072435314", "updated_at": "2026-05-15 14:15:42.068+00:00"},
    {"slug": "naomi-vale",      "id": "a74f8e80519e689b60e919ca", "updated_at": "2026-05-15 14:15:42.068+00:00"},
    {"slug": "samuel-ivic",     "id": "1f6046fa37bf42a1558ae554", "updated_at": "2026-05-15 14:15:42.068+00:00"},
    {"slug": "yuki-tanaka",     "id": "4385b4804de3026083ddc7e7", "updated_at": "2026-05-15 14:15:42.068+00:00"},
]


def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    exp = iat + 300
    header = base64.urlsafe_b64encode(json.dumps({"alg": "HS256", "kid": key_id, "typ": "JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat": iat, "exp": exp, "aud": "/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()


def upload_image(token, image_path, ref):
    boundary = "----FormBoundary7MA4YWxkTrZu0gW"
    with open(image_path, "rb") as f:
        image_data = f.read()

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="author-card.png"\r\n'
        f"Content-Type: image/png\r\n\r\n"
    ).encode() + image_data + (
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


def update_user_profile_image(user_id, profile_image):
    now = time.strftime("%Y-%m-%d %H:%M:%S.000+00:00", time.gmtime())
    sql = f"UPDATE users SET profile_image='{profile_image}', updated_at='{now}' WHERE id='{user_id}';"
    subprocess.run(["sqlite3", DB, sql], check=True)


def main():
    for emp in EMPLOYEES:
        token = make_token()
        image_path = f"{ASSETS}/{emp['slug']}/author-card.png"
        print(f"{emp['slug']}: uploading...", end=" ", flush=True)

        url = upload_image(token, image_path, emp["slug"])
        print(f"uploaded → {url}")

        update_user_profile_image(emp["id"], url)
        print(f"{emp['slug']}: profile_image set → {url}")


if __name__ == "__main__":
    main()
