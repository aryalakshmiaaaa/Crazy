import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Heart Catcher & 3-Level Love Maze ♡",
    page_icon="💖",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.0rem;
            padding-bottom: 1rem;
            max-width: 600px;
        }
        div[data-testid="stRadio"] > div {
            justify-content: center;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

mode = st.radio(
    "Choose Your Game Mode",
    ["💖 Heart Catcher", "🧩 3-Level Heart Maze"],
    horizontal=True,
    label_visibility="collapsed",
)

html_heart_catcher = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  * { box-sizing: border-box; user-select: none; -webkit-tap-highlight-color: transparent; }
  body {
    margin: 0;
    padding: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    background: transparent;
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  }
  canvas {
    border-radius: 22px;
    box-shadow: 0 12px 30px rgba(255, 77, 141, 0.22);
    cursor: pointer;
    max-width: 100%;
    height: auto;
  }
</style>
</head>
<body>
<canvas id="gameCanvas" width="520" height="640"></canvas>

<script>
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

const W = canvas.width;
const H = canvas.height;
const TARGET_HEARTS = 25;

const FINAL_MESSAGE = "ur literally my favourite person UGHHHHH why are u so cool 😡😡 my pookie wookie scrunkly little goofball i wanna bite ur facee eyoeioeoe i lobe u so muchhieie";

const BG_COLOR = "#FFF0F5";
const CARD_BG = "#FFFFFF";
const PINK_DARK = "#FF4D8D";
const PINK_SOFT = "#FF85B3";
const PINK_PALE = "#FFC2D9";
const TEXT_COLOR = "#5C162E";
const ACCENT_GOLD = "#FFB703";

let tick = 0;
let score = 0;
let combo = 0;
let lastCatchTick = -999;
let shakeTimer = 0;
let endTick = 0;
let state = "start";
let endTimer = null;

function randRange(min, max) {
  return Math.random() * (max - min) + min;
}
function randInt(min, max) {
  return Math.floor(randRange(min, max + 1));
}
function choice(arr) {
  return arr[Math.floor(Math.random() * arr.length)];
}

function getPhase() {
  if (score < 8) return 1;
  if (score < 17) return 2;
  return 3;
}

function wrapText(text, maxWidth) {
  const words = text.split(" ");
  const lines = [];
  let current = "";
  for (const word of words) {
    const test = current ? current + " " + word : word;
    if (ctx.measureText(test).width <= maxWidth) {
      current = test;
    } else {
      if (current) lines.push(current);
      current = word;
    }
  }
  if (current) lines.push(current);
  return lines;
}

class FloatingHeart {
  constructor() {
    this.reset(true);
  }
  reset(initial = false) {
    this.x = randRange(25, W - 25);
    this.y = initial ? randRange(40, H + 40) : H + 25;
    this.speed = randRange(1.0, 2.2);
    this.size = randRange(12, 20);
    this.color = choice([PINK_SOFT, PINK_PALE, "#FF9EBB", "#FFD6E5"]);
    this.phase = randRange(0, Math.PI * 2);
    this.drift = randRange(0.6, 1.5);
  }
  update() {
    this.y -= this.speed;
    this.x += Math.sin(tick * 0.04 + this.phase) * this.drift * 0.35;
    if (this.y < -30) this.reset(false);
  }
  draw() {
    const pulse = 1.0 + 0.14 * Math.sin(tick * 0.08 + this.phase);
    const sz = Math.max(9, Math.round(this.size * pulse));
    ctx.save();
    ctx.fillStyle = this.color;
    ctx.font = "bold " + sz + "px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("♥", this.x, this.y);
    ctx.restore();
  }
}

class CatchableHeart {
  constructor() {
    this.color = choice(["#FF3377", "#FF5C93", "#E63973"]);
    this.relocate();
  }
  relocate() {
    const phase = getPhase();
    this.age = 0;
    this.radius = phase === 1 ? 26 : phase === 2 ? 22 : 19;
    this.maxAge = phase === 1 ? 115 : phase === 2 ? 85 : 68;
    this.x = randInt(65, W - 65);
    this.y = randInt(160, H - 90);

    const speed = phase === 1 ? 0.6 : phase === 2 ? 2.1 : 3.4;
    const angle = randRange(0, Math.PI * 2);
    this.vx = Math.cos(angle) * speed;
    this.vy = Math.sin(angle) * speed;
  }
  update() {
    this.age += 1;
    this.x += this.vx;
    this.y += this.vy;

    const minX = 55, maxX = W - 55, minY = 150, maxY = H - 65;
    if (this.x < minX) { this.x = minX; this.vx *= -1; }
    if (this.x > maxX) { this.x = maxX; this.vx *= -1; }
    if (this.y < minY) { this.y = minY; this.vy *= -1; }
    if (this.y > maxY) { this.y = maxY; this.vy *= -1; }

    if (this.age >= this.maxAge) {
      combo = 0;
      this.relocate();
    }
  }
  contains(px, py) {
    return Math.hypot(px - this.x, py - this.y) <= this.radius + 14;
  }
  draw() {
    const beat = 1.0 + 0.14 * Math.sin(this.age * 0.22);
    const r = this.radius * beat;
    const fontSz = Math.round(r * 1.35);

    const lifeRatio = Math.max(0, 1 - this.age / this.maxAge);
    ctx.save();
    ctx.strokeStyle = "rgba(255, 77, 141, 0.35)";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(this.x, this.y, r + 9, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * lifeRatio);
    ctx.stroke();

    ctx.fillStyle = "#FFE3EE";
    ctx.beginPath();
    ctx.arc(this.x, this.y, r + 4, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = this.color;
    ctx.font = "bold " + fontSz + "px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("❤", this.x, this.y + 1);
    ctx.restore();
  }
}

class DecoyHeart {
  constructor() {
    this.radius = 20;
    this.relocate();
  }
  relocate() {
    this.age = 0;
    this.maxAge = randInt(95, 135);
    this.x = randInt(65, W - 65);
    this.y = randInt(160, H - 90);
    const angle = randRange(0, Math.PI * 2);
    const spd = randRange(1.8, 3.0);
    this.vx = Math.cos(angle) * spd;
    this.vy = Math.sin(angle) * spd;
  }
  update() {
    this.age += 1;
    this.x += this.vx;
    this.y += this.vy;
    const minX = 55, maxX = W - 55, minY = 150, maxY = H - 65;
    if (this.x < minX) { this.x = minX; this.vx *= -1; }
    if (this.x > maxX) { this.x = maxX; this.vx *= -1; }
    if (this.y < minY) { this.y = minY; this.vy *= -1; }
    if (this.y > maxY) { this.y = maxY; this.vy *= -1; }

    if (this.age >= this.maxAge) {
      this.relocate();
    }
  }
  contains(px, py) {
    return Math.hypot(px - this.x, py - this.y) <= this.radius + 10;
  }
  draw() {
    const wobble = Math.sin(this.age * 0.25) * 0.15;
    ctx.save();
    ctx.translate(this.x, this.y);
    ctx.rotate(wobble);
    ctx.fillStyle = "rgba(120, 90, 110, 0.12)";
    ctx.beginPath();
    ctx.arc(0, 0, this.radius + 3, 0, Math.PI * 2);
    ctx.fill();

    ctx.font = "26px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("💔", 0, 1);
    ctx.restore();
  }
}

class SparkleBurst {
  constructor(x, y, symbols, colors) {
    const syms = symbols || ["✦", "♥", "♡", "✧"];
    const cols = colors || [PINK_DARK, PINK_SOFT, ACCENT_GOLD, "#FF70A6"];
    this.particles = [];
    for (let i = 0; i < 9; i++) {
      const angle = ((Math.PI * 2) / 9) * i + randRange(-0.2, 0.2);
      const speed = randRange(2.2, 5.0);
      this.particles.push({
        x: x,
        y: y,
        vx: Math.cos(angle) * speed,
        vy: Math.sin(angle) * speed,
        sym: choice(syms),
        color: choice(cols),
        size: randInt(13, 19),
      });
    }
    this.life = 26;
  }
  update() {
    this.life -= 1;
    for (const p of this.particles) {
      p.x += p.vx;
      p.y += p.vy;
      p.vx *= 0.94;
      p.vy *= 0.94;
    }
    return this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.max(0, this.life / 26);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    for (const p of this.particles) {
      ctx.fillStyle = p.color;
      ctx.font = "bold " + p.size + "px Helvetica, Arial, sans-serif";
      ctx.fillText(p.sym, p.x, p.y);
    }
    ctx.restore();
  }
}

class FloatingPopText {
  constructor(x, y, text, color) {
    this.x = x;
    this.y = y;
    this.text = text;
    this.color = color;
    this.life = 32;
  }
  update() {
    this.y -= 1.2;
    this.life -= 1;
    return this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.max(0, this.life / 32);
    ctx.fillStyle = this.color;
    ctx.font = "bold 16px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(this.text, this.x, this.y);
    ctx.restore();
  }
}

class FinaleKiss {
  constructor(x, y) {
    this.x = (x !== undefined && x !== null) ? x : randRange(35, W - 35);
    this.y = (y !== undefined && y !== null) ? y : randRange(40, H - 40);
    this.vy = randRange(0.7, 1.7);
    this.phase = randRange(0, Math.PI * 2);
    this.isMwah = Math.random() < 0.34;
    this.sym = choice(["💋", "😘", "💕", "💖", "🥰", "💓"]);
    this.size = randInt(20, 30);
    this.angle = randRange(-0.28, 0.28);
    this.life = 95;
  }
  update() {
    this.y -= this.vy;
    this.x += Math.sin(tick * 0.06 + this.phase) * 0.9;
    this.life -= 1;
    return this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.min(1, this.life / 28);
    ctx.translate(this.x, this.y);
    ctx.rotate(this.angle + Math.sin(tick * 0.08 + this.phase) * 0.08);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    if (this.isMwah) {
      ctx.fillStyle = PINK_DARK;
      ctx.font = "900 " + randInt(16, 21) + "px Helvetica, Arial, sans-serif";
      ctx.fillText("MWAH!", 0, 0);
    } else {
      ctx.font = this.size + "px Helvetica, Arial, sans-serif";
      ctx.fillText(this.sym, 0, 0);
    }
    ctx.restore();
  }
}

const bgHearts = Array.from({ length: 24 }, function() { return new FloatingHeart(); });
let bursts = [];
let popTexts = [];
let finaleKisses = [];
let targetHeart = null;
let decoys = [];

const startBtn = { x1: W / 2 - 95, y1: 395, x2: W / 2 + 95, y2: 443 };
const replayBtn = { x1: W / 2 - 90, y1: 500, x2: W / 2 + 90, y2: 546 };

function drawRoundRect(x, y, w, h, r, fill, stroke, lineWidth) {
  ctx.save();
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
  if (fill) {
    ctx.fillStyle = fill;
    ctx.fill();
  }
  if (stroke) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = lineWidth || 2;
    ctx.stroke();
  }
  ctx.restore();
}

function syncDecoys() {
  const phase = getPhase();
  const desired = phase === 1 ? 0 : phase === 2 ? 1 : 2;
  while (decoys.length < desired) {
    decoys.push(new DecoyHeart());
  }
}

function startGame() {
  if (endTimer) {
    clearTimeout(endTimer);
    endTimer = null;
  }
  state = "playing";
  score = 0;
  combo = 0;
  decoys = [];
  finaleKisses = [];
  targetHeart = new CatchableHeart();
}

function showEndScreen() {
  state = "won";
  endTick = 0;
  targetHeart = null;
  decoys = [];
  for (let i = 0; i < 8; i++) {
    bursts.push(new SparkleBurst(randInt(60, W - 60), randInt(60, H - 60), ["💖", "💋", "😘", "♥"]));
  }
  for (let i = 0; i < 24; i++) {
    finaleKisses.push(new FinaleKiss());
  }
}

function getCanvasPos(evt) {
  const rect = canvas.getBoundingClientRect();
  return {
    x: (evt.clientX - rect.left) * (W / rect.width),
    y: (evt.clientY - rect.top) * (H / rect.height),
  };
}

function inside(pt, box) {
  return pt.x >= box.x1 && pt.x <= box.x2 && pt.y >= box.y1 && pt.y <= box.y2;
}

canvas.addEventListener("pointerdown", function(evt) {
  const pt = getCanvasPos(evt);

  if (state === "start") {
    if (inside(pt, startBtn)) {
      bursts.push(new SparkleBurst(pt.x, pt.y));
      startGame();
    }
  } else if (state === "playing" && targetHeart) {
    if (targetHeart.contains(pt.x, pt.y)) {
      score += 1;
      if (tick - lastCatchTick <= 65) {
        combo += 1;
      } else {
        combo = 1;
      }
      lastCatchTick = tick;

      bursts.push(new SparkleBurst(targetHeart.x, targetHeart.y));
      const label = combo >= 3 ? "+1 ♥ (" + combo + "x streak!)" : "+1 ♥";
      popTexts.push(new FloatingPopText(targetHeart.x, targetHeart.y - 18, label, PINK_DARK));

      if (score >= TARGET_HEARTS) {
        targetHeart = null;
        decoys = [];
        endTimer = setTimeout(showEndScreen, 280);
      } else {
        syncDecoys();
        targetHeart.relocate();
      }
      return;
    }

    for (const d of decoys) {
      if (d.contains(pt.x, pt.y)) {
        score = Math.max(0, score - 1);
        combo = 0;
        shakeTimer = 14;
        bursts.push(new SparkleBurst(d.x, d.y, ["💔", "×", "•"], ["#7A4458", "#A36A80"]));
        popTexts.push(new FloatingPopText(d.x, d.y - 16, "Oops! -1 ♥", "#8A2846"));
        d.relocate();
        break;
      }
    }
  } else if (state === "won") {
    if (inside(pt, replayBtn)) {
      bursts.push(new SparkleBurst(pt.x, pt.y));
      startGame();
    } else {
      bursts.push(new SparkleBurst(pt.x, pt.y, ["💋", "😘", "💖", "♥"]));
      finaleKisses.push(new FinaleKiss(pt.x, pt.y));
      finaleKisses.push(new FinaleKiss(pt.x + randRange(-25, 25), pt.y + randRange(-25, 25)));
    }
  }
});

function drawStartScreen() {
  drawRoundRect(50, 135, W - 100, 340, 22, CARD_BG, PINK_PALE, 3);

  ctx.save();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";

  const beat = 1 + 0.1 * Math.sin(tick * 0.1);
  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold " + Math.round(52 * beat) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("♡", W / 2, 198);

  ctx.fillStyle = TEXT_COLOR;
  ctx.font = "bold 22px Helvetica, Arial, sans-serif";
  ctx.fillText("Catch the Little Hearts", W / 2, 260);

  ctx.fillStyle = "#8A3B56";
  ctx.font = "14px Helvetica, Arial, sans-serif";
  ctx.fillText("Catch " + TARGET_HEARTS + " moving hearts to unlock", W / 2, 302);
  ctx.fillText("your secret love note!", W / 2, 323);

  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 13px Helvetica, Arial, sans-serif";
  ctx.fillText("Watch out for 💔 decoys — they steal a heart!", W / 2, 356);
  ctx.restore();

  drawRoundRect(
    startBtn.x1, startBtn.y1,
    startBtn.x2 - startBtn.x1, startBtn.y2 - startBtn.y1,
    13, PINK_DARK
  );

  ctx.save();
  ctx.fillStyle = "#FFFFFF";
  ctx.font = "bold 15px Helvetica, Arial, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("Start Challenge ♥", W / 2, (startBtn.y1 + startBtn.y2) / 2);
  ctx.restore();
}

function drawPlayingScreen() {
  const phase = getPhase();
  const phaseLabel = phase === 1 ? "Level 1 · Sweet" : phase === 2 ? "Level 2 · Tricky" : "Level 3 · Speedy!";

  drawRoundRect(30, 20, W - 60, 62, 16, CARD_BG, PINK_PALE, 2);

  ctx.save();
  ctx.textBaseline = "middle";
  ctx.fillStyle = TEXT_COLOR;
  ctx.font = "bold 15px Helvetica, Arial, sans-serif";
  ctx.textAlign = "left";
  ctx.fillText("Hearts: " + score + " / " + TARGET_HEARTS, 52, 51);

  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 13px Helvetica, Arial, sans-serif";
  ctx.textAlign = "right";
  ctx.fillText(phaseLabel, W - 52, 51);
  ctx.restore();

  const bx1 = 55, by1 = 95, bw = W - 110, bh = 16;
  drawRoundRect(bx1, by1, bw, bh, 8, "#FFE3EE", PINK_PALE, 1);
  const ratio = Math.min(1, score / TARGET_HEARTS);
  if (ratio > 0) {
    drawRoundRect(bx1, by1, Math.max(12, bw * ratio), bh, 8, PINK_DARK);
  }

  for (const d of decoys) {
    d.draw();
  }
  if (targetHeart) {
    targetHeart.draw();
  }
}

function drawEndScreen() {
  endTick += 1;

  const scatterSpots = [
    [46, 42, "💋", 28, -0.2], [125, 36, "MWAH!", 17, 0.15], [260, 34, "😘", 28, 0.1],
    [395, 38, "MWAH!", 17, -0.18], [474, 46, "💋", 28, 0.22],
    [32, 145, "😘", 26, -0.15], [488, 155, "💋", 26, 0.18],
    [28, 285, "MWAH!", 16, -0.22], [492, 295, "😘", 26, 0.12],
    [32, 435, "💋", 28, 0.16], [488, 445, "MWAH!", 16, 0.2],
    [48, 595, "MWAH!", 18, -0.14], [155, 604, "💋", 30, 0.12], [260, 608, "😘", 30, -0.08],
    [365, 602, "MWAH!", 18, 0.15], [472, 594, "💋", 30, -0.2],
  ];

  ctx.save();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  scatterSpots.forEach(function(spot, idx) {
    const bob = Math.sin(endTick * 0.08 + idx) * 4;
    ctx.save();
    ctx.translate(spot[0], spot[1] + bob);
    ctx.rotate(spot[4]);
    if (spot[2] === "MWAH!") {
      ctx.fillStyle = PINK_DARK;
      ctx.font = "900 " + spot[3] + "px Helvetica, Arial, sans-serif";
    } else {
      ctx.font = spot[3] + "px Helvetica, Arial, sans-serif";
    }
    ctx.fillText(spot[2], 0, 0);
    ctx.restore();
  });
  ctx.restore();

  drawRoundRect(34, 72, W - 68, 488, 24, "rgba(255, 255, 255, 0.95)", PINK_DARK, 3);

  const orbitAngle = endTick * 0.06;
  const orbitRx = 46;
  const orbitRy = 14;
  const cx = W / 2;
  const cy = 142;

  const h1x = cx + Math.cos(orbitAngle) * orbitRx;
  const h1y = cy + Math.sin(orbitAngle) * orbitRy;
  const h2x = cx + Math.cos(orbitAngle + Math.PI) * orbitRx;
  const h2y = cy + Math.sin(orbitAngle + Math.PI) * orbitRy;

  const beat = 1.0 + 0.14 * Math.sin(endTick * 0.13);
  const mainHeartSz = Math.round(50 * beat);

  ctx.save();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";

  ctx.fillStyle = "rgba(255, 133, 179, 0.22)";
  ctx.beginPath();
  ctx.arc(cx, cy, 38 * beat, 0, Math.PI * 2);
  ctx.fill();

  ctx.font = mainHeartSz + "px Helvetica, Arial, sans-serif";
  ctx.fillText("💖", cx, cy);

  ctx.font = "20px Helvetica, Arial, sans-serif";
  ctx.fillText("💋", h1x, h1y);
  ctx.fillText("😘", h2x, h2y);

  drawRoundRect(W / 2 - 108, 190, 216, 26, 13, "#FFE3EE");
  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 11px Helvetica, Arial, sans-serif";
  ctx.fillText("25 / 25 HEARTS · MWAH MWAH!", W / 2, 203);

  const msgFloat = Math.sin(endTick * 0.08) * 3;
  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 17px Helvetica, Arial, sans-serif";
  const lines = wrapText(FINAL_MESSAGE, W - 115);
  const lineHeight = 24;
  const startY = 246 + msgFloat;
  lines.forEach(function(line, idx) {
    ctx.fillText(line, W / 2, startY + idx * lineHeight);
  });

  const afterMsgY = startY + lines.length * lineHeight + 12;
  const kissScale = 1 + 0.14 * Math.sin(endTick * 0.16);
  ctx.font = Math.round(22 * kissScale) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("💋 MWAH! 😘", W / 2, afterMsgY);

  ctx.fillStyle = TEXT_COLOR;
  ctx.font = "12px Helvetica, Arial, sans-serif";
  ctx.fillText("Tap anywhere for extra kisses & MWAH ♡", W / 2, afterMsgY + 30);
  ctx.restore();

  drawRoundRect(
    replayBtn.x1, replayBtn.y1,
    replayBtn.x2 - replayBtn.x1, replayBtn.y2 - replayBtn.y1,
    13, PINK_SOFT
  );

  ctx.save();
  ctx.fillStyle = "#FFFFFF";
  ctx.font = "bold 14px Helvetica, Arial, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("Play Again ♡", W / 2, (replayBtn.y1 + replayBtn.y2) / 2);
  ctx.restore();
}

function loop() {
  tick += 1;

  ctx.save();
  if (shakeTimer > 0) {
    shakeTimer -= 1;
    ctx.translate(randRange(-5, 5), randRange(-5, 5));
  }

  ctx.fillStyle = BG_COLOR;
  ctx.fillRect(0, 0, W, H);

  for (const h of bgHearts) {
    h.update();
    h.draw();
  }

  if (state === "start") {
    drawStartScreen();
  } else if (state === "playing") {
    if (targetHeart) targetHeart.update();
    for (const d of decoys) d.update();
    drawPlayingScreen();
  } else if (state === "won") {
    drawEndScreen();
    if (tick % 12 === 0) {
      finaleKisses.push(new FinaleKiss());
    }
    if (tick % 28 === 0) {
      bursts.push(new SparkleBurst(randInt(50, W - 50), randInt(50, H - 50), ["💖", "💋", "😘", "♥"]));
    }
  }

  finaleKisses = finaleKisses.filter(function(k) {
    const alive = k.update();
    k.draw();
    return alive;
  });

  bursts = bursts.filter(function(b) {
    const alive = b.update();
    b.draw();
    return alive;
  });

  popTexts = popTexts.filter(function(t) {
    const alive = t.update();
    t.draw();
    return alive;
  });

  ctx.restore()
  html_maze_game = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  * { box-sizing: border-box; user-select: none; -webkit-tap-highlight-color: transparent; }
  body {
    margin: 0;
    padding: 0;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background: transparent;
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  }
  canvas {
    border-radius: 22px;
    box-shadow: 0 12px 30px rgba(255, 77, 141, 0.22);
    cursor: pointer;
    max-width: 100%;
    height: auto;
  }
</style>
</head>
<body>
<canvas id="mazeCanvas" width="520" height="660"></canvas>

<script>
const canvas = document.getElementById("mazeCanvas");
const ctx = canvas.getContext("2d");

const W = canvas.width;
const H = canvas.height;

const BG_COLOR = "#FFF0F5";
const CARD_BG = "#FFFFFF";
const WALL_COLOR = "#FF4D8D";
const PATH_COLOR = "#FFF8FB";
const PINK_DARK = "#FF4D8D";
const PINK_SOFT = "#FF85B3";
const PINK_PALE = "#FFC2D9";
const TEXT_COLOR = "#5C162E";

const LEVELS = [
  {
    name: "Easy · Sweet Stroll",
    cols: 9,
    rows: 9,
    bonusHearts: 3,
    hint: "Use Arrow Keys / WASD or tap buttons below",
  },
  {
    name: "Medium · Cozy Twist",
    cols: 13,
    rows: 13,
    bonusHearts: 5,
    hint: "Collect little hearts along the way!",
  },
  {
    name: "Hard · Heartbreaker Labyrinth",
    cols: 17,
    rows: 17,
    bonusHearts: 7,
    hint: "Watch out for tricky dead ends!",
  },
];

const FINAL_KISS_NOTE = "MWAH MWAH MWAH!! U BEAT ALL 3 MAZE LEVELS MY CUTIE PIE 🥺💋😘 sending a million smooches to ur cheeks!!";

let state = "select";
let currentLevelIdx = 0;
let grid = [];
let player = { r: 0, c: 0 };
let goal = { r: 0, c: 0 };
let hearts = [];
let collectedHearts = 0;
let totalHearts = 0;
let moves = 0;
let tick = 0;
let endTick = 0;
let kissParticles = [];
let sparkles = [];

const mazeArea = { x: 34, y: 122, w: W - 68, h: 420 };

const diffButtons = [
  { idx: 0, label: "Easy (9×9)", sub: "Relaxed & cute", x1: 48, y1: 245, x2: W - 48, y2: 305 },
  { idx: 1, label: "Medium (13×13)", sub: "More twists & turns", x1: 48, y1: 320, x2: W - 48, y2: 380 },
  { idx: 2, label: "Hard (17×17)", sub: "Full-blown love labyrinth", x1: 48, y1: 395, x2: W - 48, y2: 455 },
];

const nextLevelBtn = { x1: W / 2 - 105, y1: 410, x2: W / 2 + 105, y2: 458 };
const winReplayBtn = { x1: W / 2 - 105, y1: 525, x2: W / 2 + 105, y2: 571 };

const dpad = {
  up:    { x1: W / 2 - 26, y1: 554, x2: W / 2 + 26, y2: 588, label: "▲" },
  down:  { x1: W / 2 - 26, y1: 616, x2: W / 2 + 26, y2: 650, label: "▼" },
  left:  { x1: W / 2 - 84, y1: 586, x2: W / 2 - 30, y2: 620, label: "◀" },
  right: { x1: W / 2 + 30, y1: 586, x2: W / 2 + 84, y2: 620, label: "▶" },
};

function randRange(min, max) {
  return Math.random() * (max - min) + min;
}
function randInt(min, max) {
  return Math.floor(randRange(min, max + 1));
}
function choice(arr) {
  return arr[Math.floor(Math.random() * arr.length)];
}

function drawRoundRect(x, y, w, h, r, fill, stroke, lineWidth) {
  ctx.save();
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
  if (fill) {
    ctx.fillStyle = fill;
    ctx.fill();
  }
  if (stroke) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = lineWidth || 2;
    ctx.stroke();
  }
  ctx.restore();
}

function wrapText(text, maxWidth) {
  const words = text.split(" ");
  const lines = [];
  let current = "";
  for (const word of words) {
    const test = current ? current + " " + word : word;
    if (ctx.measureText(test).width <= maxWidth) {
      current = test;
    } else {
      if (current) lines.push(current);
      current = word;
    }
  }
  if (current) lines.push(current);
  return lines;
}

class KissBurstItem {
  constructor(x, y) {
    this.x = (x !== undefined && x !== null) ? x : randRange(24, W - 24);
    this.y = (y !== undefined && y !== null) ? y : randRange(24, H - 24);
    this.vy = randRange(0.7, 1.8);
    this.vx = randRange(-0.5, 0.5);
    this.phase = randRange(0, Math.PI * 2);
    this.isMwah = Math.random() < 0.36;
    this.sym = choice(["💋", "😘", "💕", "💖", "🥰", "💓"]);
    this.size = randInt(21, 32);
    this.angle = randRange(-0.32, 0.32);
    this.life = 100;
  }
  update() {
    this.y -= this.vy;
    this.x += this.vx + Math.sin(tick * 0.06 + this.phase) * 0.85;
    this.life -= 1;
    return this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.min(1, this.life / 28);
    ctx.translate(this.x, this.y);
    ctx.rotate(this.angle + Math.sin(tick * 0.09 + this.phase) * 0.08);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    if (this.isMwah) {
      ctx.fillStyle = PINK_DARK;
      ctx.font = "900 " + randInt(16, 22) + "px Helvetica, Arial, sans-serif";
      ctx.fillText("MWAH!", 0, 0);
    } else {
      ctx.font = this.size + "px Helvetica, Arial, sans-serif";
      ctx.fillText(this.sym, 0, 0);
    }
    ctx.restore();
  }
}

class SparkleDot {
  constructor(x, y) {
    this.x = x;
    this.y = y;
    const ang = randRange(0, Math.PI * 2);
    const spd = randRange(1.8, 4.8);
    this.vx = Math.cos(ang) * spd;
    this.vy = Math.sin(ang) * spd;
    this.sym = choice(["💋", "😘", "✦", "♥", "💖"]);
    this.size = randInt(14, 20);
    this.life = 28;
  }
  update() {
    this.x += this.vx;
    this.y += this.vy;
    this.vx *= 0.94;
    this.vy *= 0.94;
    this.life -= 1;
    return this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.max(0, this.life / 28);
    ctx.font = "bold " + this.size + "px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillStyle = PINK_DARK;
    ctx.fillText(this.sym, this.x, this.y);
    ctx.restore();
  }
}

function generateMaze(rows, cols) {
  const cells = [];
  for (let r = 0; r < rows; r++) {
    const row = [];
    for (let c = 0; c < cols; c++) {
      row.push({ r, c, top: true, right: true, bottom: true, left: true, visited: false });
    }
    cells.push(row);
  }

  const stack = [];
  const start = cells[0][0];
  start.visited = true;
  stack.push(start);

  while (stack.length > 0) {
    const curr = stack[stack.length - 1];
    const neighbors = [];

    if (curr.r > 0 && !cells[curr.r - 1][curr.c].visited) {
      neighbors.push({ cell: cells[curr.r - 1][curr.c], dir: "top" });
    }
    if (curr.c < cols - 1 && !cells[curr.r][curr.c + 1].visited) {
      neighbors.push({ cell: cells[curr.r][curr.c + 1], dir: "right" });
    }
    if (curr.r < rows - 1 && !cells[curr.r + 1][curr.c].visited) {
      neighbors.push({ cell: cells[curr.r + 1][curr.c], dir: "bottom" });
    }
    if (curr.c > 0 && !cells[curr.r][curr.c - 1].visited) {
      neighbors.push({ cell: cells[curr.r][curr.c - 1], dir: "left" });
    }

    if (neighbors.length > 0) {
      const pick = choice(neighbors);
      const next = pick.cell;

      if (pick.dir === "top") { curr.top = false; next.bottom = false; }
      else if (pick.dir === "right") { curr.right = false; next.left = false; }
      else if (pick.dir === "bottom") { curr.bottom = false; next.top = false; }
      else if (pick.dir === "left") { curr.left = false; next.right = false; }

      next.visited = true;
      stack.push(next);
    } else {
      stack.pop();
    }
  }

  return cells;
}

function cellCenter(r, c) {
  const cfg = LEVELS[currentLevelIdx];
  const cellW = mazeArea.w / cfg.cols;
  const cellH = mazeArea.h / cfg.rows;
  return {
    x: mazeArea.x + (c + 0.5) * cellW,
    y: mazeArea.y + (r + 0.5) * cellH,
    w: cellW,
    h: cellH,
  };
}

function startLevel(levelIdx) {
  currentLevelIdx = levelIdx;
  const cfg = LEVELS[levelIdx];
  grid = generateMaze(cfg.rows, cfg.cols);
  player = { r: 0, c: 0 };
  goal = { r: cfg.rows - 1, c: cfg.cols - 1 };
  moves = 0;
  collectedHearts = 0;
  hearts = [];

  const candidates = [];
  for (let r = 0; r < cfg.rows; r++) {
    for (let c = 0; c < cfg.cols; c++) {
      if (!((r === 0 && c === 0) || (r === goal.r && c === goal.c))) {
        candidates.push({ r, c });
      }
    }
  }
  for (let i = candidates.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    const tmp = candidates[i];
    candidates[i] = candidates[j];
    candidates[j] = tmp;
  }

  const count = Math.min(cfg.bonusHearts, candidates.length);
  for (let i = 0; i < count; i++) {
    hearts.push({ r: candidates[i].r, c: candidates[i].c, taken: false });
  }
  totalHearts = count;
  state = "playing";
}

function enterWonScreen() {
  state = "won";
  endTick = 0;
  kissParticles = [];
  for (let i = 0; i < 8; i++) {
    sparkles.push(new SparkleDot(randInt(50, W - 50), randInt(50, H - 50)));
  }
  for (let i = 0; i < 28; i++) {
    kissParticles.push(new KissBurstItem());
  }
}

function tryMove(dr, dc) {
  if (state !== "playing") return;
  const cfg = LEVELS[currentLevelIdx];
  const cell = grid[player.r][player.c];

  if (dr === -1 && cell.top) return;
  if (dr === 1 && cell.bottom) return;
  if (dc === -1 && cell.left) return;
  if (dc === 1 && cell.right) return;

  const nr = player.r + dr;
  const nc = player.c + dc;
  if (nr < 0 || nr >= cfg.rows || nc < 0 || nc >= cfg.cols) return;

  player.r = nr;
  player.c = nc;
  moves += 1;

  const ctr = cellCenter(player.r, player.c);
  sparkles.push(new SparkleDot(ctr.x, ctr.y));

  for (const h of hearts) {
    if (!h.taken && h.r === player.r && h.c === player.c) {
      h.taken = true;
      collectedHearts += 1;
      for (let i = 0; i < 6; i++) {
        sparkles.push(new SparkleDot(ctr.x, ctr.y));
      }
    }
  }

  if (player.r === goal.r && player.c === goal.c) {
    if (currentLevelIdx < LEVELS.length - 1) {
      state = "level_clear";
    } else {
      enterWonScreen();
    }
  }
}
window.addEventListener("keydown", function(e) {
  if (state !== "playing") return;
  if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "w", "a", "s", "d", "W", "A", "S", "D"].includes(e.key)) {
    e.preventDefault();
  }
  if (e.key === "ArrowUp" || e.key === "w" || e.key === "W") tryMove(-1, 0);
  if (e.key === "ArrowDown" || e.key === "s" || e.key === "S") tryMove(1, 0);
  if (e.key === "ArrowLeft" || e.key === "a" || e.key === "A") tryMove(0, -1);
  if (e.key === "ArrowRight" || e.key === "d" || e.key === "D") tryMove(0, 1);
});

