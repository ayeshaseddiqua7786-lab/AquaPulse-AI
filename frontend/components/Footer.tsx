import React from "react";
import Link from "next/link";
import { Droplets, Info } from "lucide-react";

export function Footer() {
  return (
    <footer className="mt-16 border-t border-cyan-400/15 bg-[#03060f]/90 py-10">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col gap-6 md:flex-row md:items-start md:justify-between">
          <div className="max-w-xl">
            <div className="flex items-center gap-2 text-slate-200">
              <Droplets className="h-4 w-4 text-cyan-400" />
              <span className="font-display text-sm font-semibold">
                AQUAPULSE AI
              </span>
            </div>
            <p className="mt-2 flex items-start gap-2 text-xs leading-relaxed text-slate-400">
              <Info className="mt-0.5 h-3.5 w-3.5 shrink-0 text-cyan-400/80" />
              <span>
                Demonstration Transparency: Neighborhood risks, environmental indicators,
                forecasts, and FutureSim outputs are calculated from clearly labeled simulated
                inputs. They are planning scenarios, not confirmed predictions or live measurements.
              </span>
            </p>
          </div>

          <div className="flex flex-wrap gap-x-6 gap-y-2 text-xs text-slate-400">
            <Link href="/" className="hover:text-cyan-300">
              Overview
            </Link>
            <Link href="/modules" className="hover:text-cyan-300">
              FutureSim
            </Link>
            <Link href="/forecast" className="hover:text-cyan-300">
              Forecasting
            </Link>
            <Link href="/impact" className="hover:text-cyan-300">
              Impact Analytics
            </Link>
            <Link href="/map" className="hover:text-cyan-300">
              Neighborhood Map
            </Link>
            <Link href="/reports" className="hover:text-cyan-300">
              Community Reports
            </Link>
          </div>
        </div>
      </div>
    </footer>
  );
}
