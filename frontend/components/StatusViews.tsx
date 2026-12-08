"use client";

import React from "react";
import { AlertTriangle, RefreshCw, SearchX } from "lucide-react";

export function LoadingPanel({ label = "Loading risk intelligence..." }: { label?: string }) {
  return (
    <div className="glass-panel rounded-2xl p-8 text-center">
      <div className="mx-auto mb-4 h-10 w-10 animate-spin rounded-full border-2 border-cyan-400/30 border-t-cyan-400" />
      <p className="text-sm text-slate-300">{label}</p>
    </div>
  );
}

export function ErrorPanel({
  message,
  onRetry,
}: {
  message: string;
  onRetry?: () => void;
}) {
  return (
    <div className="rounded-2xl border border-rose-500/35 bg-rose-950/25 p-6 backdrop-blur-md">
      <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div className="flex items-start gap-3">
          <AlertTriangle className="mt-0.5 h-5 w-5 shrink-0 text-rose-400" />
          <div>
            <h3 className="font-display text-sm font-semibold text-rose-200">
              Connection or Analysis Error
            </h3>
            <p className="mt-1 text-sm text-rose-200/80">{message}</p>
          </div>
        </div>
        {onRetry && (
          <button
            type="button"
            onClick={onRetry}
            className="inline-flex items-center gap-2 self-start rounded-xl border border-rose-400/40 bg-rose-500/15 px-3.5 py-2 text-xs font-medium text-rose-200 transition hover:bg-rose-500/25"
          >
            <RefreshCw className="h-3.5 w-3.5" />
            Retry
          </button>
        )}
      </div>
    </div>
  );
}

export function EmptyPanel({
  title = "No matching risk scenarios",
  description = "Try clearing your search term or selecting a broader filter.",
  action,
}: {
  title?: string;
  description?: string;
  action?: React.ReactNode;
}) {
  return (
    <div className="glass-panel rounded-2xl p-10 text-center">
      <SearchX className="mx-auto mb-3 h-9 w-9 text-slate-400" />
      <h3 className="font-display text-base font-semibold text-slate-100">{title}</h3>
      <p className="mx-auto mt-1.5 max-w-md text-sm text-slate-400">{description}</p>
      {action && <div className="mt-5">{action}</div>}
    </div>
  );
}