function getCanvasPos(evt) {
  const rect = canvas.getBoundingClientRect();
  return {
    x: (evt.clientX - rect.left) * (W / rect.width),
    y: (evt.clientY - rect.top) * (H / rect.height),
  };
}

function inside(pt, box) {
  return pt.x >= box.x1 && pt.x <= box.x2 && pt.y >= box.y1 && pt.y <= box.y2;
}

canvas.addEventListener("pointerdown", function(evt) {
  const pt = getCanvasPos(evt);

  if (state === "select") {
    for (const b of diffButtons) {
      if (inside(pt, b)) {
        sparkles.push(new SparkleDot(pt.x, pt.y));
        startLevel(b.idx);
        return;
      }
    }
  } else if (state === "playing") {
    if (inside(pt, dpad.up)) tryMove(-1, 0);
    else if (inside(pt, dpad.down)) tryMove(1, 0);
    else if (inside(pt, dpad.left)) tryMove(0, -1);
    else if (inside(pt, dpad.right)) tryMove(0, 1);
  } else if (state === "level_clear") {
    if (inside(pt, nextLevelBtn)) {
      startLevel(currentLevelIdx + 1);
    }
  } else if (state === "won") {
    if (inside(pt, winReplayBtn)) {
      state = "select";
    } else {
      kissParticles.push(new KissBurstItem(pt.x, pt.y));
      kissParticles.push(new KissBurstItem(pt.x + randRange(-24, 24), pt.y + randRange(-24, 24)));
      sparkles.push(new SparkleDot(pt.x, pt.y));
    }
  }
});

