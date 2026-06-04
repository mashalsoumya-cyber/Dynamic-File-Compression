const content = document.querySelector("#content");
const statusEl = document.querySelector("#status");
const chart = document.querySelector("#chart");
const ctx = chart.getContext("2d");

const sampleText = `Dynamic File Compression Utility

This is a simple DSA project.
This project uses Huffman Coding.
This project uses Heap, Tree, Dictionary, and Greedy Algorithm.

compression compression compression compression compression
huffman huffman huffman huffman huffman
data data data data data data data

2026-06-04 INFO action=compress status=started
2026-06-04 INFO action=compress status=started
2026-06-04 INFO action=compress status=started
2026-06-04 INFO action=compress status=finished
2026-06-04 INFO action=compress status=finished
2026-06-04 INFO action=compress status=finished`;

const values = {
  original: 0,
  huffman: 0,
  dynamic: 0,
};

function setStatus(text) {
  statusEl.textContent = text;
}

function bytesOf(text) {
  return new TextEncoder().encode(text || "");
}

function formatBytes(bytes) {
  if (!bytes) return "0 B";
  if (bytes < 1024) return `${bytes} B`;
  return `${(bytes / 1024).toFixed(1)} KB`;
}

function inspectText(text) {
  const bytes = bytesOf(text);
  const frequency = new Map();
  bytes.forEach((byte) => frequency.set(byte, (frequency.get(byte) || 0) + 1));
  return { bytes, frequency };
}

function huffmanEstimate(text) {
  const { bytes, frequency } = inspectText(text);
  if (bytes.length === 0) return { original: 0, compressed: 0, unique: 0, bitLength: 0 };

  let heap = [...frequency.entries()].map(([symbol, count]) => ({
    symbol,
    count,
    left: null,
    right: null,
  }));

  while (heap.length > 1) {
    heap.sort((a, b) => a.count - b.count);
    const left = heap.shift();
    const right = heap.shift();
    heap.push({
      symbol: null,
      count: left.count + right.count,
      left,
      right,
    });
  }

  const codes = new Map();
  function walk(node, prefix) {
    if (node.symbol !== null) {
      codes.set(node.symbol, prefix || "0");
      return;
    }
    walk(node.left, prefix + "0");
    walk(node.right, prefix + "1");
  }
  walk(heap[0], "");

  let bitLength = 0;
  bytes.forEach((byte) => {
    bitLength += codes.get(byte).length;
  });

  const encodedBytes = Math.ceil(bitLength / 8);
  const metadataBytes = Math.max(60, frequency.size * 4);
  return {
    original: bytes.length,
    compressed: encodedBytes + metadataBytes,
    unique: frequency.size,
    bitLength,
  };
}

async function dynamicEstimate(text) {
  const bytes = bytesOf(text);
  if ("CompressionStream" in window) {
    const stream = new Blob([text]).stream().pipeThrough(new CompressionStream("gzip"));
    const compressed = await new Response(stream).arrayBuffer();
    return compressed.byteLength;
  }
  return Math.max(1, Math.round(bytes.length * 0.45));
}

function drawChart() {
  const width = chart.width;
  const height = chart.height;
  ctx.clearRect(0, 0, width, height);
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, 0, width, height);

  const bars = [
    ["Original", values.original, "#64748b"],
    ["Huffman", values.huffman, "#f97316"],
    ["Dynamic", values.dynamic, "#2563eb"],
  ];

  const max = Math.max(1, ...bars.map((bar) => bar[1]));
  const barWidth = 110;
  const gap = 70;
  const startX = Math.max(24, (width - bars.length * barWidth - (bars.length - 1) * gap) / 2);

  ctx.font = "bold 14px Arial";
  bars.forEach(([label, value, color], index) => {
    const x = startX + index * (barWidth + gap);
    const barHeight = Math.max(4, (value / max) * 145);
    const y = 178 - barHeight;

    ctx.fillStyle = color;
    ctx.fillRect(x, y, barWidth, barHeight);
    ctx.fillStyle = "#182230";
    ctx.textAlign = "center";
    ctx.fillText(formatBytes(value), x + barWidth / 2, y - 10);
    ctx.fillStyle = "#667085";
    ctx.fillText(label, x + barWidth / 2, 220);
  });
}

async function compressNow() {
  setStatus("Working");
  const text = content.value.trim();
  const huffman = huffmanEstimate(text);
  const dynamicSize = await dynamicEstimate(text);

  values.original = huffman.original;
  values.huffman = huffman.compressed;
  values.dynamic = dynamicSize;

  const best = Math.min(values.huffman || Infinity, values.dynamic || Infinity);
  const saved = values.original ? Math.max(0, Math.round(((values.original - best) / values.original) * 100)) : 0;

  document.querySelector("#originalBytes").textContent = formatBytes(values.original);
  document.querySelector("#huffmanBytes").textContent = formatBytes(values.huffman);
  document.querySelector("#dynamicBytes").textContent = formatBytes(values.dynamic);
  document.querySelector("#savedPercent").textContent = `${saved}%`;
  document.querySelector("#resultLine").textContent =
    saved > 0
      ? `Great. The best method saved about ${saved}% space for this input.`
      : "This text is too small or already compact, so compression may not reduce it much.";
  document.querySelector("#explanation").textContent =
    `The app found ${huffman.unique} unique byte values. Repeated bytes received shorter Huffman codes, creating a compressed bit stream of about ${huffman.bitLength} bits.`;

  drawChart();
  setStatus("Done");
}

document.querySelector("#loadSample").addEventListener("click", () => {
  content.value = sampleText;
  setStatus("Sample loaded");
});

document.querySelector("#runAll").addEventListener("click", compressNow);

content.value = sampleText;
drawChart();
