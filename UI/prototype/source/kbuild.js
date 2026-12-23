// run in a copy of this folder: tests K1.html, writes project/K*.dc.html and pictures shot1.png ... next to itself (not k1: Windows would overwrite K1.html)
const fs = require('fs'), a = require('assert'), { execFileSync } = require('child_process');
const t = fs.readFileSync('K1.html', 'utf8'), font = t.match(/<link rel="stylesheet"[^>]*>/)[0], style = t.match(/<style>[\s\S]*?<\/style>/)[0];
const BOARDS = [['K2', 'KNTRL, light', 'theme="light"'], ['K3', 'KNTRL, peeking', 'peek="1"'], ['K4', 'KNTRL, mode selection', 'screen="modes"'], ['K5', 'KNTRL, configuration', 'screen="config" chosen="5"'], ['K6', 'KNTRL, focus', 'screen="focus"'], ['K7', 'KNTRL, Discord call', 'call="1"'], ['K8', 'KNTRL, light control', 'light="1"']];
fs.mkdirSync('project', { recursive: true });
fs.writeFileSync('project/K1.dc.html', t);
for (const [f, title, p] of BOARDS) fs.writeFileSync(`project/${f}.dc.html`, `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>${title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
${font}
${style}
</helmet>
<div style="width: 1400px; height: 640px; overflow: hidden">
<dc-import name="K1" ${p} hint-size="1400px,640px"></dc-import>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1400,"height":640}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
`);
const js = t.split("}}'>")[1].split('</script>')[0];
const { C, FUNCS, MAP } = new Function('class DCLogic{constructor(p){this.props=p}setState(f){Object.assign(this.state,typeof f=="function"?f(this.state):f)}}\n' + js + '\nreturn {C:Component,FUNCS,MAP}')();

