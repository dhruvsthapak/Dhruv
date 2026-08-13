import { NavLink, Route, Routes } from "react-router-dom";
import ApplicationTracker from "./pages/ApplicationTracker";
import JobFeed from "./pages/JobFeed";
import Overview from "./pages/Overview";
import ReferralTracker from "./pages/ReferralTracker";

const navItems = [
  { to: "/", label: "Overview", end: true },
  { to: "/jobs", label: "Job Feed" },
  { to: "/applications", label: "Application Tracker" },
  { to: "/referrals", label: "Referral Tracker" },
];

export default function App() {
  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <header className="border-b border-slate-800 px-6 py-4">
        <div className="mx-auto flex max-w-6xl items-center justify-between">
          <div>
            <h1 className="text-lg font-semibold tracking-tight">Pipeline OS</h1>
            <p className="text-xs text-slate-500">Phase 1 · referrals + tracking, not volume</p>
          </div>
          <nav className="flex gap-1">
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                className={({ isActive }) =>
                  `rounded-md px-3 py-1.5 text-sm font-medium transition ${
                    isActive
                      ? "bg-slate-800 text-white"
                      : "text-slate-400 hover:bg-slate-900 hover:text-slate-200"
                  }`
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-6 py-8">
        <Routes>
          <Route path="/" element={<Overview />} />
          <Route path="/jobs" element={<JobFeed />} />
          <Route path="/applications" element={<ApplicationTracker />} />
          <Route path="/referrals" element={<ReferralTracker />} />
        </Routes>
      </main>
    </div>
  );
}
