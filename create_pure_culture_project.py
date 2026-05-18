#!/usr/bin/env python3

import hmac, hashlib, base64, binascii, json, time, subprocess, urllib.request

GHOST_URL = "http://localhost:2370"
API_KEY   = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"
DB        = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/website/content/data/ghost-local.db"

PURE_CULTURE_TAG_ID = "6a070df3fb28743db65d6195"

PURE_CULTURE_POST_IDS = [
    "6a070df3fb28743db65d6189",  # Food Systems as Adaptive Infrastructure
    "6a070df3fb28743db65d6193",  # Distributed Tissue Cultivation Systems
    "6a070df3fb28743db65d619e",  # Structural Inefficiencies
    "6a070df3fb28743db65d61a5",  # Behavioral Adaptation Patterns
    "6a070df3fb28743db65d61ac",  # The End of Industrial Slaughter
    "6a070df3fb28743db65d61b2",  # Pure Culture Product Reveal
    "6a070df3fb28743db65d61b7",  # Industrial Slaughter Is Not Tradition
    "6a070df3fb28743db65d61bd",  # Cycle Notes
    "6a070df3fb28743db65d61c2",  # Open Letter to Young Farmers
    "6a070df3fb28743db65d61c8",  # First Taste Series
    "6a070df3fb28743db65d61ce",  # Growing Forward
    "6a070df3fb28743db65d61d4",  # Outrage as Cultural Distribution Mechanism
]

