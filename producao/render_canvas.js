// Uso: node producao/render_canvas.js <motion.html> <saida.mp4>   (ou <prefixo> "0.5,3,9" para quadros soltos em PNG)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const [html, out, only] = process.argv.slice(2);
  const FPS = 30;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 400, height: 700 } });
  await page.goto('file://' + path.resolve(html));
  await page.waitForFunction(() => window.pronto === true);
  const dur = await page.evaluate(() => window.DUR);
  if (only) { // quadros soltos para conferência: lista de segundos
    for (const s of only.split(',')) {
      const b64 = await page.evaluate(t => { render(t); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, parseFloat(s));
      require('fs').writeFileSync(`${out}_${s}.png`, Buffer.from(b64, 'base64'));
    }
    await browser.close(); return;
  }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(dur * FPS);
  for (let i = 0; i < n; i++) {
    const b64 = await page.evaluate(t => { render(t); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, i / FPS);
    if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  console.log('ok', n, 'quadros');
})();
