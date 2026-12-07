// Minimal MCP stdio client for premiere-pro-mcp.
// Usage: node ppro.mjs list [filter]
//        node ppro.mjs call <tool> '<json args>' [<tool> '<json>' ...]
import { spawn } from 'node:child_process';

const SERVER = 'C:\\Users\\Admin\\AppData\\Roaming\\npm\\premiere-pro-mcp.cmd';
const proc = spawn(SERVER, [], { shell: true, stdio: ['pipe', 'pipe', 'pipe'] });
let buf = '', id = 0; const pending = new Map();
proc.stdout.on('data', d => {
  buf += d.toString('utf8'); let i;
  while ((i = buf.indexOf('\n')) >= 0) {
    const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
    if (!line) continue;
    let msg; try { msg = JSON.parse(line); } catch { continue; }
    if (msg.id != null && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
  }
});
proc.stderr.on('data', () => {});
const rpc = (method, params) => new Promise(res => { const m = { jsonrpc: '2.0', id: ++id, method, params }; pending.set(m.id, res); proc.stdin.write(JSON.stringify(m) + '\n'); });
const note = (method, params) => proc.stdin.write(JSON.stringify({ jsonrpc: '2.0', method, params }) + '\n');

const [, , cmd, ...rest] = process.argv;
const timer = setTimeout(() => { console.error('timeout'); process.exit(2); }, 600000);
await rpc('initialize', { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 'ppro-cli', version: '1' } });
note('notifications/initialized', {});
if (cmd === 'list') {
  const all = []; let cursor;
  do { const r = await rpc('tools/list', cursor ? { cursor } : {}); all.push(...r.result.tools); cursor = r.result.nextCursor; } while (cursor);
  const f = (rest[0] || '').toLowerCase();
  for (const t of all) if (!f || t.name.includes(f) || (t.description || '').toLowerCase().includes(f))
    console.log(t.name + ' :: ' + (t.description || '').slice(0, 160) + (rest[1] === 'schema' ? '\n  ' + JSON.stringify(t.inputSchema) : ''));
  console.log('total', all.length);
} else if (cmd === 'call') {
  for (let k = 0; k < rest.length; k += 2) {
    const r = await rpc('tools/call', { name: rest[k], arguments: JSON.parse(rest[k + 1] || '{}') });
    const out = r.error ? JSON.stringify(r.error) : (r.result.content || []).map(c => c.text ?? JSON.stringify(c)).join('\n');
    console.log('### ' + rest[k] + (r.result?.isError ? ' [ERROR]' : '') + '\n' + out);
  }
}
clearTimeout(timer); proc.stdin.end(); proc.kill(); process.exit(0);
