// Turkish word-by-word captions for the cartoon short (Shorts safe zone, Turkish upper-case rules).
// Usage inside the composition, last child: <Captions words={words} />  (words.json: [{w, s, e}], seconds)
import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Anton";

const { fontFamily } = loadFont("normal", { weights: ["400"], subsets: ["latin", "latin-ext"] });

export type Word = { w: string; s: number; e: number };

// group words into 1-3 word chunks: break on punctuation, long words or pauses
export const chunk = (words: Word[], max = 3): Word[][] => {
  const out: Word[][] = [];
  let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const next = words[i + 1];
    const stop = /[.,!?;:…]$/.test(w.w) || cur.length >= max || w.w.length > 9 || !next || next.s - w.e > 0.25;
    if (stop) { out.push(cur); cur = []; }
  });
  return out;
};

export const Captions: React.FC<{ words: Word[]; y?: number }> = ({ words, y = 1240 }) => {
  const frame = useCurrentFrame();
  const { fps, height } = useVideoConfig();
  const k = height / 1920;
  const t = frame / fps;
  const groups = chunk(words);
  const g = groups.find((c, i) => t >= c[0].s && t < (groups[i + 1]?.[0].s ?? c[c.length - 1].e + 0.4));
  if (!g) return null;
  const active = g.findIndex((w, i) => t >= w.s && t < (g[i + 1]?.s ?? Infinity));
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", top: (y - 90) * k, left: 110 * k, width: 860 * k, textAlign: "center",
        fontFamily, fontSize: 92 * k, lineHeight: 1.05, letterSpacing: 1 * k, color: "#fff",
        WebkitTextStroke: `${7 * k}px #000`, paintOrder: "stroke fill", textShadow: `0 ${5 * k}px ${10 * k}px rgba(0,0,0,.45)` }}>
        {g.map((w, i) => (
          <span key={i} style={{ color: i === active ? "#ffe14d" : "#fff", marginRight: 18 * k }}>
            {w.w.replace(/[.,;:]$/, "").toLocaleUpperCase("tr-TR")}
          </span>
        ))}
      </div>
    </AbsoluteFill>
  );
};
