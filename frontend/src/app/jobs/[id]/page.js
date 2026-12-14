
"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { getJob } from "@/lib/api";

export default function JobDetailsPage({ params }) {
  const [jobId, setJobId] = useState(null);
  const [job, setJob] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [retryCount, setRetryCount] = useState(0);

  // Resolve asynchronous route parameters
  useEffect(() => {
    let ignore = false;

    async function resolveParams() {
      try {
        const resolved = await params;

        if (!ignore) {
          setJobId(resolved.id);
        }
      } catch {
        if (!ignore) {
          setError("Unable to resolve job ID.");
          setLoading(false);
        }
      }
    }

    resolveParams();

    return () => {
      ignore = true;
    };
  }, [params]);

  // Fetch job details from the backend
  useEffect(() => {
    if (!jobId) return;

    let ignore = false;

    async function fetchJob() {
      setLoading(true);
      setError("");

      try {
        const data = await getJob(jobId);

        if (!ignore) {
          setJob(data);
        }
      } catch (err) {
        if (!ignore) {
          setError(err.message || "Unable to load job details.");
        }
      } finally {
        if (!ignore) {
          setLoading(false);
        }
      }
    }

    fetchJob();

    return () => {
      ignore = true;
    };
  }, [jobId, retryCount]);

  if (loading) {
    return (
      <main className="p-8 text-gray-600">
        Loading job details...
      </main>
    );
  }

  if (error) {
    return (
      <main className="p-8">
        <p className="text-red-600">{error}</p>

        <button
          onClick={() => setRetryCount((count) => count + 1)}
          className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 text-white"
        >
          Retry
        </button>

        <Link href="/jobs" className="ml-4 text-indigo-600">
          Back to jobs
        </Link>
      </main>
    );
  }

  if (!job) {
    return (
      <main className="p-8">
        <p className="text-gray-700">Job not found.</p>

        <Link href="/jobs" className="mt-4 inline-block text-indigo-600">
          Back to jobs
        </Link>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-gray-50 p-4 sm:p-8">
      <div className="mx-auto max-w-4xl">
        <Link
          href="/jobs"
          className="text-sm font-medium text-indigo-600 hover:underline"
        >
          ← Back to jobs
        </Link>

        <section className="mt-6 rounded-xl border border-gray-200 bg-white p-6 shadow-sm sm:p-8">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">
                {job.title}
              </h1>

              <p className="mt-2 text-lg text-gray-600">
                {job.company}
              </p>
            </div>

            <span className="rounded-full bg-indigo-50 px-3 py-1 text-sm text-indigo-700">
              {job.source}
            </span>
          </div>

          <div className="mt-6 grid gap-4 border-y border-gray-100 py-5 sm:grid-cols-2">
            <div>
              <p className="text-sm text-gray-500">Location</p>
              <p className="mt-1 font-medium text-gray-800">
                {job.location || "Not specified"}
              </p>
            </div>

            <div>
              <p className="text-sm text-gray-500">Added</p>
              <p className="mt-1 font-medium text-gray-800">
                {new Date(job.created_at).toLocaleDateString()}
              </p>
            </div>
          </div>

          <div className="mt-6">
            <h2 className="text-lg font-semibold text-gray-900">
              Job Description
            </h2>

            <p className="mt-3 whitespace-pre-wrap leading-7 text-gray-600">
              {job.description}
            </p>
          </div>

          {job.job_url && (
            <a
              href={job.job_url}
              target="_blank"
              rel="noopener noreferrer"
              className="mt-8 inline-block rounded-lg bg-indigo-600 px-5 py-3 font-medium text-white hover:bg-indigo-700"
            >
              View Original Job Posting ↗
            </a>
          )}
        </section>
      </div>
    </main>
  );
}
