#!/usr/bin/env node

const crypto = require('crypto');
const { execSync } = require('child_process');
const bcrypt = require('/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/website/versions/6.38.0/node_modules/.pnpm/bcryptjs@3.0.3/node_modules/bcryptjs/');

const DB = '/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/website/content/data/ghost-local.db';
const AUTHOR_ROLE_ID = '6a07040229af8b1b5359366b';
const TREVOR_ID = '6a07040229af8b1b53593668';
const NOW = new Date().toISOString().replace('T', ' ').replace('Z', '+00:00');

function newId() {
  return crypto.randomBytes(12).toString('hex');
}

function sql(query) {
  const escaped = query.replace(/'/g, "'").replace(/\n/g, ' ');
  try {
    const result = execSync(`sqlite3 "${DB}" "${escaped}"`, { encoding: 'utf8' });
    return result.trim();
  } catch (e) {
    console.error('SQL error:', e.message);
    process.exit(1);
  }
}

function sqlMulti(script) {
  const tmp = `/tmp/ghost_setup_${Date.now()}.sql`;
  require('fs').writeFileSync(tmp, script);
  try {
    const result = execSync(`sqlite3 "${DB}" < "${tmp}"`, { encoding: 'utf8' });
    return result.trim();
  } catch (e) {
    console.error('SQL error:', e.stderr || e.message);
    process.exit(1);
  }
}

async function main() {
  const password = await new Promise((res, rej) => {
    bcrypt.hash('MammalianBiotech2026!', 10, (err, hash) => err ? rej(err) : res(hash));
  });

  console.log('Password hash:', password);

  const employees = [
    {
      id: newId(),
      name: 'Dr. Kenji Watanabe',
      slug: 'kenji-watanabe',
      email: 'kenji@mammalian.bio',
      bio: 'CEO, Mammalian Biotech. Computational neuroscience background. Writes on food systems, distributed infrastructure, and the long arc of biological adaptation.',
    },
    {
      id: newId(),
      name: 'Elena Markovic',
      slug: 'elena-markovic',
      email: 'elena@mammalian.bio',
      bio: 'CFO, Mammalian Biotech. Tracks adoption curves, risk asymmetry, and the economics of protein transition.',
    },
    {
      id: newId(),
      name: 'Dr. Samuel Ivić',
      slug: 'samuel-ivic',
      email: 'samuel@mammalian.bio',
      bio: 'Chief Science Officer, Mammalian Biotech. Clinical and procedural voice on tissue cultivation, bioreactor systems, and preliminary observations from the lab.',
    },
    {
      id: newId(),
      name: 'Dr. Maya Chen',
      slug: 'maya-chen',
      email: 'maya@mammalian.bio',
      bio: 'Senior Researcher, Mammalian Biotech. Writes on consumer behavior, cultural adaptation, and patterns observed across the transition to cultured protein.',
    },
    {
      id: newId(),
      name: 'Alex Rios',
      slug: 'alex-rios',
      email: 'alex@mammalian.bio',
      bio: 'Systems Engineer, Mammalian Biotech. Distributed production infrastructure and operational logistics.',
    },
    {
      id: newId(),
      name: 'Yuki Tanaka',
      slug: 'yuki-tanaka',
      email: 'yuki@mammalian.bio',
      bio: 'Lab Technician, Mammalian Biotech. Operational notes from the cultivation floor.',
    },
    {
      id: newId(),
      name: 'Naomi Vale',
      slug: 'naomi-vale',
      email: 'naomi@mammalian.bio',
      bio: 'CMO, Mammalian Biotech. Visibility changes adoption curves. Writes on culture, provocation, and the mechanics of normalization.',
    },
  ];

  // Map slug → id for post reassignment
  const bySlug = {};
  employees.forEach(e => { bySlug[e.slug] = e.id; });

  // Post → author slug mapping
  const postAuthors = {
    '6a070df3fb28743db65d6189': 'kenji-watanabe',      // Food Systems as Adaptive Infrastructure
    '6a070df3fb28743db65d6193': 'samuel-ivic',         // Distributed Tissue Cultivation Systems
    '6a070df3fb28743db65d619e': 'elena-markovic',      // Structural Inefficiencies of Centralized Protein Logistics
    '6a070df3fb28743db65d61a5': 'maya-chen',           // Behavioral Adaptation Patterns
    '6a070df3fb28743db65d61ac': 'naomi-vale',          // The End of Industrial Slaughter
    '6a070df3fb28743db65d61b2': 'naomi-vale',          // Pure Culture: Initial Product Reveal
    '6a070df3fb28743db65d61b7': 'naomi-vale',          // Industrial Slaughter Is Not Tradition
    '6a070df3fb28743db65d61bd': 'yuki-tanaka',         // Cycle Notes: Pure Culture Operations
    '6a070df3fb28743db65d61c2': 'elena-markovic',      // An Open Letter to Young Farmers
    '6a070df3fb28743db65d61c8': 'naomi-vale',          // First Taste Series
    '6a070df3fb28743db65d61ce': 'kenji-watanabe',      // Growing Forward
    '6a070df3fb28743db65d61d4': 'naomi-vale',          // Outrage as a Cultural Distribution Mechanism
  };

  const lines = ['BEGIN;'];

  // Insert users
  for (const e of employees) {
    const bio = e.bio.replace(/'/g, "''");
    const name = e.name.replace(/'/g, "''");
    lines.push(`INSERT INTO users (id, name, slug, password, email, bio, status, visibility, created_at, updated_at) VALUES ('${e.id}', '${name}', '${e.slug}', '${password}', '${e.email}', '${bio}', 'active', 'public', '${NOW}', '${NOW}');`);
  }

  // Assign Author role to each
  for (const e of employees) {
    const ruId = newId();
    lines.push(`INSERT INTO roles_users (id, role_id, user_id) VALUES ('${ruId}', '${AUTHOR_ROLE_ID}', '${e.id}');`);
  }

  // Reassign post authorship
  for (const [postId, authorSlug] of Object.entries(postAuthors)) {
    const authorId = bySlug[authorSlug];
    const newPaId = newId();
    lines.push(`DELETE FROM posts_authors WHERE post_id = '${postId}';`);
    lines.push(`INSERT INTO posts_authors (id, post_id, author_id, sort_order) VALUES ('${newPaId}', '${postId}', '${authorId}', 0);`);
  }

  lines.push('COMMIT;');

  const script = lines.join('\n');
  console.log('\nRunning SQL...');
  sqlMulti(script);

  console.log('\nUsers created:');
  employees.forEach(e => console.log(`  ${e.name} (${e.slug}) → ${e.id}`));

  console.log('\nPost authorship:');
  for (const [postId, slug] of Object.entries(postAuthors)) {
    console.log(`  ${postId} → ${slug} (${bySlug[slug]})`);
  }

  console.log('\nDone. Restart Ghost to apply changes.');
}

main().catch(err => { console.error(err); process.exit(1); });