function drawSelectScreen() {
  drawRoundRect(34, 80, W - 68, 460, 22, CARD_BG, PINK_PALE, 3);

  ctx.save();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";

  const beat = 1 + 0.1 * Math.sin(tick * 0.1);
  ctx.font = Math.round(44 * beat) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("🧩💖", W / 2, 134);

  ctx.fillStyle = TEXT_COLOR;
  ctx.font = "bold 22px Helvetica, Arial, sans-serif";
  ctx.fillText("3-Level Love Maze", W / 2, 184);

  ctx.fillStyle = "#8A3B56";
  ctx.font = "13px Helvetica, Arial, sans-serif";
  ctx.fillText("Pick your difficulty, collect hearts, and reach 💖 at the end!", W / 2, 214);
  ctx.restore();

  for (const b of diffButtons) {
    drawRoundRect(b.x1, b.y1, b.x2 - b.x1, b.y2 - b.y1, 14, "#FFF6FA", PINK_SOFT, 2);
    ctx.save();
    ctx.textBaseline = "middle";
    ctx.fillStyle = TEXT_COLOR;
    ctx.font = "bold 15px Helvetica, Arial, sans-serif";
    ctx.textAlign = "left";
    ctx.fillText(b.label, b.x1 + 18, (b.y1 + b.y2) / 2);

    ctx.fillStyle = PINK_DARK;
    ctx.font = "bold 12px Helvetica, Arial, sans-serif";
    ctx.textAlign = "right";
    ctx.fillText(b.sub, b.x2 - 18, (b.y1 + b.y2) / 2);
    ctx.restore();
  }
}

