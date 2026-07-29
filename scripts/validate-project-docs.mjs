#!/usr/bin/env node
/**
 * Validate beginner project docs against project-docs-beginner requirements.
 * Usage: node scripts/validate-project-docs.mjs [projects/NN-name ...]
 * Exit 0 if all required sections pass; warnings (no mermaid) do not fail.
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const projectsRoot = path.join(root, "projects");

function listProjects(extraArgs) {
  if (extraArgs.length > 0) {
    return extraArgs.map((p) =>
      path.isAbsolute(p) ? p : path.join(root, p.replace(/\\/g, "/")),
    );
  }
  return fs
    .readdirSync(projectsRoot, { withFileTypes: true })
    .filter((d) => d.isDirectory() && /^\d{2}-/.test(d.name))
    .map((d) => path.join(projectsRoot, d.name))
    .sort();
}

function hasHeading(md, title) {
  // Exact H2 title (Signal flow, Configuration, Why these pins).
  const re = new RegExp(`^##\\s+${title}\\s*$`, "mi");
  return re.test(md);
}

function hasPinMapHeading(md) {
  // Template uses "## Pin map"; allow a short suffix (e.g. mode notes).
  return /^##\s+Pin map\b/mi.test(md);
}

function sectionBody(md, titlePattern) {
  const re = new RegExp(
    `^##\\s+${titlePattern}\\s*$([\\s\\S]*?)(?=^##\\s+|\\Z)`,
    "mi",
  );
  const m = md.match(re);
  return m ? m[1] : "";
}

function pinMapBody(md) {
  const re = /^##\s+Pin map\b[^\n]*$([\s\S]*?)(?=^##\s+|\Z)/mi;
  const m = md.match(re);
  return m ? m[1] : "";
}

function validateProject(dir) {
  const name = path.basename(dir);
  const errors = [];
  const warnings = [];

  const overviewPath = path.join(dir, "docs", "overview.md");
  const hardwarePath = path.join(dir, "docs", "hardware.md");
  const wiringPath = path.join(dir, "docs", "wiring.md");
  const readmePath = path.join(dir, "README.md");

  for (const [label, p] of [
    ["overview", overviewPath],
    ["hardware", hardwarePath],
    ["wiring", wiringPath],
  ]) {
    if (!fs.existsSync(p)) {
      errors.push(`missing docs/${label}.md`);
    }
  }

  if (errors.length) {
    return { name, errors, warnings };
  }

  const overview = fs.readFileSync(overviewPath, "utf8");
  const hardware = fs.readFileSync(hardwarePath, "utf8");
  const wiring = fs.readFileSync(wiringPath, "utf8");

  if (!hasHeading(overview, "Signal flow")) {
    errors.push("overview.md: missing ## Signal flow");
  } else {
    const body = sectionBody(overview, "Signal flow");
    if (!/```mermaid\b/i.test(body)) {
      warnings.push(
        "overview.md: Signal flow has no ```mermaid block (recommended)",
      );
    }
  }

  if (!hasHeading(overview, "Configuration")) {
    errors.push("overview.md: missing ## Configuration");
  }

  if (!hasHeading(hardware, "Why these pins")) {
    errors.push("hardware.md: missing ## Why these pins");
  }

  if (!hasPinMapHeading(wiring)) {
    errors.push("wiring.md: missing ## Pin map (heading may include a short suffix)");
  } else {
    const pinBody = pinMapBody(wiring);
    if (!/\|/.test(pinBody)) {
      errors.push("wiring.md: ## Pin map has no table");
    }
  }

  if (fs.existsSync(readmePath)) {
    const readme = fs.readFileSync(readmePath, "utf8");
    if (!/docs\/overview\.md/i.test(readme)) {
      warnings.push("README.md: no link to docs/overview.md");
    }
  } else {
    warnings.push("missing README.md");
  }

  return { name, errors, warnings };
}

const args = process.argv.slice(2);
const projects = listProjects(args);

if (projects.length === 0) {
  console.error("No projects found under projects/");
  process.exit(1);
}

let fail = 0;
let warnCount = 0;

for (const dir of projects) {
  if (!fs.existsSync(dir)) {
    console.error(`FAIL  ${dir} (not found)`);
    fail += 1;
    continue;
  }
  const { name, errors, warnings } = validateProject(dir);
  if (errors.length === 0 && warnings.length === 0) {
    console.log(`OK    ${name}`);
    continue;
  }
  if (errors.length) {
    fail += 1;
    console.log(`FAIL  ${name}`);
    for (const e of errors) console.log(`  error: ${e}`);
  } else {
    console.log(`WARN  ${name}`);
  }
  for (const w of warnings) {
    warnCount += 1;
    console.log(`  warn: ${w}`);
  }
}

console.log("");
console.log(
  `Checked ${projects.length} project(s): ${fail} failed, ${warnCount} warning(s).`,
);
process.exit(fail > 0 ? 1 : 0);
