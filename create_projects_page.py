#!/usr/bin/env python3

import hmac, hashlib, base64, binascii, json, time, subprocess, urllib.request

GHOST_URL = "http://localhost:2370"
API_KEY   = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"
DB        = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/website/content/data/ghost-local.db"

def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    header  = base64.urlsafe_b64encode(json.dumps({"alg":"HS256","kid":key_id,"typ":"JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat":iat,"exp":iat+300,"aud":"/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()

HTML = """<!--kg-card-begin: html-->
<div class="projects-intro">
    <p>Mammalian Biotech operates across several concurrent research domains. The following represents current publicly acknowledged work. Additional programmes are active.</p>
</div>

<div class="project-list">

    <div class="project-entry">
        <div class="project-entry-header">
            <span class="project-entry-name">Pure Culture</span>
            <span class="project-entry-status">Active</span>
        </div>
        <p class="project-entry-desc">Distributed biological protein production initiative. Pure Culture replaces centralised animal agriculture with distributed cultivation networks, converting existing agricultural infrastructure to biological manufacturing at scale. The consumer endpoint is a household cultivation unit currently in pre-release field evaluation.</p>
        <a href="/journal/" class="project-entry-link">Read research →</a>
    </div>

    <div class="project-entry">
        <div class="project-entry-header">
            <span class="project-entry-name">Marrow</span>
            <span class="project-entry-status">Research Phase</span>
        </div>
        <p class="project-entry-desc">Investigation into the long-term encoding and retrieval of complex behavioural and experiential data in non-neural biological tissue matrices. Early observations suggest persistence rates significantly exceeding those of conventional biological memory systems. Applications remain under evaluation.</p>
    </div>

    <div class="project-entry">
        <div class="project-entry-header">
            <span class="project-entry-name">Gradient</span>
            <span class="project-entry-status">Longitudinal Study</span>
        </div>
        <p class="project-entry-desc">A multi-year study tracking cognitive and perceptual adaptation in human subjects operating under incrementally modified environmental and sensory conditions. Participants demonstrate measurable recalibration across extended observation windows. The lower threshold of perceptible change has not yet been established.</p>
    </div>

    <div class="project-entry">
        <div class="project-entry-header">
            <span class="project-entry-name">Station</span>
            <span class="project-entry-status">Preliminary</span>
        </div>
        <p class="project-entry-desc">Development of distributed biological processing nodes designed for integration with built environments. Station investigates the conditions under which biological systems can be embedded in physical infrastructure to perform localised sensing, response, and coordination functions. Early prototypes are operational.</p>
    </div>

    <div class="project-entry">
        <div class="project-entry-header">
            <span class="project-entry-name">Host</span>
            <span class="project-entry-status project-entry-status--restricted">Restricted</span>
        </div>
        <p class="project-entry-desc">Research into stable biological coexistence between modified and unmodified tissue systems within a single organism. Host addresses the immunological, cognitive, and behavioural conditions under which introduced biological systems achieve functional integration without rejection. Further details are not publicly available.</p>
    </div>

</div>
<!--kg-card-end: html-->"""

def main():
    # Create the page
    token   = make_token()
    payload = json.dumps({"pages": [{
        "title":  "Projects",
        "slug":   "projects",
        "html":   HTML,
        "status": "published",
    }]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {token}", "Accept-Version": "v5.0", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        page = json.loads(resp.read())["pages"][0]
    print(f"Page created: {page['url']}")

    # Add Projects to navigation via SQLite
    nav = json.dumps([
        {"label": "Journal",  "url": "http://localhost:2370/"},
        {"label": "Projects", "url": "http://localhost:2370/projects/"},
    ])
    now = time.strftime("%Y-%m-%d %H:%M:%S.000+00:00", time.gmtime())
    subprocess.run([
        "sqlite3", DB,
        f"UPDATE settings SET value='{nav}', updated_at='{now}' WHERE key='navigation';"
    ], check=True)
    print("Navigation updated.")

if __name__ == "__main__":
    main()
