
import Sidebar from "@/components/Sidebar";
import DashboardHeader from "@/components/DashboardHeader";
import StatCard from "@/components/StatCard";

const stats = [
  {
    title: "Jobs Discovered",
    value: "--",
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

          <section
            id="recent-jobs"
            className="rounded-xl border border-gray-200 bg-white p-6 shadow-sm"
          >
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h3 className="text-base font-semibold text-gray-900">
                  Recent Opportunities
                </h3>
                <p className="mt-1 text-sm text-gray-500">
                  Your recently discovered jobs will appear here.
                </p>
              </div>

              <span className="rounded-full bg-indigo-50 px-3 py-1 text-xs font-medium text-indigo-600">
                Job discovery
              </span>
            </div>

            <div className="flex min-h-52 flex-col items-center justify-center text-center">
              <div className="flex h-14 w-14 items-center justify-center rounded-full bg-gray-100 text-2xl text-gray-500">
                ⌕
              </div>

              <h4 className="mt-4 font-semibold text-gray-800">
                Your opportunities will appear here
              </h4>

              <p className="mt-2 max-w-md text-sm leading-6 text-gray-500">
                Start adding job opportunities to CareerPilot. Your job
                analysis and candidate matching results will be available
                as we connect the dashboard to the backend.
              </p>
            </div>
          </section>

          <footer className="border-t border-gray-200 pt-5 text-center text-xs text-gray-400">
            CareerPilot · Personal AI Job Search Assistant
          </footer>
        </div>
      </main>
    </div>
  );
}