// ---------- logic ----------
let timers = [];
global.setTimeout = (f) => { timers.push(f); return timers.length; }; global.clearTimeout = () => { timers = []; };
const fire = () => { const f = timers; timers = []; f.forEach((x) => x()); };
let c = new C({}); const v = () => c.renderVals(), now = (x) => { c.last = 0; return x; };
const turn = (n, up = true) => now(v().knobs[n]).turn({ deltaY: up ? -1 : 1 });
// startpage: knobs turn the on-screen knobs, the blue one the volume
turn(0); a.equal(c.state.knob[0], 43); turn(2, false); a.equal(c.state.knob[2], 52); v().knobs[2].push(); a.equal(c.state.screen, 'start');
// "Mode" label: Mode Selection, cursor on the current mode; blue knob moves, push picks
v().openModes(); a.equal(v().words[v().words.findIndex((w) => w.on)].name, 'Home'); turn(2); a.equal(v().words.find((w) => w.on).name, 'Video'); v().knobs[2].push(); a.equal(c.state.mode, 'Video'); a.equal(c.state.screen, 'start');
// tap a word picks; tap "Mode" leaves without change
v().openModes(); v().words[0].down(); v().words[0].up(); v().words[0].pick(); a.equal(c.state.mode, 'CAD'); a.equal(c.state.screen, 'start');
v().openModes(); v().closeModes(); a.equal(c.state.mode, 'CAD');
// hold a word: its configuration; the click after the hold must not pick
v().openModes(); v().words[3].down(); fire(); a.equal(c.state.screen, 'config'); a.equal(c.state.cfgMode, 'Code'); a.equal(c.state.mode, 'CAD');
a.ok(v().noChoice); turn(2); a.equal(c.state.lc, 0, 'blue knob does nothing without a choice');
// real key chooses; blue knob scrolls; push assigns and clears the choice
v().keys[4].press(); a.deepEqual(c.state.chosen, { kind: 'keys', n: 4 }); a.equal(FUNCS[c.state.lc], 'Search'); turn(2); v().knobs[2].push();
a.equal(c.state.map.Code.keys[4], FUNCS[FUNCS.indexOf('Search') + 1]); a.equal(c.state.chosen, null);
// push with nothing chosen selects the blue knob itself; tapping a row assigns
v().knobs[2].push(); a.deepEqual(c.state.chosen, { kind: 'knobs', n: 2 }); const top = v().rows[0].label; v().rows[0].pick(); a.equal(c.state.map.Code.knobs[2], top); a.equal(c.state.chosen, null);
// knob 1 turned chooses knob 1; tabs switch the configured mode, not the active one
turn(0); a.deepEqual(c.state.chosen, { kind: 'knobs', n: 0 }); v().tabs[3].pick(); a.equal(c.state.cfgMode, 'Home'); a.equal(c.state.mode, 'CAD'); a.equal(c.state.chosen, null);
v().done(); a.equal(c.state.screen, 'start');
// the list never leaves its ends
v().openModes(); v().words[1].down(); fire(); v().keys[0].press(); for (let k = 0; k < 200; k++) turn(2, false); a.equal(c.state.lc, 0); a.equal(v().rows[0].label, 'None'); for (let k = 0; k < 200; k++) turn(2); a.equal(c.state.lc, FUNCS.length - 1); a.equal(v().rows.length, 5); v().done();
// peek: helper opens it on the startpage only, tap closes
v().helpers[0].press(); a.ok(v().peek); a.equal(v().peekKeys[0].label, MAP.CAD.keys[0]); v().closePeek(); a.ok(!v().peek);
// focus: tap the clock, blue knob sets minutes when stopped, push starts, tap leaves, time left above the clock
v().openFocus(); turn(2); a.equal(c.state.left, 26 * 60); v().knobs[2].push(); a.ok(c.state.run); turn(2); a.equal(c.state.left, 26 * 60, 'no change while running');
v().closeFocus(); a.equal(v().timeLeft, '26 min left');
// countdown to zero: the spine pulses until a tap or a key
c.state.left = 2;
let tick; global.setInterval = (f) => { tick = f; return 1; }; c.componentDidMount(); tick(); tick(); a.equal(c.state.left, 0); a.ok(!c.state.run); a.ok(c.state.alarm); a.equal(v().spine.split(' ')[0], 'kpulse'); a.equal(v().timeLeft, '');
v().screenDown(); a.ok(!c.state.alarm); c.state.alarm = true; v().keys[0].press(); a.ok(!c.state.alarm);
// push at zero restarts with the set time
v().openFocus(); v().knobs[2].push(); a.equal(c.state.left, 26 * 60); a.ok(c.state.run);
// light: tap opens the large control; finger height is the brightness, the bottom is off; a colour turns it on again; tap outside closes
v().closeFocus(); v().openLight(); a.ok(v().lightBig); const pill = { currentTarget: { getBoundingClientRect: () => ({ bottom: 400, height: 300 }) }, pointerId: 1 };
v().slide.down({ ...pill, clientY: 400 - 0.8 * 300 }); a.equal(v().lightFill, 80); v().slide.move({ ...pill, clientY: 450 }); a.equal(v().lightFill, 0); a.equal(v().lightState, 'Off'); v().slide.up(); v().slide.move({ ...pill, clientY: 100 }); a.equal(v().lightFill, 0, 'no change after lifting');
let stopped = false; v().colors[5].pick({ stopPropagation: () => { stopped = true; } }); a.ok(stopped); a.equal(v().lightColor, '#FF9EB5'); a.equal(v().lightFill, 50, 'a colour turns the light on');
v().slide.key({ key: 'ArrowUp', preventDefault() {} }); a.equal(v().lightFill, 60); v().closeLight(); a.ok(!v().lightBig);
// widget follows the call
a.ok(v().monitor && !v().discord); a.deepEqual(v().gauges.map((g) => g.label), ['CPU', 'GPU', 'RAM']); v().helpers[2].press(); a.ok(v().discord && !v().monitor); a.match(v().callTime, /^\d+:\d\d$/); for (let k = 0; k < 12; k++) { tick(); a.equal(v().people.filter((p) => p.ring !== 'none').length, 1); }
// every board's props give a working state
for (const [, , p] of BOARDS) { const props = Object.fromEntries([...p.matchAll(/(\w+)="([^"]*)"/g)].map((m) => [m[1], m[2]])); new C(props).renderVals(); }
a.deepEqual(new C({ screen: 'config', chosen: '5' }).state.chosen, { kind: 'keys', n: 5 });
console.log('logic ok,', FUNCS.length, 'functions');

// ---------- pictures ----------
const get = (v, p) => p.split('.').reduce((x, k) => (x == null ? x : x[k]), v), missing = new Set();
const fill = (s, v) => s.replace(/(disabled|on[A-Z]\w+)="\{\{([\w.]+)\}\}"/g, (m, n, p) => { if (get(v, p) === undefined) missing.add(p); return ''; }).replace(/\{\{([\w.]+)\}\}/g, (m, p) => { const x = get(v, p); if (x === undefined) missing.add(p); return x; });
function ex(s, v) {
  let o = '';
  for (;;) {
    const m = /<sc-(for|if) (?:list|value)="\{\{([\w.]+)\}\}"(?: as="(\w+)")?[^>]*>/.exec(s); if (!m) break;
    o += fill(s.slice(0, m.index), v); const i = m.index + m[0].length, re = new RegExp(`<(/?)sc-${m[1]}[ >]`, 'g'); re.lastIndex = i; let e, d = 1;
    while (d) { e = re.exec(s); d += e[1] ? -1 : 1; }
    const b = s.slice(i, e.index), x = get(v, m[2]); if (x === undefined) missing.add(m[2]);
    o += m[1] === 'for' ? x.map((y) => ex(b, { ...v, [m[3]]: y })).join('') : x ? ex(b, v) : ''; s = s.slice(e.index + m[1].length + 6);
  }
  return o + fill(s, v);
}
const body = t.split('</helmet>')[1].split('</x-dc>')[0], D = process.cwd().replace(/\\/g, '/');
const shots = [{}, ...BOARDS.map(([, , p]) => Object.fromEntries([...p.matchAll(/(\w+)="([^"]*)"/g)].map((m) => [m[1], m[2]]))), { theme: 'light', peek: '1' }, { theme: 'light', screen: 'config', chosen: '5' }, { full: 1 }];
const only = process.argv.slice(2).map(Number); // node kbuild.js 1 7: only these pictures
shots.forEach((p, k) => {
  if (only.length && !only.includes(k + 1)) return;
  const c = new C(p); if (p.full) Object.assign(c.state, { cpu: 100, gpu: 100, ram: 100 }); // widest case of the widget
  fs.writeFileSync('shot' + (k + 1) + '.html', '<!doctype html><meta charset=utf-8>' + font + style + '<style>*{transition:none!important}</style>' + ex(body, c.renderVals()));
  const png = 'shot' + (k + 1) + '.png'; fs.rmSync(png, { force: true }); // an old picture must not pass for a new one
  execFileSync('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', ['--headless', '--hide-scrollbars', '--virtual-time-budget=8000', '--user-data-dir=' + D + '/edge' + process.pid, '--window-size=1400,640', '--screenshot=' + D + '/shot' + (k + 1) + '.png', 'file:///' + D + '/shot' + (k + 1) + '.html'], { stdio: 'ignore' });
  // Edge may return before the picture is written: wait for the end mark of the PNG
  const done = () => fs.existsSync(png) && fs.readFileSync(png).includes('IEND');
  for (let n = 0; n < 100 && !done(); n++) Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 200);
  a.ok(done(), png + ' was not written');
});
console.log('missing', [...missing]);