function drawPlayingScreen() {
  const cfg = LEVELS[currentLevelIdx];

  drawRoundRect(24, 16, W - 48, 92, 16, CARD_BG, PINK_PALE, 2);
  ctx.save();
  ctx.textBaseline = "middle";

  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 14px Helvetica, Arial, sans-serif";
  ctx.textAlign = "left";
  ctx.fillText("Level " + (currentLevelIdx + 1) + "/3 · " + cfg.name, 42, 42);

  ctx.fillStyle = TEXT_COLOR;
  ctx.font = "bold 13px Helvetica, Arial, sans-serif";
  ctx.textAlign = "right";
  ctx.fillText("♥ " + collectedHearts + "/" + totalHearts + "   Moves: " + moves, W - 42, 42);

  ctx.fillStyle = "#8A3B56";
  ctx.font = "12px Helvetica, Arial, sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(cfg.hint, W / 2, 80);
  ctx.restore();

  drawRoundRect(mazeArea.x - 4, mazeArea.y - 4, mazeArea.w + 8, mazeArea.h + 8, 16, PATH_COLOR, PINK_PALE, 2);

  const cellW = mazeArea.w / cfg.cols;
  const cellH = mazeArea.h / cfg.rows;
  const wallWidth = currentLevelIdx === 0 ? 3.5 : currentLevelIdx === 1 ? 2.8 : 2.2;

  ctx.save();
  ctx.strokeStyle = WALL_COLOR;
  ctx.lineWidth = wallWidth;
  ctx.lineCap = "round";

  for (let r = 0; r < cfg.rows; r++) {
    for (let c = 0; c < cfg.cols; c++) {
      const cell = grid[r][c];
      const x1 = mazeArea.x + c * cellW;
      const y1 = mazeArea.y + r * cellH;
      const x2 = x1 + cellW;
      const y2 = y1 + cellH;

      ctx.beginPath();
      if (cell.top) { ctx.moveTo(x1, y1); ctx.lineTo(x2, y1); }
      if (cell.right) { ctx.moveTo(x2, y1); ctx.lineTo(x2, y2); }
      if (cell.bottom) { ctx.moveTo(x1, y2); ctx.lineTo(x2, y2); }
      if (cell.left) { ctx.moveTo(x1, y1); ctx.lineTo(x1, y2); }
      ctx.stroke();
    }
  }

  const heartFont = Math.max(12, Math.round(Math.min(cellW, cellH) * 0.52));
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  for (const h of hearts) {
    if (!h.taken) {
      const ctr = cellCenter(h.r, h.c);
      const pulse = 1 + 0.12 * Math.sin(tick * 0.12 + h.r + h.c);
      ctx.font = Math.round(heartFont * pulse) + "px Helvetica, Arial, sans-serif";
      ctx.fillText("♡", ctr.x, ctr.y + 0.5);
    }
  }

  const gCtr = cellCenter(goal.r, goal.c);
  const gPulse = 1 + 0.15 * Math.sin(tick * 0.14);
  ctx.font = Math.round(Math.max(15, Math.min(cellW, cellH) * 0.68) * gPulse) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("💖", gCtr.x, gCtr.y + 1);

  const pCtr = cellCenter(player.r, player.c);
  ctx.fillStyle = "#FFE0EC";
  ctx.beginPath();
  ctx.arc(pCtr.x, pCtr.y, Math.min(cellW, cellH) * 0.34, 0, Math.PI * 2);
  ctx.fill();

  ctx.font = Math.max(14, Math.round(Math.min(cellW, cellH) * 0.62)) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("🥰", pCtr.x, pCtr.y + 1);
  ctx.restore();

  for (const key of ["up", "down", "left", "right"]) {
    const btn = dpad[key];
    drawRoundRect(btn.x1, btn.y1, btn.x2 - btn.x1, btn.y2 - btn.y1, 10, CARD_BG, PINK_SOFT, 2);
    ctx.save();
    ctx.fillStyle = PINK_DARK;
    ctx.font = "bold 14px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(btn.label, (btn.x1 + btn.x2) / 2, (btn.y1 + btn.y2) / 2 + 1);
    ctx.restore();
  }
}

