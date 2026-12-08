"use client";

import { useCallback, useEffect, useState } from "react";

const STORAGE_KEY = "frr2031_recent_risk_ids";
const MAX_RECENT = 6;

export function useRecentRisks(defaults: string[] = []) {
  const [recentIds, setRecentIds] = useState<string[]>(defaults);

  useEffect(() => {
    try {
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (Array.isArray(parsed) && parsed.length > 0) {
          setRecentIds(parsed.slice(0, MAX_RECENT));
          return;
        }
      }
      if (defaults.length > 0) {
        setRecentIds(defaults.slice(0, MAX_RECENT));
      }
    } catch {
      if (defaults.length > 0) {
        setRecentIds(defaults.slice(0, MAX_RECENT));
      }
    }
  }, [defaults.join(",")]);

  const recordExplored = useCallback((riskId: string) => {
    setRecentIds((prev) => {
      const next = [riskId, ...prev.filter((id) => id !== riskId)].slice(
        0,
        MAX_RECENT
      );
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
      } catch {
        // Ignore storage quota errors
      }
      return next;
    });
  }, []);

  return { recentIds, recordExplored };
}
