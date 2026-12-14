
"use client";

import { useEffect, useState } from "react";
import Sidebar from "@/components/Sidebar";
import DashboardHeader from "@/components/DashboardHeader";
import StatCard from "@/components/StatCard";
import { getJobs } from "@/lib/api";
import RecentJobs from "@/components/RecentJobs";

const initialStats = [
  {
    title: "Jobs Discovered",
    value: "0",
    description: "Your discovered job opportunities",
    icon: "⌕",
  },
  {
    title: "Applications",
    value: "--",
    description: "Applications you're tracking",
    icon: "▤",
  },
  {
    title: "Saved Jobs",
    value: "--",
    description: "Opportunities saved for later",
    icon: "☆",
  },
  {
    title: "Average Match",
    value: "--",
    description: "Your average job compatibility",
    icon: "◎",
  },
];

export default function Home() {
  const [jobCount, setJobCount] = useState("...");
  
  useEffect(() => {
    async function loadJobCount() {
      try {
        const jobs = await getJobs();
        setJobCount(jobs.length);
      } catch {
        setJobCount("--");
      }
    }

    loadJobCount();
  }, []);

  const stats = initialStats.map((stat) =>
    stat.title === "Jobs Discovered"
      ? { ...stat, value: jobCount }
      : stat
  );

  return (
    <div className="flex min-h-screen flex-col bg-gray-50 lg:flex-row">
      <Sidebar />

      <main className="min-w-0 flex-1">
        <DashboardHeader />

        <div className="mx-auto max-w-7xl space-y-8 p-4 sm:p-6 lg:p-8">
          <section>
            <h3 className="text-xl font-bold text-gray-900">
              Welcome to CareerPilot
            </h3>
            <p className="mt-2 text-sm text-gray-500">
              Your personal workspace for discovering and managing job
              opportunities.
            </p>
          </section>

          <section>
            <div className="mb-4">
              <h3 className="text-base font-semibold text-gray-900">
                Overview
              </h3>
              <p className="mt-1 text-sm text-gray-500">
                Your job search activity at a glance.
              </p>
            </div>

            <div className="grid gap-5 sm:grid-cols-2 xl:grid-cols-4">
              {stats.map((stat) => (
                <StatCard key={stat.title} {...stat} />
              ))}
            </div>
          </section>

          <RecentJobs />

          <footer className="border-t border-gray-200 pt-5 text-center text-xs text-gray-400">
            CareerPilot · Personal AI Job Search Assistant
          </footer>
        </div>
      </main>
    </div>
  );
}