function drawLevelClearScreen() {
  drawRoundRect(48, 175, W - 96, 305, 22, CARD_BG, PINK_DARK, 3);
  ctx.save();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";

  ctx.font = "44px Helvetica, Arial, sans-serif";
  ctx.fillText("💋✨", W / 2, 232);

  ctx.fillStyle = TEXT_COLOR;
  ctx.font = "bold 22px Helvetica, Arial, sans-serif";
  ctx.fillText("Level " + (currentLevelIdx + 1) + " Cleared!", W / 2, 286);

  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 15px Helvetica, Arial, sans-serif";
  ctx.fillText("MWAH! Collected ♥ " + collectedHearts + "/" + totalHearts + " in " + moves + " moves", W / 2, 326);

  ctx.fillStyle = "#8A3B56";
  ctx.font = "14px Helvetica, Arial, sans-serif";
  ctx.fillText("Ready for " + LEVELS[currentLevelIdx + 1].name + "?", W / 2, 366);
  ctx.restore();

  drawRoundRect(
    nextLevelBtn.x1, nextLevelBtn.y1,
    nextLevelBtn.x2 - nextLevelBtn.x1, nextLevelBtn.y2 - nextLevelBtn.y1,
    13, PINK_DARK
  );
  ctx.save();
  ctx.fillStyle = "#FFFFFF";
  ctx.font = "bold 15px Helvetica, Arial, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("Next Level ♡", W / 2, (nextLevelBtn.y1 + nextLevelBtn.y2) / 2);
  ctx.restore();
}

