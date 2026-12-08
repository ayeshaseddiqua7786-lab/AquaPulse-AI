"use client";

import React, { useEffect } from "react";
import { Circle, MapContainer, Marker, Popup, TileLayer, useMap } from "react-leaflet";
import L from "leaflet";
import "leaflet/dist/leaflet.css";

export type NearbyArea = {
  id: string;
  name: string;
  zone: string;
  latitude: number;
  longitude: number;
  risk: number;
  classification: string;
  distance_km: number;
  demand: number;
  supply: number;
  rainfall: number;
  temperature: number;
  groundwater: number;
  population: number;
  confidence?: number;
  source?: string;
  freshness?: string;
  risk_factors?: Array<{ factor: string; detail: string; severity: string }>;
  forecast?: Array<{ horizon: string; stress: number; confidence: number }>;
  alerts?: Array<{ type: string; classification: string; severity: string; message: string }>;
  recommendations?: string[];
};

function Recenter({ latitude, longitude }: { latitude: number; longitude: number }) {
  const map = useMap();
  useEffect(() => {
    map.setView([latitude, longitude], 12);
  }, [map, latitude, longitude]);
  return null;
}

function riskColor(risk: number) {
  if (risk >= 80) return "#ef4444";
  if (risk >= 60) return "#f97316";
  if (risk >= 40) return "#eab308";
  return "#10b981";
}

export default function NearbyMap({
  latitude,
  longitude,
  radiusKm,
  areas,
  selectedId,
  onSelect,
}: {
  latitude: number;
  longitude: number;
  radiusKm: number;
  areas: NearbyArea[];
  selectedId: string | null;
  onSelect: (id: string) => void;
}) {
  const userIcon = L.divIcon({
    className: "",
    html: '<div style="width:18px;height:18px;border-radius:50%;background:#67e8f9;border:3px solid white;box-shadow:0 0 0 7px rgba(103,232,249,.22)"></div>',
    iconSize: [18, 18],
    iconAnchor: [9, 9],
  });

  return (
    <MapContainer
      center={[latitude, longitude]}
      zoom={12}
      scrollWheelZoom
      className="h-full min-h-[440px] w-full"
      style={{ background: "#08111d" }}
    >
      <Recenter latitude={latitude} longitude={longitude} />
      <TileLayer
        attribution="&copy; OpenStreetMap contributors"
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      <Circle
        center={[latitude, longitude]}
        radius={radiusKm * 1000}
        pathOptions={{ color: "#67e8f9", fillColor: "#22d3ee", fillOpacity: 0.05, weight: 1.5 }}
      />
      <Marker position={[latitude, longitude]} icon={userIcon}>
        <Popup>
          <b>Your selected location</b>
          <br />
          {latitude.toFixed(4)}, {longitude.toFixed(4)}
        </Popup>
      </Marker>
      {areas.map((area) => {
        const icon = L.divIcon({
          className: "",
          html: `<div style="width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:${riskColor(area.risk)};border:2px solid white;color:white;font-size:12px;font-weight:800;box-shadow:0 8px 24px rgba(0,0,0,.35)">${area.risk}</div>`,
          iconSize: [44, 44],
          iconAnchor: [22, 22],
        });
        return (
          <Marker
            key={area.id}
            position={[area.latitude, area.longitude]}
            icon={icon}
            eventHandlers={{ click: () => onSelect(area.id) }}
          >
            <Popup>
              <b>{area.name}</b>
              <br />
              {area.classification} risk
              <br />
              {area.distance_km} km away
              {selectedId === area.id ? <br /> : null}
              {selectedId === area.id ? "Selected for analysis" : null}
            </Popup>
          </Marker>
        );
      })}
    </MapContainer>
  );
}
