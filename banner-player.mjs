import fs from 'node:fs';
import os from 'node:os';
import tty from 'node:tty';
import create, { meta } from './banner-art/pieces/bosphorus-mosque-skyline.js';

const [parentPid, projectsDir] = process.argv.slice(2);
const terminalFd = fs.openSync('/dev/tty', 'w');
const terminal = new tty.WriteStream(terminalFd);
const [columns, lines] = terminal.getWindowSize();
if (columns < 48 || lines < 18) process.exit(1);

const height = Math.min(18, Math.floor(lines / 2));
const width = Math.min(columns - 1, Math.round(height * meta.cols / meta.rows * 2));
const promptRow = height + 3;
const esc = '\x1b';
const at = (row) => `${esc}[${row};1H`;
const write = (data) => fs.writeSync(terminalFd, data);
const draw = create();
const ink = Object.fromEntries(Object.entries(meta.palette).map(([key, color]) => {
    const rgb = color.slice(1).match(/../g).map((part) => parseInt(part, 16));
    return [key, `${esc}[38;2;${rgb.join(';')}m`];
}));

function footer() {
    const stats = [];
    try {
        const profile = fs.readlinkSync(`${os.homedir()}/.config/dotfiles/ssh/active.conf`);
        if (profile === 'home.conf' || profile === 'work.conf') stats.push(profile.slice(0, -5));
    } catch {}
    stats.push(os.release().toLowerCase().includes('wsl') ? 'Ubuntu / WSL' : 'Ubuntu');
    const gib = (bytes) => `${(bytes / 2 ** 30).toFixed(1)} GiB`;
    try {
        const memory = fs.readFileSync('/proc/meminfo', 'utf8').match(/^MemAvailable:\s+(\d+)/m);
        if (memory) stats.push(`${gib(Number(memory[1]) * 1024)} RAM available`);
    } catch {}
    try {
        const disk = fs.statfsSync(fs.existsSync(projectsDir) ? projectsDir : os.homedir());
        stats.push(`${gib(disk.bavail * disk.bsize)} disk free`);
    } catch {}
    while (stats.join('  |  ').length >= columns && stats.length > 1) stats.pop();
    return stats.join('  |  ');
}

function paint(seconds) {
    const frame = draw(seconds);
    const text = frame.text.split('\n');
    const colors = frame.color.split('\n');
    let output = `${esc}7`;
    for (let row = 0; row < height; row++) {
        const y = Math.floor(row * meta.rows / height);
        let previous;
        output += at(row + 1);
        for (let column = 0; column < width; column++) {
            const x = Math.floor(column * meta.cols / width);
            const color = colors[y][x];
            if (color !== previous) output += ink[color] ?? `${esc}[39m`;
            output += text[y][x];
            previous = color;
        }
        output += `${esc}[0m${esc}[K`;
    }
    write(`${output}${esc}8`);
}

function finish() {
    try {
        // Reset the scroll region and restore the prompt cursor before exiting.
        write(`${esc}7${esc}[r${esc}8`);
    } catch {}
    process.exit(0);
}

for (const signal of ['SIGTERM', 'SIGINT', 'SIGHUP', 'SIGWINCH']) process.on(signal, finish);
write(`${esc}[2J${at(height + 1)}${footer()}${esc}[${promptRow};${lines}r${at(promptRow)}`);
paint(0);
fs.writeSync(1, 'ready\n');

const started = performance.now();
setInterval(() => {
    try {
        process.kill(Number(parentPid), 0);
        const [currentColumns, currentLines] = terminal.getWindowSize();
        if (columns !== currentColumns || lines !== currentLines) finish();
        paint((performance.now() - started) / 1000);
    } catch {
        finish();
    }
}, 100);
