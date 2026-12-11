// Graphics layer -> transparent .mov (qtrle), or stills.
//   node render.cjs reel.html out.mov <duration> [fps]
//   node render.cjs reel.html --stills <dir> 0.5,6.9,22.3
const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async () => {
  const [html, out, a3, a4] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + require('path').resolve(html)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  if (out === '--stills') {
    for (const t of a4.split(',')) { await p.evaluate(t => seek(t), +t); await p.screenshot({ path: `${a3}/s${t}.png`, omitBackground: true }); }
    await b.close(); return;
  }
  const dur = +a3, fps = +(a4 || 30);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-',
    '-c:v', 'qtrle', '-pix_fmt', 'argb', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(dur * fps), st = Date.now();
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => seek(t), i / fps);
    const buf = await p.screenshot({ omitBackground: true, type: 'png' });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log(`frame ${i}/${n} ${((Date.now() - st) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  console.log(`done ${n} frames in ${((Date.now() - st) / 1000).toFixed(0)}s`);
})();
