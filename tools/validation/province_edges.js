// Emit shared pixel edges touching the supplied Victoria 3 province colors.
const fs = require('node:fs');
const zlib = require('node:zlib');

const png = fs.readFileSync(process.argv[2]);
const target = new Set(JSON.parse(fs.readFileSync(0, 'utf8')));
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (png[24] !== 8 || png[25] !== 2 || png[28] !== 0) {
    throw new Error('Expected an 8-bit RGB, non-interlaced province map.');
}

const chunks = [];
for (let offset = 8; offset < png.length;) {
    const size = png.readUInt32BE(offset);
    if (png.toString('ascii', offset + 4, offset + 8) === 'IDAT') {
        chunks.push(png.subarray(offset + 8, offset + 8 + size));
    }
    offset += size + 12;
}

const data = zlib.inflateSync(Buffer.concat(chunks));
const stride = width * 3;
const filters = [
    () => 0,
    left => left,
    (_, above) => above,
    (left, above) => (left + above) >> 1,
    (left, above, corner) => {
        const estimate = left + above - corner;
        const dl = Math.abs(estimate - left);
        const da = Math.abs(estimate - above);
        const dc = Math.abs(estimate - corner);
        if (dl <= da && dl <= dc) return left;
        return da <= dc ? above : corner;
    },
];

const colorCount = 2 ** 24;
const edges = new Set();
function addEdge(a, b) {
    if (a === b || (!target.has(a) && !target.has(b))) return;
    edges.add(Math.min(a, b) * colorCount + Math.max(a, b));
}

let previous = new Uint8Array(stride);
let current = new Uint8Array(stride);
let previousPixels = new Uint32Array(width);
let pixels = new Uint32Array(width);
for (let y = 0; y < height; y++) {
    const offset = y * (stride + 1);
    const filter = filters[data[offset]];
    for (let x = 0; x < stride; x++) {
        const left = x >= 3 ? current[x - 3] : 0;
        const corner = x >= 3 ? previous[x - 3] : 0;
        current[x] = data[offset + x + 1] + filter(left, previous[x], corner);
    }
    for (let x = 0; x < width; x++) {
        const byte = x * 3;
        pixels[x] = (current[byte] << 16) | (current[byte + 1] << 8) | current[byte + 2];
        if (x > 0) addEdge(pixels[x], pixels[x - 1]);
        if (y > 0) addEdge(pixels[x], previousPixels[x]);
    }
    [current, previous] = [previous, current];
    [pixels, previousPixels] = [previousPixels, pixels];
}
const pairs = [...edges].map(edge => [Math.floor(edge / colorCount), edge % colorCount]);
process.stdout.write(JSON.stringify(pairs));

