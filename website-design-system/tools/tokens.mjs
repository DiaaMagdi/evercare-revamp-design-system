import { readFileSync, writeFileSync } from "node:fs";

const { base, mobile, arabicLanding } = JSON.parse(readFileSync("tokens/tokens.json", "utf8"));
function rule(values, scope = ".evercare-web") {
  const lines = Object.entries(values).map(
    ([key, value]) => `  --${key}: ${value};`,
  );
  return `${scope} {\n${lines.join("\n")}\n}`;
}
const landingRule = values => rule(values, ".evercare-web.lp-page");
const css = `/* Generated from tokens.json. */\n${rule(base)}\n@media (max-width: 639px) {\n${rule(mobile)}\n}\n${landingRule(arabicLanding.base)}\n@media (min-width: 640px) {\n${landingRule(arabicLanding.tablet)}\n}\n@media (min-width: 1024px) {\n${landingRule(arabicLanding.desktop)}\n}\n`;
const path = "tokens/tokens.css";
if (process.argv.includes("--check")) {
  if (readFileSync(path, "utf8") !== css)
    throw Error("Run npm run build to update tokens.css");
} else {
  writeFileSync(path, css);
}
