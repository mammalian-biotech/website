#!/usr/bin/env python3

import hmac, hashlib, base64, binascii, json, time, urllib.request, os

GHOST_URL = "http://localhost:2370"
API_KEY   = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"
IMG_DIR   = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/assets/pages/projects"

def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    header  = base64.urlsafe_b64encode(json.dumps({"alg":"HS256","kid":key_id,"typ":"JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat":iat,"exp":iat+300,"aud":"/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()

def upload_image(path, ref):
    token    = make_token()
    boundary = "----Boundary7MA4YWxkForm"
    filename = os.path.basename(path)
    with open(path, "rb") as f:
        data = f.read()
    body = (
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{filename}\"\r\nContent-Type: image/png\r\n\r\n"
    ).encode() + data + (
        f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"ref\"\r\n\r\n{ref}\r\n--{boundary}--\r\n"
    ).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/images/upload/",
        data=body,
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0",
                 "Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["images"][0]["url"]

def get_page(slug):
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/?filter=slug:{slug}&formats=html",
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0"},
    )
    with urllib.request.urlopen(req) as resp:
        pages = json.loads(resp.read())["pages"]
    return pages[0] if pages else None

def update_page(page_id, updated_at, feature_image, html):
    payload = json.dumps({"pages": [{
        "feature_image": feature_image,
        "html": html,
        "updated_at": updated_at,
    }]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/{page_id}/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0",
                 "Content-Type": "application/json"},
        method="PUT",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["pages"][0]

def img_block(url, alt=""):
    return f'<div class="project-entry-image"><img src="{url}" alt="{alt}"></div>'

def main():
    print("Uploading images...")
    urls = {}
    files = {
        "hero":    "hero.png",
        "culture": "culture.png",
        "form":    "form.png",
        "marrow":  "marrow.png",
        "gradient":"gradient.png",
        "station": "station.png",
        "host":    "host.png",
    }
    for key, filename in files.items():
        path = f"{IMG_DIR}/{filename}"
        url  = upload_image(path, f"projects-{key}")
        urls[key] = url
        print(f"  {key}: {url}")

    print("\nFetching projects page...")
    page = get_page("projects")
    if not page:
        print("Projects page not found.")
        return

    html = f"""<!--kg-card-begin: html-->
<div class="projects-intro">
    <p>Mammalian Biotech operates across several concurrent research domains. The following represents current publicly acknowledged work. Additional programmes are active.</p>
</div>

<div class="project-list">

    <div class="project-entry">
        {img_block(urls['culture'], 'Pure Culture')}
        <div class="project-entry-header">
            <span class="project-entry-name">Pure Culture</span>
            <span class="project-entry-status">Active</span>
        </div>
        <p class="project-entry-desc">Distributed biological protein production initiative. Pure Culture replaces centralised animal agriculture with distributed cultivation networks, converting existing agricultural infrastructure to biological manufacturing at scale. The consumer endpoint is a household cultivation unit currently in pre-release field evaluation.</p>
        <a href="/journal/" class="project-entry-link">Read research →</a>
    </div>

    <div class="project-entry">
        {img_block(urls['form'], 'Form')}
        <div class="project-entry-header">
            <span class="project-entry-name">Form</span>
            <span class="project-entry-status">Active</span>
        </div>
        <p class="project-entry-desc">Directed growth of woody perennial organisms into finished structural objects via targeted sequence modification. Form encodes the required geometry into the organism's developmental programme before growth begins. The organism grows into the finished object. No milling. No joinery. No extraction.</p>
        <a href="/tag/form/" class="project-entry-link">Read research →</a>
    </div>

    <div class="project-entry">
        {img_block(urls['marrow'], 'Marrow')}
        <div class="project-entry-header">
            <span class="project-entry-name">Marrow</span>
            <span class="project-entry-status">Research Phase</span>
        </div>
        <p class="project-entry-desc">Investigation into the long-term encoding and retrieval of complex behavioural and experiential data in non-neural biological tissue matrices. Early observations suggest persistence rates significantly exceeding those of conventional biological memory systems. Applications remain under evaluation.</p>
    </div>

    <div class="project-entry">
        {img_block(urls['gradient'], 'Gradient')}
        <div class="project-entry-header">
            <span class="project-entry-name">Gradient</span>
            <span class="project-entry-status">Longitudinal Study</span>
        </div>
        <p class="project-entry-desc">A multi-year study tracking cognitive and perceptual adaptation in human subjects operating under incrementally modified environmental and sensory conditions. Participants demonstrate measurable recalibration across extended observation windows. The lower threshold of perceptible change has not yet been established.</p>
    </div>

    <div class="project-entry">
        {img_block(urls['station'], 'Station')}
        <div class="project-entry-header">
            <span class="project-entry-name">Station</span>
            <span class="project-entry-status">Preliminary</span>
        </div>
        <p class="project-entry-desc">Development of distributed biological processing nodes designed for integration with built environments. Station investigates the conditions under which biological systems can be embedded in physical infrastructure to perform localised sensing, response, and coordination functions. Early prototypes are operational.</p>
    </div>

    <div class="project-entry">
        {img_block(urls['host'], 'Host')}
        <div class="project-entry-header">
            <span class="project-entry-name">Host</span>
            <span class="project-entry-status project-entry-status--restricted">Restricted</span>
        </div>
        <p class="project-entry-desc">Research into stable biological coexistence between modified and unmodified tissue systems within a single organism. Host addresses the immunological, cognitive, and behavioural conditions under which introduced biological systems achieve functional integration without rejection. Further details are not publicly available.</p>
    </div>

</div>
<!--kg-card-end: html-->"""

    print("\nUpdating projects page...")
    result = update_page(page["id"], page["updated_at"], urls["hero"], html)
    print(f"Done. Feature image: {result['feature_image']}")
    print(f"Page URL: http://localhost:2370/projects/")

if __name__ == "__main__":
    main()
