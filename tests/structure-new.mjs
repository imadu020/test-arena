/* Test Arena — STRUCTURE suite for the 8 Dec 2026 worldwide restructure.
   Pure filesystem checks over the BUILT output (run `python3 build.py` first):
   1. Every expected hub / type / country / mock URL of the new architecture
      exists as a built page and appears in sitemap.xml.
   2. Every internal href in every built page resolves to a real file.
   3. Downloads integrity, both directions: every /downloads/*.pdf linked from
      any page exists on disk, and every PDF on disk is linked from a page
      (no dangling links, no orphan files). PDF CONTENT vs label is verified
      separately against the banks (see MATERIALS.md wave verification).
   4. Every page <title> is unique; sitemap lists exactly the built pages
      (minus 404 and the noindex report page). */
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const ROOT = path.dirname(fileURLToPath(import.meta.url)) + "/..";
let pass = 0, fail = 0;
const failures = [];
function check(cond, label) {
  if (cond) { pass++; } else { fail++; failures.push(label); }
}

function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) {
      if ([".git", "tools", "tests", "node_modules"].includes(e.name)) continue;
      walk(p, out);
    } else if (e.name.endsWith(".html")) out.push(p);
  }
  return out;
}
const htmlFiles = walk(ROOT);
const relOf = f => "/" + path.relative(ROOT, f).split(path.sep).join("/");
const urlOf = f => relOf(f).replace(/index\.html$/, "").replace(/^\//, "/");

// ---- 1. expected architecture -------------------------------------------
const EXPECTED = [
  "/india/", "/worldwide/", "/uk/", "/ucat/",
  "/ucat/verbal-reasoning/", "/ucat/decision-making/", "/ucat/quantitative-reasoning/", "/ucat/situational-judgement/",
  "/act/", "/gre/", "/jee-main/", "/neet/",
  "/usat/e/", "/usat/m/", "/usat/cs/", "/usat/a/", "/usat/gs/", "/usat/com/",
  "/hat/i/", "/hat/ii/", "/hat/iii/", "/hat/iv/", "/hat/general/",
  "/net/engineering/", "/net/applied-sciences/", "/net/business/",
  "/net/architecture/", "/net/natural-sciences/",
  "/sat/reading-writing/", "/sat/math/",
  "/act/english/", "/act/math/", "/act/reading/", "/act/science/",
  "/gre/quantitative/", "/gre/verbal/", "/gre/analytical-writing/",
  "/jee-main/physics/", "/jee-main/chemistry/", "/jee-main/mathematics/",
  "/neet/biology/", "/neet/physics/", "/neet/chemistry/",
];
const NEW_MOCKS = ["usat-medical-mock", "usat-medical-pattern", "usat-cs-mock",
  "hat-ii-mock", "net-business-mock", "net-applied-mock",
  "act-english", "act-math", "act-reading", "act-science",
  "gre-quant", "gre-verbal", "jee-main-mock", "neet-mock",
  "ucat-verbal-reasoning", "ucat-decision-making", "ucat-quantitative-reasoning", "ucat-situational-judgement"];
for (const m of NEW_MOCKS) EXPECTED.push(`/mock/${m}/`);

const builtUrls = new Set(htmlFiles.map(urlOf));
for (const u of EXPECTED) check(builtUrls.has(u), `missing built page: ${u}`);

// sitemap
const sitemap = fs.readFileSync(path.join(ROOT, "sitemap.xml"), "utf8");
const smUrls = new Set([...sitemap.matchAll(/<loc>https:\/\/test-arena-1nz\.pages\.dev(\/[^<]*)<\/loc>/g)].map(m => m[1]));
for (const u of EXPECTED) check(smUrls.has(u), `missing from sitemap: ${u}`);
for (const u of builtUrls) {
  if (u === "/404.html" || u === "/report/") continue;
  check(smUrls.has(u), `built page absent from sitemap: ${u}`);
}
for (const u of smUrls) check(builtUrls.has(u), `sitemap URL has no built page: ${u}`);

// ---- 2 + 3. links & downloads -------------------------------------------
const referencedPdfs = new Set();
for (const f of htmlFiles) {
  const html = fs.readFileSync(f, "utf8");
  for (const m of html.matchAll(/href="([^"]+)"/g)) {
    let href = m[1];
    if (href.startsWith("http") || href.startsWith("mailto:") || href.startsWith("#")) continue;
    if (!href.startsWith("/")) continue;
    href = href.split("#")[0].split("?")[0];
    if (!href) continue;
    if (href.endsWith(".pdf")) referencedPdfs.add(href);
    const target = href.endsWith("/") ? path.join(ROOT, href, "index.html")
      : path.join(ROOT, href);
    check(fs.existsSync(target), `${relOf(f)} -> dead internal link ${href}`);
  }
}
const onDisk = fs.readdirSync(path.join(ROOT, "downloads")).filter(x => x.endsWith(".pdf"));
for (const p of referencedPdfs)
  check(fs.existsSync(path.join(ROOT, p)), `linked PDF missing on disk: ${p}`);
for (const p of onDisk)
  check(referencedPdfs.has("/downloads/" + p), `PDF on disk but never linked: ${p}`);

// ---- 4. unique titles -----------------------------------------------------
const titles = new Map();
for (const f of htmlFiles) {
  const t = (fs.readFileSync(f, "utf8").match(/<title>(.*?)<\/title>/) || [])[1];
  check(!!t, `no <title>: ${relOf(f)}`);
  if (t) {
    check(!titles.has(t), `duplicate title "${t}" on ${relOf(f)} and ${titles.get(t)}`);
    titles.set(t, relOf(f));
  }
}

console.log(`structure-new: ${pass} passed, ${fail} failed`);
for (const f of failures.slice(0, 40)) console.log("  FAIL:", f);
process.exit(fail ? 1 : 0);
