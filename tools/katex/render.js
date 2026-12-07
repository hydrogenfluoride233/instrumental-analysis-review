// stdin: JSON [{tex, display}] -> stdout: JSON [html]
const katex = require('katex');
let buf = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', d => buf += d);
process.stdin.on('end', () => {
  const items = JSON.parse(buf);
  const out = items.map(({tex, display}) => {
    try {
      return katex.renderToString(tex, {displayMode: display, throwOnError: true, strict: 'ignore'});
    } catch (e) {
      return `<span style="color:#c00">[公式错误: ${e.message.replace(/</g, '&lt;')}]</span>`;
    }
  });
  process.stdout.write(JSON.stringify(out));
});
