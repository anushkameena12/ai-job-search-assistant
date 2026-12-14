
import Link from "next/link";

export default function JobList({ jobs }) {
  if (jobs.length === 0) {
    return (
      <div className="rounded-xl border border-dashed border-gray-300 bg-white px-5 py-12 text-center">
        <h3 className="font-semibold text-gray-800">
          No matching jobs found
        </h3>
        <p className="mt-2 text-sm text-gray-500">
          Try changing your search or filters.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {jobs.map((job) => (
        <article
          key={job.id}
          className="rounded-xl border border-gray-200 bg-white p-5 shadow-sm transition hover:border-indigo-200"
        >
          <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
            <div className="min-w-0">
              <h3 className="font-semibold text-gray-900">
                {job.title}
              </h3>

              <p className="mt-1 text-sm text-gray-600">
                {job.company}
              </p>

              <div className="mt-3 flex flex-wrap gap-2 text-xs text-gray-500">
                {job.location && (
                  <span className="rounded-md bg-gray-100 px-2.5 py-1">
                    {job.location}
                  </span>
                )}

                <span className="rounded-md bg-gray-100 px-2.5 py-1">
                  {job.source}
                </span>
              </div>

              <p className="mt-3 text-sm leading-6 text-gray-500">
                {job.description.length > 180
                  ? `${job.description.slice(0, 180)}...`
                  : job.description}
              </p>
            </div>

            <Link
              href={`/jobs/${job.id}`}
              className="shrink-0 rounded-lg border border-indigo-200 px-4 py-2 text-center text-sm font-medium text-indigo-700 transition hover:bg-indigo-50"
            >
              View Details
            </Link>
          </div>
        </article>
      ))}
    </div>
  );
}
