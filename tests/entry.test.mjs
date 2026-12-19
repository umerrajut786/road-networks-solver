import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
const root = fileURLToPath(new URL('..', import.meta.url));
function run(input) {
  const inputDir = mkdtempSync(join(tmpdir(), 'in-'));
  const outputDir = mkdtempSync(join(tmpdir(), 'out-'));
  writeFileSync(join(inputDir, 'case.in'), input);
  const r = spawnSync('python3', ['-P', '-s', join(root, 'main.py')], {
    env: { ...process.env, MAKEFUN_INPUT_DIR: inputDir, MAKEFUN_OUTPUT_DIR: outputDir },
    encoding: 'utf8',
  });
  assert.equal(r.status, 0, r.stderr);
  return readFileSync(join(outputDir, 'case.out'), 'utf8');
}
test('brief example: two hubs, one-way roads', () => {
  assert.equal(run('1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n'), '5 11\n');
});
test('edge cases: isolated hub, zero roads, unreachable nodes', () => {
  assert.equal(run('3\n1 0 1\n0\n4 2 1\n0\n0 1 0\n1 2 5\n2 1 1\n0\n0 1 3\n'), '1 0\n3 5\n2 3\n');
});
test('parallel roads and self-loops take the cheapest twin', () => {
  assert.equal(run('1\n3 5 1\n0\n0 0 0\n0 1 9\n0 1 2\n1 2 7\n0 2 20\n'), '3 11\n');
});
