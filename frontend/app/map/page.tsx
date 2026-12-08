"use client";

import React, { useEffect, useState } from "react";
import { api } from "@/lib/api";

type Neighborhood = {
  id: string;
  name: string;
  zone: string;
  risk: number;
  classification: string;
  demand: number;
  supply: number;
  rainfall: number;
  confidence: number;
};

export default function MapPage() {
  const [neighborhoods, setNeighborhoods] = useState<Neighborhood[]>([]);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let active = true;

    api
      .getNeighborhoods()
      .then((response) => {
        if (!active) return;
        setNeighborhoods(Array.isArray(response?.items) ? response.items : []);
      })
      .catch((requestError) => {
        if (!active) return;
        setError(
          requestError instanceof Error
            ? requestError.message
            : "Unable to load neighborhood data."
        );
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, []);

  const normalizedQuery = query.trim().toLowerCase();
  const filtered = neighborhoods.filter((neighborhood) => {
    const name = typeof neighborhood?.name === "string" ? neighborhood.name : "";
    const zone = typeof neighborhood?.zone === "string" ? neighborhood.zone : "";
    return (
      name.toLowerCase().includes(normalizedQuery) ||
      zone.toLowerCase().includes(normalizedQuery)
    );
  });

  return (
    <main className="mx-auto max-w-[1440px] px-4 py-8 sm:px-6">
      <div className="flex items-end justify-between gap-3">
        <div>
          <div className="section-kicker">Geographic intelligence</div>
          <h1 className="mt-2 font-display text-3xl font-bold text-white">
            Neighborhood map
          </h1>
        </div>
        <input
          className="control-input max-w-[220px]"
          placeholder="Search neighborhood"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
        />
      </div>
      <p className="mt-2 text-xs text-slate-500">
        Demonstration geography - replace with utility or municipal spatial data before field use.
      </p>

      {loading ? (
        <div className="dashboard-card mt-6 flex min-h-[520px] items-center justify-center text-sm text-slate-400">
          Loading neighborhood intelligence...
        </div>
      ) : error ? (
        <div className="dashboard-card mt-6 flex min-h-[520px] items-center justify-center p-6 text-center text-sm text-rose-300">
          {error}
        </div>
      ) : (
        <section className="mt-6 grid gap-4 lg:grid-cols-[1fr_340px]">
          <article className="dashboard-card relative min-h-[520px] overflow-hidden">
            <div className="absolute inset-0 water-grid" />
            {filtered.length === 0 ? (
              <div className="absolute inset-0 flex items-center justify-center text-sm text-slate-400">
                {neighborhoods.length === 0
                  ? "No neighborhood data is available."
                  : "No neighborhoods match this search."}
              </div>
            ) : (
              filtered.map((neighborhood, index) => {
                const name =
                  typeof neighborhood?.name === "string"
                    ? neighborhood.name
                    : "Unknown neighborhood";
                const zone =
                  typeof neighborhood?.zone === "string"
                    ? neighborhood.zone
                    : "Zone unavailable";
                const risk = Number.isFinite(neighborhood?.risk)
                  ? neighborhood.risk
                  : 0;
                const key =
                  typeof neighborhood?.id === "string" && neighborhood.id
                    ? neighborhood.id
                    : `${zone}-${index}`;

                return (
                  <button
                    key={key}
                    type="button"
                    title={`${name} - ${zone}`}
                    className="absolute z-10 text-center"
                    style={{
                      left: `${18 + (index % 3) * 31}%`,
                      top: `${18 + (index % 2) * 44}%`,
                    }}
                  >
                    <span
                      className={`mx-auto flex h-14 w-14 items-center justify-center rounded-full border text-sm font-bold text-white ${
                        risk >= 80
                          ? "bg-rose-500/80 border-rose-200"
                          : risk >= 60
                            ? "bg-orange-500/80 border-orange-200"
                            : risk >= 40
                              ? "bg-yellow-500/80 border-yellow-100"
                              : "bg-emerald-500/80 border-emerald-100"
                      }`}
                    >
                      {risk}
                    </span>
                    <span className="mt-1 block rounded bg-slate-950/80 px-2 py-1 text-[10px] text-white">
                      {name}
                    </span>
                  </button>
                );
              })
            )}
          </article>

          <aside className="dashboard-card p-4">
            <h2 className="font-bold text-white">Neighborhood detail</h2>
            {filtered.length === 0 ? (
              <p className="mt-3 text-xs text-slate-500">
                Select a neighborhood or clear the search to view details.
              </p>
            ) : (
              <div className="mt-3 space-y-2">
                {filtered.map((neighborhood, index) => {
                  const name =
                    typeof neighborhood?.name === "string"
                      ? neighborhood.name
                      : "Unknown neighborhood";
                  const classification =
                    typeof neighborhood?.classification === "string"
                      ? neighborhood.classification
                      : "Unknown";
                  const classificationSlug =
                    classification.toLowerCase().replace(/[^a-z0-9]+/g, "-");
                  const demand = Number.isFinite(neighborhood?.demand)
                    ? neighborhood.demand
                    : 0;
                  const supply = Number.isFinite(neighborhood?.supply)
                    ? neighborhood.supply
                    : 0;
                  const rainfall = Number.isFinite(neighborhood?.rainfall)
                    ? neighborhood.rainfall
                    : 0;
                  const confidence = Number.isFinite(neighborhood?.confidence)
                    ? neighborhood.confidence
                    : 0;
                  const key =
                    typeof neighborhood?.id === "string" && neighborhood.id
                      ? neighborhood.id
                      : `${name}-${index}`;

                  return (
                    <div
                      key={key}
                      className="rounded-lg border border-white/[0.07] p-3"
                    >
                      <div className="flex items-center justify-between">
                        <b className="text-sm text-white">{name}</b>
                        <span className={`badge badge-${classificationSlug}`}>
                          {classification}
                        </span>
                      </div>
                      <div className="mt-2 grid grid-cols-2 gap-2 text-[11px] text-slate-400">
                        <span>Demand: {demand} ML</span>
                        <span>Supply: {supply} ML</span>
                        <span>Rainfall: {rainfall} mm</span>
                        <span>Confidence: {confidence}%</span>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </aside>
        </section>
      )}
    </main>
  );
}
