import { useState } from "react";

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
        (strategy - benchmark).toFixed(1) + "%p" : " · 비교 자료 부족")}
    </p>
  </section>;
}
