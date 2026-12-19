const fs = require('fs');
const path = require('path');

function minifyCSS(css) {
  return css
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .replace(/\s+/g, ' ')
    .replace(/\s*([{}:;,>+~])\s*/g, '$1')
    .replace(/;}/g, '}')
    .trim();
}

function minifyJS(js) {
  return js
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .replace(/^\s*\/\/.*$/gm, '')
    .replace(/\r?\n/g, '\n')
    .replace(/[ \t]+/g, ' ')
    .replace(/\n+/g, '\n')
    .trim();
}

const afterDir = path.join(__dirname, 'after');
const cssIn = fs.readFileSync(path.join(afterDir, 'styles', 'app.css'), 'utf8');
const cssMin = minifyCSS(cssIn);
fs.writeFileSync(path.join(afterDir, 'styles', 'app.min.css'), cssMin, 'utf8');

const appJsIn = fs.readFileSync(path.join(afterDir, 'scripts', 'app.js'), 'utf8');
fs.writeFileSync(path.join(afterDir, 'scripts', 'app.min.js'), minifyJS(appJsIn), 'utf8');

const newsJsIn = fs.readFileSync(path.join(afterDir, 'scripts', 'newsletter.js'), 'utf8');
fs.writeFileSync(path.join(afterDir, 'scripts', 'newsletter.min.js'), minifyJS(newsJsIn), 'utf8');

console.log('Minified CSS & JS successfully:');
console.log('  app.css -> app.min.css:', cssIn.length, '->', cssMin.length, 'bytes');
console.log('  app.js  -> app.min.js :', appJsIn.length, '->', fs.statSync(path.join(afterDir, 'scripts', 'app.min.js')).size, 'bytes');
console.log('  newsletter.js -> newsletter.min.js:', newsJsIn.length, '->', fs.statSync(path.join(afterDir, 'scripts', 'newsletter.min.js')).size, 'bytes');
