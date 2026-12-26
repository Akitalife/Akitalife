#!/usr/bin/env node
// Pure offline analysis. Node 18+. No API calls or dependencies.
import fs from "node:fs";
import crypto from "node:crypto";
import { analyze } from "./analysis-core.mjs";
const folder = new URL(".", import.meta.url);
const panel = JSON.parse(fs.readFileSync(new URL("question-panel.json",folder),"utf8"));
const [,,manifestPath,obsPath,outputPath]=process.argv;
if(!manifestPath||!obsPath||!outputPath){console.error("Usage: node analyze.mjs settings.json observations.json output.json");process.exit(2);}
const input = [manifestPath,obsPath].map(p=>fs.readFileSync(p,"utf8"));
const result=analyze(panel,JSON.parse(input[1]),JSON.parse(input[0]));
result.input_sha256=Object.fromEntries([manifestPath,obsPath].map((p,i)=>[p,crypto.createHash("sha256").update(input[i]).digest("hex")]));
result.panel_sha256=crypto.createHash("sha256").update(fs.readFileSync(new URL("question-panel.json",folder))).digest("hex");
fs.writeFileSync(outputPath,JSON.stringify(result,null,2)+"\n",{flag:"wx"});
console.log(JSON.stringify({planned:result.planned,completed:result.completed,matched_pairs:result.pairs.length}));
