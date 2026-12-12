import { execFileSync } from "node:child_process";
import {
  existsSync,
  mkdtempSync,
  readFileSync,
  rmSync,
} from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { join } from "node:path";
import assert from "node:assert/strict";

const pkg = JSON.parse(readFileSync("package.json", "utf8"));
const app = mkdtempSync(join(tmpdir(), "website-install-"));
try {
  const archive = execFileSync(
    "npm",
    ["pack", "--silent", "--pack-destination", app],
    { encoding: "utf8" },
  ).trim();
  execFileSync("npm", [
    "install",
    "--offline",
    "--ignore-scripts",
    "--no-audit",
    "--no-fund",
    "--prefix",
    app,
    join(app, archive),
  ]);
  const load = createRequire(join(app, "app.cjs"));
  const root = join(app, "node_modules", pkg.name);
  const metadata = load(pkg.name + "/design-system.json");
  const assets = load(pkg.name + "/assets/manifest.json");
  const registry = load(pkg.name + "/docs/components.json");
  assert.equal(load(pkg.name + "/package.json").version, pkg.version);
  assert.equal(typeof load(pkg.name).init, "function");
  for (const entry of ["styles.css", "tokens.css", "tokens.json", "AGENTS.md"])
    load.resolve(pkg.name + "/" + entry);
  for (const [key, file] of Object.entries(metadata)) {
    if (key !== "scope") assert.ok(existsSync(join(root, file)), file);
  }
  for (const asset of assets.files) {
    load.resolve(pkg.name + "/" + asset.path);
    if (asset.notice)
      assert.ok(existsSync(join(root, asset.notice)), asset.notice);
  }
  for (const item of [...registry.controls, ...registry.sections]) {
    const [file, anchor] = item.example.split("#");
    const html = readFileSync(join(root, file), "utf8");
    if (anchor) assert.ok(html.includes(`id="${anchor}"`), item.example);
  }
  console.log(
    "Installed",
    archive,
    "with",
    assets.files.length,
    "assets and all registered examples.",
  );
} finally {
  rmSync(app, { recursive: true, force: true });
}
