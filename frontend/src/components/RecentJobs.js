"use client";

import { useEffect, useState } from "react";
import { getJobs } from "@/lib/api";

export default function RecentJobs() {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadJobs() {
      try {
        const data = await getJobs();

        if (!Array.isArray(data)) {
          throw new Error("Unexpected response received from the server.");
        }

        setJobs(data);
      } catch (err) {
        setError(err.message || "Unable to load jobs.");
      } finally {
        setLoading(false);
      }
    }

    loadJobs();
  }, []);

  return (
    <section className="rounded-xl border border-gray-200 bg-white p-5 shadow-sm sm:p-6">
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h3 className="text-lg font-semibold text-gray-900">
            Recent Opportunities
          </h3>
          <p className="mt-1 text-sm text-gray-500">
            Jobs retrieved from your CareerPilot database
          </p>
        </div>

        <span className="rounded-full bg-indigo-50 px-3 py-1 text-sm font-medium text-indigo-700">
          {loading ? "Loading..." : `${jobs.length} jobs`}
        </span>
      </div>

      {loading && (
        <p className="py-8 text-center text-sm text-gray-500">
          Loading your opportunities...
        </p>
      )}

      {!loading && error && (
        <div className="rounded-lg bg-red-50 p-4 text-sm text-red-700">
          {error}
          <p className="mt-1 text-xs">
            Check that the FastAPI backend is running.
          </p>
        </div>
      )}

      {!loading && !error && jobs.length === 0 && (
        <div className="rounded-lg border border-dashed border-gray-300 px-4 py-10 text-center">
          <p className="font-medium text-gray-700">No jobs found yet</p>
          <p className="mt-1 text-sm text-gray-500">
            Add a job to see it appear here.
          </p>
        </div>
      )}

      {!loading && !error && jobs.length > 0 && (
        <div className="divide-y divide-gray-100">
          {jobs.map((job) => (
            <article
              key={job.id}
              className="flex flex-col gap-3 py-4 first:pt-0 last:pb-0 sm:flex-row sm:items-start sm:justify-between"
            >
              <div>
                <h4 className="font-semibold text-gray-900">
                  {job.title}
                </h4>

                <p className="mt-1 text-sm text-gray-600">
                  {job.company}
                </p>

                <div className="mt-2 flex flex-wrap gap-2 text-xs text-gray-500">
                  {job.location && (
                    <span className="rounded-md bg-gray-100 px-2 py-1">
                      {job.location}
                    </span>
                  )}

                  <span className="rounded-md bg-gray-100 px-2 py-1">
                    {job.source}
                  </span>
                </div>
              </div>

              <span className="text-xs text-gray-400">
                Job #{job.id}
              </span>
            </article>
          ))}
        </div>
      )}
    </section>
  );
}