"use client";

import React, { useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Activity, BarChart3, Bot, Droplets, FlaskConical, Leaf, LocateFixed, Menu, Map, Settings, TriangleAlert, Users, X } from "lucide-react";

const links = [
  {href:"/overview",label:"Overview",icon:BarChart3},{href:"/forecast",label:"Forecast",icon:Activity},
  {href:"/map",label:"Map",icon:Map},{href:"/anomalies",label:"Anomalies",icon:TriangleAlert},
  {href:"/nearby",label:"Nearby",icon:LocateFixed},
  {href:"/reports",label:"Reports",icon:Users},{href:"/simulator",label:"FutureSim",icon:FlaskConical},{href:"/assistant",label:"AI Assistant",icon:Bot},
  {href:"/impact",label:"Impact",icon:Leaf},{href:"/settings",label:"Settings",icon:Settings},
];

export function Navbar() {
  const pathname=usePathname();
  const [open,setOpen]=useState(false);
  if (pathname === "/") return (
    <header className="border-b border-white/[0.06]">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-5 py-5 sm:px-8">
        <Link href="/" className="flex items-center gap-2.5"><span className="brand-mark"><Droplets className="h-5 w-5"/></span><span className="font-display text-lg font-bold text-white">AquaPulse <span className="text-cyan-300">AI</span></span></Link>
        <nav className="hidden items-center gap-7 md:flex">{links.slice(0,5).map(l=><Link key={l.href} href={l.href} className="text-sm text-slate-300 hover:text-white">{l.label}</Link>)}</nav>
        <Link href="/overview" className="hidden rounded-lg bg-cyan-300 px-4 py-2 text-sm font-bold text-slate-950 md:block">Open dashboard</Link>
        <button onClick={()=>setOpen(!open)} className="md:hidden" aria-label="Menu">{open?<X/>:<Menu/>}</button>
      </div>
      {open&&<nav className="grid grid-cols-2 gap-2 px-5 pb-5 md:hidden">{links.map(l=><Link key={l.href} href={l.href} onClick={()=>setOpen(false)} className="rounded-lg border border-white/10 px-3 py-2 text-sm">{l.label}</Link>)}</nav>}
    </header>
  );
  return (
    <header className="sticky top-0 z-40 border-b border-white/[0.07] bg-[#08111d]/90 backdrop-blur-xl">
      <div className="mx-auto flex h-16 max-w-[1440px] items-center justify-between px-4 sm:px-6">
        <Link href="/" className="flex items-center gap-2.5"><span className="brand-mark"><Droplets className="h-5 w-5"/></span><span className="hidden font-display font-bold text-white sm:block">AquaPulse <span className="text-cyan-300">AI</span></span></Link>
        <nav className="hidden items-center gap-1 lg:flex">{links.map(l=>{const Icon=l.icon;const active=pathname===l.href;return <Link key={l.href} href={l.href} className={`nav-link ${active?"active":""}`}><Icon className="h-3.5 w-3.5"/>{l.label}</Link>})}</nav>
        <div className="flex items-center gap-2"><span className="demo-pill">Demo data</span><button onClick={()=>setOpen(!open)} className="lg:hidden" aria-label="Menu">{open?<X/>:<Menu/>}</button></div>
      </div>
      {open&&<nav className="grid grid-cols-2 gap-2 border-t border-white/5 px-4 py-3 lg:hidden">{links.map(l=><Link key={l.href} href={l.href} onClick={()=>setOpen(false)} className="rounded-lg border border-white/10 px-3 py-2 text-sm">{l.label}</Link>)}</nav>}
    </header>
  );
}
