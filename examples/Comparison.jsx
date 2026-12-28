import { useState } from "react";

// 입력은 % 단위다. 동률과 표시 자릿수보다 작은 차이를 구별한다.
export function formatDifference(strategy, benchmark) {
  if (!Number.isFinite(strategy) || !Number.isFinite(benchmark)) return "비교 자료 부족";
  const delta = strategy - benchmark;
  if (!Number.isFinite(delta)) return "비교 범위 초과";
  if (delta === 0) return "0.0%p (동률)";
  const magnitude = Math.abs(delta).toFixed(1);
  if (magnitude === "0.0") return "0.1%p 미만 " + (delta > 0 ? "높음" : "낮음");
  return (delta > 0 ? "+" : "-") + magnitude + "%p";
}

// React + Tailwind CSS · 비교 기준을 숨길 때 차이도 함께 숨긴다.
export function Comparison({ strategy, benchmark }) {
  const [visible, setVisible] = useState(true);
  const valid = Number.isFinite(strategy) && Number.isFinite(benchmark);
  return <section aria-label="연간 누적 수익률" className="rounded-2xl bg-white p-5 text-slate-900">
    <button type="button" aria-pressed={visible}
      className="min-h-11 rounded-xl border px-4 focus-visible:outline-2 aria-pressed:bg-blue-700 aria-pressed:text-white"
      onClick={() => setVisible(v => !v)}>지수 비교</button>
    <p role="status" className="mt-3 tabular-nums">
      전략 {Number.isFinite(strategy) ? strategy + "%" : "자료 없음"}
      {visible && (valid ? " · 지수 " + benchmark + "% · 차이 " +
        formatDifference(strategy, benchmark) : " · 비교 자료 부족")}
    </p>
  </section>;
}
