
import fs from "node:fs";
import { spawnSync } from "node:child_process";

const lessons = JSON.parse(fs.readFileSync("./lessons.json", "utf8"));
const key = process.argv[2] ?? "1";
const cmd = lessons[key];

if (!cmd) {
  console.error("Unknown lesson:", key);
  process.exit(1);
}

const r = spawnSync(cmd, { shell: true, stdio: "inherit" });
process.exit(r.status ?? 1);

