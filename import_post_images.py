#!/usr/bin/env python3
"""
Upload post images and apply them to Ghost posts.
- hero.png  → feature image
- body-1/2.png → inserted into post content at natural paragraph breaks
Skips posts that already have a feature image.
Skips folders that have no hero.png.
"""

import hmac, hashlib, base64, binascii, json, time, urllib.request, os, re

GHOST_URL = "http://localhost:2370"
API_KEY   = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"
ASSETS_DIR = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/assets/posts"

# ---------------------------------------------------------------------------

def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    header  = base64.urlsafe_b64encode(json.dumps({"alg":"HS256","kid":key_id,"typ":"JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat":iat,"exp":iat+300,"aud":"/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()

def upload_image(path, ref):
    boundary = "----Boundary7MA4YWxkForm"
    filename = os.path.basename(path)
    with open(path, "rb") as f:
        data = f.read()
    body = (
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; '
        f'filename="{filename}"\r\nContent-Type: image/png\r\n\r\n'
    ).encode() + data + (
        f'\r\n--{boundary}\r\nContent-Disposition: form-data; name="ref"'
        f'\r\n\r\n{ref}\r\n--{boundary}--\r\n'
    ).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/images/upload/",
        data=body,
        headers={
            "Authorization": f"Ghost {make_token()}",
            "Accept-Version": "v5.0",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["images"][0]["url"]

def get_post(post_id):
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/posts/{post_id}/?formats=html",
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["posts"][0]

def update_post(post_id, updated_at, feature_image, html):
    payload = json.dumps({"posts": [{
        "feature_image": feature_image,
        "html": html,
        "updated_at": updated_at,
    }]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/posts/{post_id}/?source=html",
        data=payload,
        headers={
            "Authorization": f"Ghost {make_token()}",
            "Accept-Version": "v5.0",
            "Content-Type": "application/json",
        },
        method="PUT",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["posts"][0]

def get_all_posts():
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/posts/?limit=all&fields=id,slug,title,feature_image",
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["posts"]

# ---------------------------------------------------------------------------

def image_block(url, alt=""):
    return (
        f'\n<figure class="kg-card kg-image-card">'
        f'<img src="{url}" class="kg-image" alt="{alt}" loading="lazy">'
        f'</figure>\n'
    )

def insert_body_images(html, urls):
    """Insert images at the 2nd and middle paragraph break."""
    if not urls:
        return html

    matches = list(re.finditer(r'</p>', html))
    n = len(matches)

    if n < 3:
        return html + ''.join(image_block(u) for u in urls)

    # Pick insertion positions (character offsets, ascending)
    positions = []
    if len(urls) >= 1:
        positions.append(matches[min(1, n - 1)].end())        # after 2nd para
    if len(urls) >= 2:
        positions.append(matches[min(n // 2, n - 1)].end())   # after middle para

    # Deduplicate (can happen when post is short)
    seen = set()
    positions = [p for p in positions if not (p in seen or seen.add(p))]

    result, prev = [], 0
    for i, pos in enumerate(positions):
        result.append(html[prev:pos])
        if i < len(urls):
            result.append(image_block(urls[i]))
        prev = pos
    result.append(html[prev:])
    return ''.join(result)

# ---------------------------------------------------------------------------

def match_post(folder_name, posts):
    """Return the best-matching Ghost post for a folder name."""
    folder_words = set(folder_name.split('-'))

    # Exact slug match
    for p in posts:
        if p['slug'] == folder_name:
            return p

    # All folder words are present in the slug
    for p in posts:
        slug_words = set(p['slug'].split('-'))
        if folder_words.issubset(slug_words):
            return p

    # Majority match (≥ 75 %)
    best, best_score = None, 0.0
    for p in posts:
        slug_words = set(p['slug'].split('-'))
        score = len(folder_words & slug_words) / len(folder_words)
        if score > best_score and score >= 0.75:
            best_score, best = score, p
    return best

# ---------------------------------------------------------------------------

def main():
    print("Fetching posts from Ghost…")
    posts = get_all_posts()
    print(f"  {len(posts)} posts loaded\n")

    folders = sorted(
        d for d in os.listdir(ASSETS_DIR)
        if os.path.isdir(os.path.join(ASSETS_DIR, d)) and not d.startswith('.')
    )

    skipped, processed, errors = [], [], []

    for folder in folders:
        folder_path = os.path.join(ASSETS_DIR, folder)
        hero_path   = os.path.join(folder_path, "hero.png")

        # No hero.png — old-convention folder or missing images
        if not os.path.exists(hero_path):
            skipped.append((folder, "no hero.png"))
            print(f"  SKIP  {folder} — no hero.png")
            continue

        # Find matching post
        post = match_post(folder, posts)
        if not post:
            skipped.append((folder, "no matching post"))
            print(f"  SKIP  {folder} — no matching post found")
            continue

        # Already has a feature image → skip
        if post.get("feature_image"):
            skipped.append((folder, "already has feature image"))
            print(f"  SKIP  {folder} → '{post['title']}' — already imaged")
            continue

        print(f"  IMPORT {folder}")
        print(f"         → {post['title']}")

        try:
            # Upload hero
            hero_url = upload_image(hero_path, f"{folder}-hero")
            print(f"         hero  ✓")

            # Upload body images
            body_urls = []
            for name in ("body-1.png", "body-2.png"):
                p = os.path.join(folder_path, name)
                if os.path.exists(p):
                    url = upload_image(p, f"{folder}-{name.replace('.png', '')}")
                    body_urls.append(url)
                    print(f"         {name} ✓")

            # Fetch current post content (fresh updated_at)
            current   = get_post(post["id"])
            base_html = current.get("html") or ""
            new_html  = insert_body_images(base_html, body_urls)

            update_post(post["id"], current["updated_at"], hero_url, new_html)
            print(f"         saved ✓\n")
            processed.append(post['title'])

        except Exception as e:
            print(f"         ERROR: {e}\n")
            errors.append((folder, str(e)))

    # Summary
    print("=" * 50)
    print(f"Processed : {len(processed)}")
    print(f"Skipped   : {len(skipped)}")
    print(f"Errors    : {len(errors)}")
    if errors:
        print("\nErrors:")
        for folder, err in errors:
            print(f"  {folder}: {err}")

if __name__ == "__main__":
    main()
