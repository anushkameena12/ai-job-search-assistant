"use client";

import { useEffect, useState } from "react";
import { getJobs } from "@/lib/api";
import StatCard from "@/components/StatCard";
import RecentJobs from "@/components/RecentJobs";

export default function DashboardData() {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [refreshKey, setRefreshKey] = useState(0);

  useEffect(() => {
    const controller = new AbortController();

    async function loadJobs() {
      setLoading(true);
      setError("");

      try {
        const data = await getJobs({ signal: controller.signal });
        setJobs(data);
      } catch (err) {
        if (err.name !== "AbortError") {
          setError(err.message || "Unable to load jobs.");
        }
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      }
    }

    loadJobs();

    return () => controller.abort();
  }, [refreshKey]);

  return (
    <>
      <section className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <StatCard
          title="Total Jobs"
          value={loading ? "..." : error ? "--" : jobs.length}
          description="Opportunities in your database"
          icon="▣"
        />
        <StatCard
          title="Applications"
          value="--"
          description="Application tracking coming next"
          icon="↗"
        />
        <StatCard
          title="Saved Jobs"
          value="--"
          description="Saved opportunities"
          icon="☆"
        />
        <StatCard
          title="Profile Match"
          value="--"
          description="Matching insights coming next"
          icon="◎"
        />
      </section>

      <RecentJobs
        jobs={jobs}
        loading={loading}
        error={error}
        onRetry={() => setRefreshKey((current) => current + 1)}
      />
    </>
  );
}