function drawWonScreen() {
  endTick += 1;

  const edgeKisses = [
    [34, 34, "💋", 32, -0.22], [130, 28, "MWAH!", 18, 0.14], [260, 26, "😘", 32, 0.08],
    [390, 30, "MWAH!", 18, -0.16], [486, 36, "💋", 32, 0.22],
    [24, 130, "MWAH!", 17, -0.2], [496, 135, "😘", 30, 0.18],
    [24, 265, "💋", 32, 0.14], [496, 270, "MWAH!", 17, -0.18],
    [24, 405, "😘", 32, -0.12], [496, 410, "💋", 32, 0.2],
    [24, 535, "MWAH!", 17, 0.16], [496, 540, "😘", 30, -0.14],
    [38, 626, "💋", 34, -0.18], [145, 634, "MWAH!", 19, 0.12], [260, 636, "😘", 34, 0.0],
    [375, 634, "MWAH!", 19, -0.12], [482, 626, "💋", 34, 0.2],
  ];

  ctx.save();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  edgeKisses.forEach(function(item, idx) {
    const floatY = Math.sin(endTick * 0.09 + idx * 0.7) * 5;
    ctx.save();
    ctx.translate(item[0], item[1] + floatY);
    ctx.rotate(item[4]);
    if (item[2] === "MWAH!") {
      ctx.fillStyle = PINK_DARK;
      ctx.font = "900 " + item[3] + "px Helvetica, Arial, sans-serif";
    } else {
      ctx.font = item[3] + "px Helvetica, Arial, sans-serif";
    }
    ctx.fillText(item[2], 0, 0);
    ctx.restore();
  });
  ctx.restore();

  drawRoundRect(46, 86, W - 92, 415, 24, "rgba(255, 255, 255, 0.95)", PINK_DARK, 3);

  const beat = 1 + 0.14 * Math.sin(endTick * 0.14);
  ctx.save();
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";

  ctx.font = Math.round(46 * beat) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("💋 😘 💋", W / 2, 148);

  drawRoundRect(W / 2 - 115, 188, 230, 28, 14, "#FFE3EE");
  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 12px Helvetica, Arial, sans-serif";
  ctx.fillText("ALL 3 MAZES BEAT · MWAH!", W / 2, 202);

  const lines = wrapText(FINAL_KISS_NOTE, W - 130);
  ctx.fillStyle = TEXT_COLOR;
  ctx.font = "bold 17px Helvetica, Arial, sans-serif";
  lines.forEach(function(line, idx) {
    ctx.fillText(line, W / 2, 252 + idx * 25);
  });

  ctx.fillStyle = PINK_DARK;
  ctx.font = "bold 13px Helvetica, Arial, sans-serif";
  ctx.fillText("Tap anywhere on the screen for extra kisses & MWAH!", W / 2, 456);
  ctx.restore();

  drawRoundRect(
    winReplayBtn.x1, winReplayBtn.y1,
    winReplayBtn.x2 - winReplayBtn.x1, winReplayBtn.y2 - winReplayBtn.y1,
    13, PINK_DARK
  );
  ctx.save();
  ctx.fillStyle = "#FFFFFF";
  ctx.font = "bold 14px Helvetica, Arial, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("Play Mazes Again ♡", W / 2, (winReplayBtn.y1 + winReplayBtn.y2) / 2);
  ctx.restore();
}

function loop() {
  tick += 1;
  ctx.save();
  ctx.fillStyle = BG_COLOR;
  ctx.fillRect(0, 0, W, H);

  if (state === "select") {
    drawSelectScreen();
  } else if (state === "playing") {
    drawPlayingScreen();
  } else if (state === "level_clear") {
    drawLevelClearScreen();
  } else if (state === "won") {
    drawWonScreen();
    if (tick % 10 === 0) {
      kissParticles.push(new KissBurstItem());
    }
    if (tick % 26 === 0) {
      sparkles.push(new SparkleDot(randInt(40, W - 40), randInt(40, H - 40)));
    }
  }

  kissParticles = kissParticles.filter(function(k) {
    const alive = k.update();
    k.draw();
    return alive;
  });

  sparkles = sparkles.filter(function(s) {
    const alive = s.update();
    s.draw();
    return alive;
  });

  ctx.restore();
  requestAnimationFrame(loop);
}

loop();
</script>
</body>
</html>
"""

if mode == "💖 Heart Catcher":
    components.html(html_heart_catcher, height=670, scrolling=False)
else:
    components.html(html_maze_game, height=690, scrolling=False)
