
"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { getJobs } from "@/lib/api";
import JobForm from "@/components/JobForm";
import JobList from "@/components/JobList";

export default function JobsPage() {
  const [jobs, setJobs] = useState([]);
  const [search, setSearch] = useState("");
  const [location, setLocation] = useState("all");
  const [source, setSource] = useState("all");
  const [showForm, setShowForm] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let ignore = false;

    async function fetchJobs() {
      try {
        const data = await getJobs();

        if (!ignore) {
          setJobs(data);
        }
      } catch (err) {
        if (!ignore) {
          setError(err.message || "Unable to load jobs.");
        }
      } finally {
        if (!ignore) {
          setLoading(false);
        }
      }
    }

    fetchJobs();

    return () => {
      ignore = true;
    };
  }, []);

  const locations = useMemo(
    () => [...new Set(jobs.map((job) => job.location).filter(Boolean))],
    [jobs]
  );

  const sources = useMemo(
    () => [...new Set(jobs.map((job) => job.source).filter(Boolean))],
    [jobs]
  );

  const filteredJobs = useMemo(() => {
    const searchTerm = search.trim().toLowerCase();

    return jobs.filter((job) => {
      const matchesSearch =
        !searchTerm ||
        job.title.toLowerCase().includes(searchTerm) ||
        job.company.toLowerCase().includes(searchTerm) ||
        job.description.toLowerCase().includes(searchTerm);

      const matchesLocation =
        location === "all" || job.location === location;

      const matchesSource =
        source === "all" || job.source === source;

      return matchesSearch && matchesLocation && matchesSource;
    });
  }, [jobs, search, location, source]);

  function handleJobCreated(createdJob) {
    setJobs((previous) => [createdJob, ...previous]);
    setShowForm(false);
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="border-b border-gray-200 bg-white px-4 py-5 sm:px-6 lg:px-8">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-4">
          <div>
            <Link href="/" className="text-sm text-indigo-600 hover:underline">
              ← Dashboard
            </Link>
            <h1 className="mt-2 text-2xl font-bold text-gray-900">
              Find Jobs
            </h1>
            <p className="mt-1 text-sm text-gray-500">
              Discover and manage your job opportunities.
            </p>
          </div>

          <button
            type="button"
            onClick={() => setShowForm((previous) => !previous)}
            className="rounded-lg bg-indigo-600 px-4 py-2.5 text-sm font-semibold text-white hover:bg-indigo-700"
          >
            {showForm ? "Close Form" : "+ Add Job"}
          </button>
        </div>
      </header>

      <main className="mx-auto max-w-7xl space-y-6 p-4 sm:p-6 lg:p-8">
        {showForm && (
          <JobForm onJobCreated={handleJobCreated} />
        )}

        <section className="rounded-xl border border-gray-200 bg-white p-5 shadow-sm">
          <div className="mb-4 flex items-center justify-between">
            <h2 className="font-semibold text-gray-900">
              Job Opportunities
            </h2>
            <span className="text-sm text-gray-500">
              {filteredJobs.length} of {jobs.length} jobs
            </span>
          </div>

          <div className="grid gap-3 md:grid-cols-3">
            <input
              type="search"
              value={search}
              onChange={(event) => setSearch(event.target.value)}
              placeholder="Search title, company, description..."
              className="rounded-lg border border-gray-300 px-3 py-2.5 text-sm outline-none focus:border-indigo-500"
            />

            <select
              value={location}
              onChange={(event) => setLocation(event.target.value)}
              className="rounded-lg border border-gray-300 px-3 py-2.5 text-sm outline-none focus:border-indigo-500"
            >
              <option value="all">All locations</option>
              {locations.map((item) => (
                <option key={item} value={item}>{item}</option>
              ))}
            </select>

            <select
              value={source}
              onChange={(event) => setSource(event.target.value)}
              className="rounded-lg border border-gray-300 px-3 py-2.5 text-sm outline-none focus:border-indigo-500"
            >
              <option value="all">All sources</option>
              {sources.map((item) => (
                <option key={item} value={item}>{item}</option>
              ))}
            </select>
          </div>
        </section>

        {loading && (
          <p className="py-10 text-center text-sm text-gray-500">
            Loading jobs...
          </p>
        )}

        {!loading && error && (
          <div role="alert" className="rounded-lg bg-red-50 p-4 text-sm text-red-700">
            {error}
            <button
              onClick={() => window.location.reload()}
              className="ml-3 font-semibold underline"
            >
              Retry
            </button>
          </div>
        )}

        {!loading && !error && (
          <JobList jobs={filteredJobs} />
        )}
      </main>
    </div>
  );
}
