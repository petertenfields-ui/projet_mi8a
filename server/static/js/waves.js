// Faire la fonction qui va dessiner
var c = document.getElementById('canvas1');
var $ = c.getContext('2d');
var w = c.width = window.innerWidth;
var h = c.height = window.innerHeight;
let latest = {
    amplitude: 0,
    crest: 0,
    zcr: 0,
    bass: 0,
    mid: 0,
    treble: 0,
    centroid: 0,
    flatness: 0
};
let smooth = {
    bass: 0,
    mid: 0,
    treble: 0,
    amplitude: 0,
    centroid: 0,
    flatness: 0
};
const clamp = (v, min, max) => Math.min(Math.max(v, min), max);

const SAMPLES = 250;
const MIN_ROWS = 7;
const MAX_ROWS = 30;
function tick(t, dt) {
    const smoothFactor = (speed) => (1 - Math.exp(-speed * dt));

    const colorSmoothing = smoothFactor(4);
    const ampSmoothing = smoothFactor(3);

    const flatSmoothing = smoothFactor(3);
    //const speed = t["centroid"] * 0.5 + 0.5;
    const centroidSmoothing = smoothFactor(2);

    smooth.flatness += (t["flatness"] - smooth.flatness) * flatSmoothing;
    smooth.centroid += (t["centroid"] - smooth.centroid) * centroidSmoothing;
    smooth.bass += (t["bass"] - smooth.bass) * colorSmoothing;
    smooth.mid += (t["mid"] - smooth.mid) * colorSmoothing;
    smooth.treble += (t["treble"] - smooth.treble) * colorSmoothing;
    smooth.amplitude += (t["amplitude"] - smooth.amplitude) * ampSmoothing * 2;

};
var draw = function (time) {
    //inputs: amplitude, crest, flatness, zcr, bass, mid, treble, centroid
    const timephase = time * 0.001;
    $.fillStyle = '#08080A'; $.fillRect(0, 0, w, h);

    const impurity = clamp(smooth.flatness, 0, 1);
    const amplitude = clamp(smooth.amplitude, 0, 1);
    const rows = Math.floor(MIN_ROWS + (MAX_ROWS - MIN_ROWS) * impurity); //Nb of rows to draw

    const center = h / 2;
    const spread = h * (0.05 + impurity * 0.2);

    const wave_size = 3 + amplitude * h * 0.075;

    const distortion = impurity * wave_size * 1.5;
    const frequency = 5 + impurity * 9;
    for (let r = 0; r < rows; r++) {
        const normalized = (r / (rows - 1)) * 2 - 1;
        const distribution = normalized;
        const yBase = center + distribution * spread;
        const normalized_centroid = clamp(smooth.centroid / 5000, 0, 1);
        const phase = r * 0.18 + timephase * (0.5 + normalized_centroid); //phase offset for each row
        const amp = wave_size * (0.5 + Math.pow(Math.sin(r * 0.3 + timephase * 0.5), 2) * 0.5);//variation between rows

        //alpha is based on the amplitude of the wave, so that when the wave is more intense, the color is more visible
        const alpha_amp = Math.pow(1 - Math.abs(normalized), 2) * 0.5 + 0.05 + amplitude * 0.5;
        const alpha = Math.pow(1 - Math.abs(normalized), 2) * 0.5 + 0.05;
        $.strokeStyle = `rgba(${Math.round(smooth.bass * 255)},${Math.round(smooth.mid * 255)},${Math.round(smooth.treble * 255)},${alpha_amp})`;
        $.lineWidth = 0.7 + amplitude * 0.5;
        $.beginPath();
        for (let i = 0; i <= SAMPLES; i++) {
            const u = i / SAMPLES, x = u * w;
            let y = Math.sin(u * frequency + phase) * amp;
            y += Math.sin(u * 13 - phase * 1.7) * amp * 0.3;
            //distortion
            y += Math.sin(u * 7 + timephase * 0.5) * distortion * 0.5 + Math.atan(u * 10 - timephase * 0.5) * distortion * 0.2;
            y += Math.sin(u * 3 - timephase * 0.2) * distortion * 0.3 + Math.atan(u * 5 + timephase * 0.3) * distortion * 0.1;

            y *= 1 + amplitude * 0.5;
            const Y = yBase + y;

            i ? $.lineTo(x, Y) : $.moveTo(x, Y);
        }
        $.stroke();
    }



}

window.addEventListener('resize', function () {
    c.width = w = window.innerWidth;
    c.height = h = window.innerHeight;
}, false);
let prev_time = 0;
function animate(time) {
    const dt = prev_time ? (time - prev_time) / 1000 : 0;
    prev_time = time;
    tick(latest, dt);
    draw(time);
    window.requestAnimationFrame(animate);
}
export function run(data) {
    console.log("Inside wave", data);
    latest = data.samples ?? data;
    console.log("updated!");
};
animate();