def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    header  = base64.urlsafe_b64encode(json.dumps({"alg":"HS256","kid":key_id,"typ":"JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat":iat,"exp":iat+300,"aud":"/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()

def create_page(title, slug, html, excerpt, custom_template=None):
    payload_data = {
        "title": title, "slug": slug, "html": html,
        "custom_excerpt": excerpt, "status": "published",
    }
    if custom_template:
        payload_data["custom_template"] = custom_template
    payload = json.dumps({"pages": [payload_data]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0",
                 "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["pages"][0]

def tag_posts_sqlite():
    now = time.strftime("%Y-%m-%d %H:%M:%S.000+00:00", time.gmtime())
    import crypto_helper
    lines = []
    for i, post_id in enumerate(PURE_CULTURE_POST_IDS):
        # Check if tag already applied
        result = subprocess.run(
            ["sqlite3", DB, f"SELECT COUNT(*) FROM posts_tags WHERE post_id='{post_id}' AND tag_id='{PURE_CULTURE_TAG_ID}';"],
            capture_output=True, text=True
        )
        if result.stdout.strip() == "0":
            import secrets
            row_id = secrets.token_hex(12)
            lines.append(f"INSERT INTO posts_tags (id, post_id, tag_id, sort_order) VALUES ('{row_id}', '{post_id}', '{PURE_CULTURE_TAG_ID}', 99);")
    return lines

def tag_posts():
    import secrets
    now = time.strftime("%Y-%m-%d %H:%M:%S.000+00:00", time.gmtime())
    inserts = []
    for post_id in PURE_CULTURE_POST_IDS:
        result = subprocess.run(
            ["sqlite3", DB, f"SELECT COUNT(*) FROM posts_tags WHERE post_id='{post_id}' AND tag_id='{PURE_CULTURE_TAG_ID}';"],
            capture_output=True, text=True
        )
        if result.stdout.strip() == "0":
            row_id = secrets.token_hex(12)
            inserts.append(f"INSERT INTO posts_tags (id, post_id, tag_id, sort_order) VALUES ('{row_id}', '{post_id}', '{PURE_CULTURE_TAG_ID}', 99);")
    if inserts:
        sql = "BEGIN;\n" + "\n".join(inserts) + "\nCOMMIT;"
        import tempfile, os
        with tempfile.NamedTemporaryFile(mode='w', suffix='.sql', delete=False) as f:
            f.write(sql)
            tmp = f.name
        subprocess.run(["sqlite3", DB], stdin=open(tmp), check=True)
        os.unlink(tmp)
        print(f"  Tagged {len(inserts)} posts with Pure Culture.")
    else:
        print("  All posts already tagged.")

SUMMARY_HTML = """<!--kg-card-begin: html-->
<div class="pc-hero-text">
    <p class="pc-hero-label">Active Project</p>
    <h1 class="pc-hero-title">Pure Culture</h1>
    <p class="pc-hero-desc">Distributed biological protein production as a response to global food system fragility. Replacing centralised animal agriculture with networks of farm-scale cultivation — and ultimately, the household kitchen.</p>
</div>

<div class="pc-pillars">
    <div class="pc-pillar">
        <div class="pc-pillar-num">01</div>
        <div class="pc-pillar-title">The Case for Transition</div>
        <p class="pc-pillar-desc">Industrial animal agriculture is fragile, land-intensive, and optimised for a set of constraints that no longer hold. Transition to biological protein production is not a preference — it is an infrastructural necessity.</p>
    </div>
    <div class="pc-pillar">
        <div class="pc-pillar-num">02</div>
        <div class="pc-pillar-title">Why Adoption Is Slow</div>
        <p class="pc-pillar-desc">The technical barriers are largely solved. The obstacles are institutional and cultural: incumbent capital, regulatory frameworks built around slaughter, and a consumer relationship to food that resists argument.</p>
    </div>
    <div class="pc-pillar">
        <div class="pc-pillar-num">03</div>
        <div class="pc-pillar-title">The Farmer Partnership Model</div>
        <p class="pc-pillar-desc">Rather than competing with the incumbent system, Pure Culture converts it. Farmers repurpose existing infrastructure for biological manufacturing. They retain their land and livelihood. We gain distributed production at scale.</p>
    </div>
</div>

<div class="pc-summary">
    <div class="pc-summary-section">
        <div class="pc-summary-heading">The Fragility Problem</div>
        <div class="pc-summary-body">
            <p>Global protein demand is projected to increase by approximately 70% by 2050. Conventional animal agriculture currently occupies 80% of agricultural land while supplying 20% of global caloric intake. That asymmetry is a fragility problem: a system this resource-intensive, with this many single points of failure, is not a stable long-term architecture.</p>
            <p>Disease events routinely remove millions of animals from production in weeks. Climate events disrupt feed grain supply chains with increasing frequency. Water scarcity is constraining production in regions that historically supported high livestock density. The system is not broken. It is operating exactly as designed — which is the problem. It was designed for a set of environmental and economic conditions that are no longer reliable.</p>
        </div>
    </div>

    <div class="pc-summary-section">
        <div class="pc-summary-heading">Why It Hasn't Happened Faster</div>
        <div class="pc-summary-body">
            <p>The technical barriers to cultured meat production have been progressively reduced for two decades. Growth media costs have fallen by orders of magnitude. Bioreactor technologies are advancing. Regulatory frameworks are emerging in major markets. The technical barriers are not what is limiting adoption.</p>
            <p>The primary barriers are institutional. The incumbent protein supply chain represents a multi-trillion dollar capital stock — in land, in slaughter infrastructure, in processing facilities, in cold chain logistics. Incumbent operators have strong economic incentives against transition, and regulatory frameworks were designed around their operations. The secondary barriers are cultural: food is one of the most emotionally and historically embedded domains of human behaviour. Technical reassurance does not address the consumer's relationship to the concept of biological manufacturing.</p>
        </div>
    </div>

    <div class="pc-summary-section">
        <div class="pc-summary-heading">Our Approach</div>
        <div class="pc-summary-body">
            <p>Pure Culture does not attempt to replace the incumbent system through direct competition. It converts it. Agricultural infrastructure — barns, cold storage, water systems, land — is highly compatible with biological manufacturing. We provide the biological systems: starter cultures, growth media formulations, farm-scale bioreactor units, quality assurance protocols. The farmer provides the infrastructure they already own. The economic model is a production partnership.</p>
            <p>This approach addresses the institutional barrier directly: we are not asking farmers to abandon their livelihoods. We are offering a different use of infrastructure they have already invested in. It also addresses the cultural barrier indirectly: cultured meat produced by farms carries a different cultural provenance than product from an urban technology facility.</p>
        </div>
    </div>

    <div class="pc-summary-section">
        <div class="pc-summary-heading">The Consumer Endpoint</div>
        <div class="pc-summary-body">
            <p>The terminal architecture of Pure Culture is not farm-to-retail. It is farm-to-retail-to-household. We are developing a consumer cultivation unit — a kitchen appliance that maintains a small-scale biological culture from which the household produces protein on a regular cycle. The unit receives starter culture by subscription. It requires no specialist knowledge to operate.</p>
            <p>This is not a near-term product. It requires consumer familiarity with cultured protein — which the farm distribution network builds — and a cost reduction in bioreactor technology that scaling of farm production drives. The household unit is the endpoint of a decade-long infrastructure development. The farms are building the cultural and economic conditions that make it viable.</p>
        </div>
    </div>
</div>

<div class="pc-paper-cta">
    <div class="pc-paper-cta-text">
        <h3>Full Research Paper</h3>
        <p>Pure Culture: Distributed Biological Protein Production as a Response to Global Food System Fragility</p>
    </div>
    <a href="/pure-culture-paper/" class="pc-paper-cta-btn">Read Paper →</a>
</div>

<div class="pc-posts">
    <div class="pc-posts-heading">Research &amp; Commentary</div>
    <div class="pc-post-list">
        <a href="/food-systems-as-adaptive-infrastructure/" class="pc-post-item">
            <div class="pc-post-author">Dr. Kenji Watanabe</div>
            <div class="pc-post-title">Food Systems as Adaptive Infrastructure</div>
        </a>
        <a href="/the-end-of-industrial-slaughter/" class="pc-post-item">
            <div class="pc-post-author">Naomi Vale</div>
            <div class="pc-post-title">The End of Industrial Slaughter</div>
        </a>
        <a href="/distributed-tissue-cultivation-systems-for-scalable-nutritional-production/" class="pc-post-item">
            <div class="pc-post-author">Dr. Samuel Ivić</div>
            <div class="pc-post-title">Distributed Tissue Cultivation Systems for Scalable Nutritional Production</div>
        </a>
        <a href="/the-structural-inefficiencies-of-centralized-protein-logistics/" class="pc-post-item">
            <div class="pc-post-author">Elena Markovic</div>
            <div class="pc-post-title">The Structural Inefficiencies of Centralized Protein Logistics</div>
        </a>
        <a href="/behavioral-adaptation-patterns-in-first-time-cultured-protein-consumers/" class="pc-post-item">
            <div class="pc-post-author">Dr. Maya Chen</div>
            <div class="pc-post-title">Behavioral Adaptation Patterns in First-Time Cultured Protein Consumers</div>
        </a>
        <a href="/an-open-letter-to-young-farmers/" class="pc-post-item">
            <div class="pc-post-author">Elena Markovic &amp; Naomi Vale</div>
            <div class="pc-post-title">An Open Letter to Young Farmers</div>
        </a>
        <a href="/cycle-notes-pure-culture-operations/" class="pc-post-item">
            <div class="pc-post-author">Yuki Tanaka</div>
            <div class="pc-post-title">Cycle Notes: Pure Culture Operations</div>
        </a>
        <a href="/growing-forward/" class="pc-post-item">
            <div class="pc-post-author">Mammalian Biotech Media Unit</div>
            <div class="pc-post-title">Growing Forward</div>
        </a>
        <a href="/outrage-as-a-cultural-distribution-mechanism/" class="pc-post-item">
            <div class="pc-post-author">Naomi Vale</div>
            <div class="pc-post-title">Outrage as a Cultural Distribution Mechanism</div>
        </a>
        <a href="/pure-culture-product-reveal/" class="pc-post-item">
            <div class="pc-post-author">Naomi Vale</div>
            <div class="pc-post-title">Pure Culture: Initial Product Reveal</div>
        </a>
        <a href="/industrial-slaughter-is-not-tradition/" class="pc-post-item">
            <div class="pc-post-author">Naomi Vale</div>
            <div class="pc-post-title">Industrial Slaughter Is Not Tradition</div>
        </a>
        <a href="/first-taste-series/" class="pc-post-item">
            <div class="pc-post-author">Pure Culture Events Team</div>
            <div class="pc-post-title">First Taste Series</div>
        </a>
    </div>
</div>
<!--kg-card-end: html-->"""

PAPER_HTML = """<!--kg-card-begin: html-->
<div class="paper-abstract">
    <strong>Abstract</strong>
    Industrial animal agriculture is among the most resource-intensive and environmentally consequential systems humans operate. It is also among the most culturally embedded. This paper argues that the transition to distributed biological protein production is not a cultural preference but an infrastructural necessity, and that the primary barriers to adoption are not technical but institutional and cultural. We describe Mammalian Biotech's approach to accelerating this transition: a distributed production model that recruits existing agricultural operators as production partners, converting farm infrastructure to biological manufacturing at scale, and a consumer distribution strategy that concludes with household-level cultivation capability.
</div>
<!--kg-card-end: html-->

<h2>1. The Case for Transition</h2>

<h3>1.1 Protein demand and production fragility</h3>

<p>Global protein demand is projected to increase by approximately 70% by 2050, driven primarily by population growth and rising protein consumption in developing economies. Conventional animal agriculture currently accounts for approximately 80% of global agricultural land use while producing approximately 20% of global caloric supply. This asymmetry has been characterised variously as an efficiency problem, an environmental problem, and an ethical problem. It is most usefully characterised as a fragility problem.</p>

<p>Industrial animal agriculture is a concentrated, geographically distributed, supply-chain-dependent system with multiple single points of failure. Disease events — avian influenza, African swine fever, foot and mouth disease — routinely remove millions of animals from production within weeks. Climate events disrupt feed grain supply chains with increasing frequency. Water scarcity constrains production in regions that historically supported high livestock density. These are not marginal risks. They are recurring, predictable disruptions to a system that has no structural redundancy.</p>

<p>A system that converts approximately 10 calories of grain into 1 calorie of protein while occupying 80% of agricultural land and remaining vulnerable to recurring biological and climatic disruption is not a stable long-term protein supply architecture. It is an optimisation for one set of constraints — cheap land, cheap grain, cheap water — that no longer holds reliably across the regions on which global protein supply depends.</p>

<h3>1.2 The environmental calculus</h3>

<p>The environmental argument for cultured meat is well-established and will not be repeated at length here. Land use reduction of up to 99% versus conventional beef production. Water use reduction of approximately 82–96%. Greenhouse gas reduction of 78–96% versus conventional production. Energy requirements are higher than some conventional protein sources and lower than others, with significant improvement expected as production scales and energy grids decarbonise.</p>

<p>We note, however, that the environmental argument has not historically been the primary driver of consumer adoption in analogous transitions. Solar and wind energy were not adopted primarily because of environmental arguments; they were adopted when the economics became compelling. The same dynamic will govern cultured meat adoption. Environmental benefit is a supporting rationale for regulatory prioritisation and institutional investment. It is not, for most consumers, a sufficient demand driver in isolation.</p>

<p>Our strategy does not rely on environmental argument as a primary demand driver. We treat it as a condition for regulatory support and institutional investment, not as a consumer proposition.</p>

<h2>2. Why Adoption Has Been Slow</h2>

<h3>2.1 The technical barriers are not the constraint</h3>

<p>The technical barriers to cultured meat production have been progressively reduced since the first in vitro meat demonstrations in the early 2000s. Growth media costs have fallen by several orders of magnitude. Scaffold and bioreactor technologies have advanced significantly. Regulatory frameworks are emerging, if unevenly, across major markets. The cell biology of tissue cultivation is not a solved problem — there are real remaining technical challenges, particularly in scaffold vascularisation and flavour profile development — but the general direction of technical progress is clear and the trajectory is favourable.</p>

<p>The technical barriers are not what is limiting adoption at scale.</p>

<h3>2.2 Institutional barriers</h3>

<p>The primary barriers are institutional. The incumbent protein supply chain represents a multi-trillion dollar capital stock: in land, in slaughter and processing infrastructure, in cold chain logistics, in the regulatory frameworks built around these systems. The economic incentives of incumbent operators are strongly aligned against transition. Regulatory approval processes were designed around the incumbent system and require significant adaptation for novel production methods. Financial instruments for food category development at the required scale are underdeveloped.</p>

<p>These barriers are real but tractable. They respond to economic pressure, to demonstrated scale, and to regulatory engagement. They are the barriers that distributed production — through converting incumbent operators rather than replacing them — is designed to address.</p>

<h3>2.3 Cultural barriers</h3>

<p>The secondary barriers are cultural. Food is one of the most emotionally and historically embedded domains of human behaviour. Cultured meat has, since its initial public demonstrations, been positioned as a technological novelty in a way that invites both fascination and resistance. The cultural framing of food as natural, traditional, and emotionally significant is deeply embedded and cannot be addressed by technical argument alone. Demonstrating that a product is safe and nutritionally equivalent to conventional meat does not resolve the consumer's relationship to the concept of its production.</p>

<p>The cultural barriers require a cultural response. Technical reassurance is a necessary but insufficient condition. Normalisation — the process by which unfamiliar things become unremarkable — is the mechanism, and it operates through repeated exposure across trusted channels, through the association of the product with desirable rather than anxious cultural contexts, and through the gradual attrition of alternative framings. This is not a fast process, but it is a reliable one. Every significant food transition has followed this pattern.</p>

<p>Cultural discomfort is a leading indicator of adoption, not a barrier to it. We treat it accordingly.</p>

<h2>3. The Mammalian Biotech Approach</h2>

<h3>3.1 Why distributed production</h3>

<p>Centralised cultured meat production — large-scale bioreactor facilities producing product for national distribution networks — replicates the structural fragility of the incumbent system while adding new dependencies: specialised facility construction, complex bioreactor maintenance, regulatory approval for each production site, cold chain logistics.</p>

<p>Centralised production is also the wrong architecture for cultural normalisation. A single large facility producing cultured meat at industrial scale is a laboratory. It is not an agricultural system. It does not have the cultural legitimacy of the food systems it is replacing, and it does not create the distributed operator relationships that drive retail adoption.</p>

<p>The right architecture is distributed. Many facilities, many operators, many points of cultural contact.</p>

<h3>3.2 The farmer partnership model</h3>

<p>Agricultural infrastructure — barns, climate-controlled storage, water management systems, land — is highly compatible with biological manufacturing. The capital investments that farmers have made in their operations over decades are not obsolete in a distributed biological production model. They are, with appropriate modification, the production infrastructure.</p>

<p>The Pure Culture farmer partnership model recruits agricultural operators as distributed production partners. We provide the biological systems: starter cultures, growth media formulations, bioreactor units calibrated for farm-scale operation, quality assurance protocols, and ongoing technical support. The farmer provides the infrastructure: the building, the utilities, the operational management, and the regulatory relationship with land and production certification authorities they already maintain.</p>

<p>The economic model is a production partnership: the farmer earns per unit of product meeting specification. The risk profile of conversion is substantially lower than exit from conventional agriculture followed by retraining and re-entry. In many cases, biological manufacturing can operate alongside existing agricultural activities during a transition period, reducing the capital and income risk of conversion further.</p>

<h3>3.3 Why farmers are the right partners</h3>

<p>The farmer partnership model addresses the institutional barrier to transition in a way that direct competition with the incumbent system does not. We are not asking farmers to abandon their livelihoods. We are offering a different use of infrastructure they already own. This changes the political economy of the transition: farmers become advocates for the new system rather than opponents of it.</p>

<p>It also addresses the cultural barrier indirectly. Cultured meat produced by farms — by operators with generational agricultural credentials — arrives with a different cultural provenance than cultured meat produced in an urban technology facility. This is not a marketing position. It is a genuine difference in the production story, and it matters to consumers who are navigating an unfamiliar product category.</p>

<p>The farmer partnership model does not require farmers to understand or endorse the science of tissue cultivation. It requires them to operate biological manufacturing equipment reliably and to maintain quality standards. These are skills that overlap significantly with existing agricultural practice.</p>

<h3>3.4 Scaling through distribution</h3>

<p>The distributed model scales differently from centralised production. Centralised production scales through facility construction — capital-intensive, slow, dependent on planning approval and regulatory clearance for each new site. Distributed production scales through operator recruitment — operationally intensive, but faster and geographically flexible.</p>

<p>Each new farm partner adds production capacity without adding regulatory surface area: the production protocol is approved once; individual farms operate under the same protocol with regular compliance auditing. The network effect of distributed production also improves resilience: no single operator failure interrupts supply at scale, and geographic distribution reduces exposure to regional climate or disease events.</p>

<h2>4. The Consumer Endpoint</h2>

<h3>4.1 Farm to retail to household</h3>

<p>The terminal architecture of the Pure Culture distribution model is not farm-to-retail. It is farm-to-retail-to-household.</p>

<p>We are developing a consumer cultivation unit: a kitchen appliance that maintains a small-scale biological culture from which the household can produce protein on demand. The unit receives starter culture by subscription, maintaining the quality and variety pipeline that farm production has established. It operates within the temperature, humidity, and cycling parameters required for reliable culture viability. It produces a specified yield of cultured protein on a regular cycle with no specialist knowledge required from the operator.</p>

<h3>4.2 Why the household unit is not premature</h3>

<p>The household unit is not a near-term product. Its viability depends on two conditions that farm-scale distribution is actively building: consumer familiarity with cultured protein as a food category, and sufficient reduction in bioreactor technology costs to make household-scale units economically accessible.</p>

<p>The first condition — familiarity — is built through the normalisation arc that farm distribution and the Pure Culture cultural strategy are designed to drive. Consumers who have eaten cultured protein from retail channels for several years are psychologically prepared for household cultivation in a way that today's consumer is not. The product is not novel. The relationship to its production has changed.</p>

<p>The second condition — cost reduction — follows from scale. Bioreactor unit costs have fallen significantly as the cultured meat industry has grown, and this trajectory is expected to continue as manufacturing volumes increase. The household unit is the consumer electronics inflection point at the end of an industrial scaling curve.</p>

<h3>4.3 What the household unit changes</h3>

<p>The household cultivation unit is not simply a more convenient way to access cultured protein. It changes the consumer's relationship to protein production in a way that retail purchase does not.</p>

<p>A household with a cultivation unit is not a consumer of a product. It is an operator of a biological system. The relationship to food production changes from passive consumption to active participation — at a very low level of required engagement, but participation nonetheless. The household knows where its protein comes from not as a label claim but as a direct observable fact.</p>

<p>This is the endpoint that Pure Culture is building toward: not a better supply chain for the incumbent relationship to food, but a fundamentally different one.</p>

<h2>5. Conclusion</h2>

<p>The transition from conventional to cultured protein production is not a question of whether. It is a question of which architecture accelerates it most effectively and distributes its benefits most broadly.</p>

<p>Centralised production optimises for technical demonstration and early regulatory clearance. It does not optimise for resilience, for economic accessibility to incumbent operators, or for the cultural transition that consumer adoption requires.</p>

<p>Distributed production through the farmer partnership model addresses the institutional and cultural barriers directly. It converts the incumbent supply chain from an obstacle to a distribution network. It produces cultural familiarity through operators who already have public trust. It builds the infrastructure for a consumer endpoint that does not currently exist.</p>

<p>The transition will take longer than the most optimistic technical projections suggest. It will take less time than the most pessimistic cultural analyses predict. The rate-limiting factor is not biology. It is institutional and cultural adaptation.</p>

<p>We are building for that rate-limiting factor.</p>"""

def update_projects_page_link():
    token = make_token()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/?filter=slug:projects&formats=html",
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0"},
    )
    with urllib.request.urlopen(req) as resp:
        pages = json.loads(resp.read())["pages"]
    if not pages:
        return
    page = pages[0]
    html = page.get("html", "")
    updated = html.replace('href="/journal/"', 'href="/pure-culture/"')
    if updated == html:
        print("  Projects page link already updated.")
        return
    payload = json.dumps({"pages": [{"html": updated, "updated_at": page["updated_at"]}]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/{page['id']}/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0",
                 "Content-Type": "application/json"},
        method="PUT",
    )
    with urllib.request.urlopen(req) as resp:
        json.loads(resp.read())
    print("  Projects page Pure Culture link updated → /pure-culture/")

def main():
    print("Creating Pure Culture summary page...")
    page = create_page(
        title="Pure Culture",
        slug="pure-culture",
        html=SUMMARY_HTML,
        excerpt="Distributed biological protein production as a response to global food system fragility.",
    )
    print(f"  ✓ {page['url']}")

    print("Creating full research paper page...")
    paper = create_page(
        title="Pure Culture: Distributed Biological Protein Production as a Response to Global Food System Fragility",
        slug="pure-culture-paper",
        html=PAPER_HTML,
        excerpt="Dr. Kenji Watanabe, Dr. Samuel Ivić, Elena Markovic — Mammalian Biotech Research Division",
        custom_template="page-pure-culture-paper",
    )
    print(f"  ✓ {paper['url']}")

    print("Tagging existing Pure Culture posts...")
    tag_posts()

    print("Updating Projects page link...")
    update_projects_page_link()

    print("\nAll done.")

if __name__ == "__main__":
    main()
