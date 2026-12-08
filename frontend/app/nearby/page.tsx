"use client";

import React, { useEffect, useMemo, useState } from "react";
import dynamic from "next/dynamic";
import { AlertTriangle, CloudRain, Droplets, LocateFixed, MapPin, RefreshCw, ShieldCheck, Thermometer, Wind } from "lucide-react";
import { api } from "@/lib/api";
import type { NearbyArea } from "@/components/NearbyMap";

const NearbyMap = dynamic(() => import("@/components/NearbyMap"), {
  ssr: false,
  loading: () => (
    <div className="dashboard-card flex min-h-[440px] items-center justify-center text-sm text-slate-400">
      Loading interactive map...
    </div>
  ),
});

type LocationState = "idle" | "requesting" | "active" | "denied" | "unavailable" | "timeout";

export default function NearbyPage() {
  const [radius, setRadius] = useState(5);
  const [locationState, setLocationState] = useState<LocationState>("idle");
  const [location, setLocation] = useState<{ latitude: number; longitude: number } | null>(null);
  const [manualLatitude, setManualLatitude] = useState("28.6139");
  const [manualLongitude, setManualLongitude] = useState("77.2090");
  const [manualOpen, setManualOpen] = useState(false);
  const [areas, setAreas] = useState<NearbyArea[]>([]);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [sources, setSources] = useState<any[]>([]);
  const [environment, setEnvironment] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const selected = useMemo(
    () => areas.find((area) => area.id === selectedId) ?? areas[0] ?? null,
    [areas, selectedId]
  );

  async function loadNearby(latitude: number, longitude: number, selectedRadius = radius) {
    setLoading(true);
    setError(null);
    try {
      const [nearby, sourceResponse] = await Promise.all([
        api.getNearbyWater(latitude, longitude, selectedRadius),
        api.getNearbySources(),
      ]);
      const environmentResponse = await api.getLocationEnvironment(latitude, longitude);
      setAreas(Array.isArray(nearby?.items) ? nearby.items : []);
      setSources(Array.isArray(sourceResponse?.sources) ? sourceResponse.sources : []);
      setEnvironment(environmentResponse);
      setSelectedId(Array.isArray(nearby?.items) ? nearby.items[0]?.id ?? null : null);
    } catch (requestError) {
      setAreas([]);
      setError(requestError instanceof Error ? requestError.message : "Unable to load nearby water intelligence.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    api.getNearbySources().then((response) => {
      setSources(Array.isArray(response?.sources) ? response.sources : []);
    }).catch(() => setSources([]));
  }, []);

  function enableLocation() {
    if (!("geolocation" in navigator)) {
      setLocationState("unavailable");
      return;
    }
    setLocationState("requesting");
    navigator.geolocation.getCurrentPosition(
      (position) => {
        const nextLocation = {
          latitude: position.coords.latitude,
          longitude: position.coords.longitude,
        };
        setLocation(nextLocation);
        setLocationState("active");
        loadNearby(nextLocation.latitude, nextLocation.longitude);
      },
      (positionError) => {
        if (positionError.code === positionError.PERMISSION_DENIED) setLocationState("denied");
        else if (positionError.code === positionError.TIMEOUT) setLocationState("timeout");
        else setLocationState("unavailable");
      },
      { enableHighAccuracy: false, timeout: 10000, maximumAge: 300000 }
    );
  }

  function disableLocation() {
    setLocation(null);
    setLocationState("idle");
    setAreas([]);
    setSelectedId(null);
    setEnvironment(null);
    setError(null);
  }

  function applyManualLocation() {
    const latitude = Number(manualLatitude);
    const longitude = Number(manualLongitude);
    if (!Number.isFinite(latitude) || !Number.isFinite(longitude) || latitude < -90 || latitude > 90 || longitude < -180 || longitude > 180) {
      setError("Enter valid coordinates: latitude -90 to 90 and longitude -180 to 180.");
      return;
    }
    setLocation({ latitude, longitude });
    setLocationState("active");
    setManualOpen(false);
    loadNearby(latitude, longitude);
  }

  function changeRadius(nextRadius: number) {
    setRadius(nextRadius);
    if (location) loadNearby(location.latitude, location.longitude, nextRadius);
  }

  const statusText = {
    idle: "Location not enabled",
    requesting: "Requesting location permission...",
    active: "Location selected for this session",
    denied: "Location permission denied",
    unavailable: "Location unavailable",
    timeout: "Location request timed out",
  }[locationState];

  return (
    <main className="mx-auto max-w-[1440px] px-4 py-8 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <div className="section-kicker"><LocateFixed className="h-4 w-4" /> GPS-based nearby intelligence</div>
          <h1 className="mt-2 font-display text-3xl font-bold text-white">Nearby Water Intelligence</h1>
          <p className="mt-2 max-w-2xl text-xs leading-5 text-slate-500">
            Use your approximate location to explore demonstration neighborhood risk. Coordinates are used only for this session and are not stored.
          </p>
        </div>
        <div className="flex flex-wrap gap-2">
          <button type="button" onClick={enableLocation} className="primary-button" disabled={locationState === "requesting"}>
            <LocateFixed className="h-4 w-4" />
            {locationState === "requesting" ? "Requesting..." : "Enable my location"}
          </button>
          <button type="button" onClick={() => setManualOpen((open) => !open)} className="secondary-button">
            <MapPin className="h-4 w-4" /> Manual location
          </button>
          {location && (
            <button type="button" onClick={disableLocation} className="secondary-button">
              Disable location
            </button>
          )}
        </div>
      </div>

      <div className="mt-4 flex flex-wrap items-center justify-between gap-3 rounded-lg border border-white/[0.07] bg-white/[0.02] px-4 py-3">
        <div className="flex items-center gap-2 text-xs">
          <span className={`h-2 w-2 rounded-full ${locationState === "active" ? "bg-emerald-400" : locationState === "denied" || locationState === "unavailable" || locationState === "timeout" ? "bg-rose-400" : "bg-slate-500"}`} />
          <span className="text-slate-400">Location status:</span>
          <b className="text-slate-200">{statusText}</b>
        </div>
        {location && (
          <span className="text-[11px] text-slate-500">
            Session location: {location.latitude.toFixed(3)}, {location.longitude.toFixed(3)}
          </span>
        )}
        <div className="flex items-center gap-2">
          <span className="text-xs text-slate-500">Radius</span>
          {[2, 5, 10].map((value) => (
            <button
              type="button"
              key={value}
              onClick={() => changeRadius(value)}
              className={`rounded-md px-2.5 py-1.5 text-xs font-bold ${radius === value ? "bg-cyan-300 text-slate-950" : "border border-white/10 text-slate-300"}`}
            >
              {value} km
            </button>
          ))}
          {location && (
            <button type="button" onClick={() => loadNearby(location.latitude, location.longitude)} className="ml-1 rounded-md border border-white/10 p-2 text-slate-300" aria-label="Refresh nearby intelligence">
              <RefreshCw className={`h-3.5 w-3.5 ${loading ? "animate-spin" : ""}`} />
            </button>
          )}
        </div>
      </div>

      {location && environment && (
        <section className="mt-4 grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
          <article className="dashboard-card p-4">
            <div className="flex items-start justify-between">
              <div>
                <p className="text-xs text-slate-500">Air quality index</p>
                {environment.location_name && <p className="mt-1 text-[11px] text-slate-400">{environment.location_name}</p>}
              </div>
              <Wind className="h-4 w-4 text-cyan-300" />
            </div>
            {environment.air_quality.status === "available" ? (
              <>
                <p className="mt-3 metric-value">{environment.air_quality.us_aqi}<span className="ml-1 text-sm text-slate-500">US AQI</span></p>
                <p className={`mt-1 text-xs ${environment.air_quality.color === "low" ? "text-emerald-300" : environment.air_quality.color === "moderate" ? "text-yellow-300" : "text-rose-300"}`}>{environment.air_quality.category}</p>
                <p className="mt-2 text-[11px] leading-5 text-slate-500">PM2.5: {environment.air_quality.pm2_5 ?? "n/a"} ug/m3</p>
                <p className="mt-1 text-[10px] leading-4 text-slate-600">{environment.air_quality.source} · {environment.air_quality.freshness}</p>
              </>
            ) : (
              <p className="mt-3 text-xs leading-5 text-slate-400">{environment.air_quality.advice}</p>
            )}
          </article>

          <article className="dashboard-card p-4">
            <div className="flex items-center justify-between"><p className="text-xs text-slate-500">Current weather</p><Thermometer className="h-4 w-4 text-orange-300" /></div>
            {environment.weather.status === "available" ? (
              <>
                <p className="mt-3 metric-value">{environment.weather.temperature_c ?? "n/a"}<span className="ml-1 text-sm text-slate-500">C</span></p>
                <p className="mt-1 text-xs text-slate-400">Humidity: {environment.weather.humidity_percent ?? "n/a"}%</p>
                <p className="mt-2 text-[11px] text-slate-500">Current rain: {environment.weather.rain_mm ?? 0} mm</p>
                <p className="mt-1 text-[10px] text-slate-600">{environment.weather.source} · {environment.weather.freshness}</p>
              </>
            ) : (
              <p className="mt-3 text-xs leading-5 text-slate-400">{environment.weather.advice}</p>
            )}
          </article>

          <article className="dashboard-card p-4">
            <div className="flex items-center justify-between"><p className="text-xs text-slate-500">Rainfall outlook</p><CloudRain className="h-4 w-4 text-sky-300" /></div>
            {environment.weather.status === "available" ? (
              <>
                <p className="mt-3 metric-value">{environment.weather.seven_day_rain_mm ?? 0}<span className="ml-1 text-sm text-slate-500">mm / 7d</span></p>
                <p className="mt-1 text-xs text-slate-400">Surface soil moisture: {environment.weather.soil_moisture ?? "n/a"}</p>
                <p className="mt-2 text-[10px] leading-4 text-slate-600">Weather-model estimate, not a municipal supply measurement.</p>
              </>
            ) : (
              <p className="mt-3 text-xs leading-5 text-slate-400">Rainfall data unavailable.</p>
            )}
          </article>

          <article className="dashboard-card p-4">
            <div className="flex items-center justify-between"><p className="text-xs text-slate-500">Water quality & supply</p><Droplets className="h-4 w-4 text-cyan-300" /></div>
            <p className="mt-3 text-sm font-bold text-amber-300">Not verified</p>
            <p className="mt-2 text-[11px] leading-5 text-slate-500">
              GPS cannot determine tap water quality or available supply. Municipal/laboratory measurements are required.
            </p>
            <p className="mt-2 text-[10px] text-slate-600">Official source required</p>
          </article>
        </section>
      )}

      {manualOpen && (
        <div className="dashboard-card mt-4 p-4">
          <div className="grid gap-3 sm:grid-cols-[1fr_1fr_auto] sm:items-end">
            <label className="text-xs text-slate-400">Latitude<input className="control-input mt-1" type="number" min="-90" max="90" step="0.0001" value={manualLatitude} onChange={(event) => setManualLatitude(event.target.value)} /></label>
            <label className="text-xs text-slate-400">Longitude<input className="control-input mt-1" type="number" min="-180" max="180" step="0.0001" value={manualLongitude} onChange={(event) => setManualLongitude(event.target.value)} /></label>
            <button type="button" onClick={applyManualLocation} className="primary-button">Use location</button>
          </div>
        </div>
      )}

      {locationState === "denied" && (
        <div className="mt-4 rounded-lg border border-rose-400/20 bg-rose-400/10 px-4 py-3 text-xs text-rose-200">
          Location permission was denied. Use Manual Location or enable permission in your browser settings.
        </div>
      )}
      {locationState === "timeout" && (
        <div className="mt-4 rounded-lg border border-amber-400/20 bg-amber-400/10 px-4 py-3 text-xs text-amber-200">
          The location request timed out. Try again or enter coordinates manually.
        </div>
      )}
      {locationState === "unavailable" && (
        <div className="mt-4 rounded-lg border border-amber-400/20 bg-amber-400/10 px-4 py-3 text-xs text-amber-200">
          Your browser could not determine a location. Manual coordinates are available.
        </div>
      )}
      {error && (
        <div className="mt-4 rounded-lg border border-rose-400/20 bg-rose-400/10 px-4 py-3 text-xs text-rose-200">{error}</div>
      )}

      {!location ? (
        <section className="dashboard-card mt-6 flex min-h-[440px] flex-col items-center justify-center p-8 text-center">
          <LocateFixed className="h-9 w-9 text-cyan-300" />
          <h2 className="mt-4 font-display text-xl font-bold text-white">Enable a location to discover nearby areas</h2>
          <p className="mt-2 max-w-md text-sm leading-6 text-slate-500">
            GPS permission is requested only after you click. You can also select a manual location.
          </p>
        </section>
      ) : (
        <section className="mt-6 grid gap-4 xl:grid-cols-[1fr_390px]">
          <article className="dashboard-card overflow-hidden">
            <div className="relative h-[440px]">
              <NearbyMap
                latitude={location.latitude}
                longitude={location.longitude}
                radiusKm={radius}
                areas={areas}
                selectedId={selectedId}
                onSelect={setSelectedId}
              />
            </div>
            <div className="flex flex-wrap items-center gap-4 border-t border-white/[0.07] px-4 py-3 text-[11px] text-slate-400">
              <span className="font-bold text-slate-300">Risk legend</span>
              <span><i className="mr-1 inline-block h-2 w-2 rounded-full bg-emerald-400" />Low</span>
              <span><i className="mr-1 inline-block h-2 w-2 rounded-full bg-yellow-400" />Moderate</span>
              <span><i className="mr-1 inline-block h-2 w-2 rounded-full bg-orange-400" />High</span>
              <span><i className="mr-1 inline-block h-2 w-2 rounded-full bg-rose-400" />Critical</span>
            </div>
          </article>

          <aside className="dashboard-card p-4">
            {loading ? (
              <div className="flex min-h-[400px] items-center justify-center text-sm text-slate-500">Calculating nearby risk...</div>
            ) : selected ? (
              <div>
                <div className="flex items-start justify-between">
                  <div>
                    <p className="text-[10px] uppercase tracking-wider text-slate-500">{selected.zone} · {selected.distance_km} km away</p>
                    <h2 className="mt-1 font-display text-xl font-bold text-white">{selected.name}</h2>
                  </div>
                  <span className={`badge badge-${selected.classification.toLowerCase()}`}>{selected.classification}</span>
                </div>

                <div className="mt-4">
                  <div className="flex items-end justify-between">
                    <span className="text-xs text-slate-400">Estimated stress</span>
                    <b className="metric-value text-2xl">{selected.risk}</b>
                  </div>
                  <div className="mt-2 h-2 overflow-hidden rounded-full bg-slate-800">
                    <div className="h-full bg-gradient-to-r from-emerald-400 via-yellow-400 to-rose-500" style={{ width: `${selected.risk}%` }} />
                  </div>
                  <p className="mt-2 text-[11px] text-slate-500">Confidence: {selected.confidence}% · {selected.source}</p>
                  <p className="mt-1 text-[10px] text-slate-600">{selected.freshness}</p>
                </div>

                <div className="mt-5 grid grid-cols-2 gap-2 text-xs">
                  <div className="rounded-lg border border-white/[0.07] p-3"><span className="text-slate-500">Demand</span><b className="mt-1 block text-white">{selected.demand} ML/day</b></div>
                  <div className="rounded-lg border border-white/[0.07] p-3"><span className="text-slate-500">Supply</span><b className="mt-1 block text-white">{selected.supply} ML/day</b></div>
                  <div className="rounded-lg border border-white/[0.07] p-3"><span className="text-slate-500">Rainfall</span><b className="mt-1 block text-white">{selected.rainfall} mm</b></div>
                  <div className="rounded-lg border border-white/[0.07] p-3"><span className="text-slate-500">Groundwater</span><b className="mt-1 block text-white">{selected.groundwater} index</b></div>
                </div>

                <div className="mt-5">
                  <h3 className="text-xs font-bold text-slate-300">Main risk factors</h3>
                  <div className="mt-2 space-y-2">
                    {selected.risk_factors?.map((factor: any) => (
                      <div key={factor.factor} className="rounded-lg border border-white/[0.07] p-3">
                        <div className="flex justify-between text-xs"><b className="text-slate-200">{factor.factor}</b><span className="text-slate-500">{factor.severity}</span></div>
                        <p className="mt-1 text-[11px] leading-5 text-slate-500">{factor.detail}</p>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="mt-5">
                  <h3 className="text-xs font-bold text-slate-300">Preventive actions</h3>
                  <ul className="mt-2 space-y-1.5 text-[11px] leading-5 text-slate-400">
                    {selected.recommendations?.map((recommendation: string) => (
                      <li key={recommendation} className="flex gap-2"><ShieldCheck className="mt-0.5 h-3 w-3 shrink-0 text-cyan-300" />{recommendation}</li>
                    ))}
                  </ul>
                </div>
              </div>
            ) : (
              <div className="flex min-h-[400px] items-center justify-center text-center text-sm text-slate-500">
                No areas were found within {radius} km.
              </div>
            )}
          </aside>
        </section>
      )}

      {location && areas.length > 0 && (
        <section className="mt-4 grid gap-4 lg:grid-cols-[1fr_360px]">
          <article className="dashboard-card p-5">
            <div className="flex items-center justify-between">
              <div><h2 className="font-bold text-white">Nearby risk cards</h2><p className="mt-1 text-xs text-slate-500">Demonstration estimates within {radius} km</p></div>
            </div>
            <div className="mt-4 grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
              {areas.map((area) => (
                <button type="button" key={area.id} onClick={() => setSelectedId(area.id)} className={`rounded-lg border p-4 text-left ${selectedId === area.id ? "border-cyan-400/40 bg-cyan-400/[0.06]" : "border-white/[0.07] bg-white/[0.02]"}`}>
                  <div className="flex items-start justify-between"><b className="text-sm text-white">{area.name}</b><span className={`badge badge-${area.classification.toLowerCase()}`}>{area.classification}</span></div>
                  <p className="mt-3 text-xs text-slate-500">{area.distance_km} km away · {area.risk}/100 stress</p>
                  <div className="mt-3 h-1.5 rounded-full bg-slate-800"><div className="h-full rounded-full bg-cyan-400" style={{ width: `${area.risk}%` }} /></div>
                </button>
              ))}
            </div>
          </article>
          <aside className="dashboard-card p-5">
            <h2 className="font-bold text-white">Smart alerts</h2>
            <div className="mt-3 space-y-2">
              {selected?.alerts?.length ? selected.alerts.map((alert: any) => (
                <div key={`${alert.type}-${alert.message}`} className="rounded-lg border border-amber-400/15 bg-amber-400/[0.04] p-3">
                  <div className="flex gap-2"><AlertTriangle className="h-4 w-4 shrink-0 text-amber-300" /><div><b className="text-xs text-amber-100">{alert.type}</b><p className="mt-1 text-[11px] leading-5 text-slate-400">{alert.message}</p><p className="mt-1 text-[10px] text-slate-500">{alert.classification} · {alert.severity} severity</p></div></div>
                </div>
              )) : <p className="text-xs text-slate-500">No alerts are generated for the selected area.</p>}
            </div>
          </aside>
        </section>
      )}

      <section className="dashboard-card mt-4 p-5">
        <h2 className="font-bold text-white">Data sources and freshness</h2>
        <p className="mt-1 text-xs text-slate-500">Live measurements are not implied; unavailable sources remain transparent.</p>
        <div className="mt-4 grid gap-3 md:grid-cols-2 xl:grid-cols-4">
          {sources.map((source) => (
            <div key={source.name} className="rounded-lg border border-white/[0.07] p-3">
              <div className="flex items-start justify-between gap-2"><b className="text-xs text-slate-200">{source.name}</b><span className={`badge ${source.status === "Available" ? "badge-moderate" : "badge-low"}`}>{source.status}</span></div>
              <p className="mt-2 text-[11px] text-slate-500">{source.verification} · {source.freshness}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
