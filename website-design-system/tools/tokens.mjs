import { readFileSync, writeFileSync } from "node:fs";

const { base, mobile } = JSON.parse(readFileSync("tokens/tokens.json", "utf8"));
function rule(values) {
  const lines = Object.entries(values).map(
    ([key, value]) => `  --${key}: ${value};`,
  );
  return `.evercare-web {\n${lines.join("\n")}\n}`;
}
const css = `/* Generated from tokens.json. */\n${rule(base)}\n@media (max-width: 639px) {\n${rule(mobile)}\n}\n`;
const path = "tokens/tokens.css";
if (process.argv.includes("--check")) {
  if (readFileSync(path, "utf8") !== css)
    throw Error("Run npm run build to update tokens.css");
} else {
  writeFileSync(path, css);
}
