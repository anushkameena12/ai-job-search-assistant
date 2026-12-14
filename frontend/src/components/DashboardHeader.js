
export default function DashboardHeader() {
  return (
    <header className="flex flex-wrap items-center justify-between gap-4 border-b border-gray-200 bg-white px-4 py-4 sm:px-6 sm:py-5 lg:px-8">
      <div>
        <p className="text-sm text-gray-500">Workspace / Overview</p>
        <h2 className="mt-1 text-2xl font-bold text-gray-900">
          Dashboard
        </h2>
      </div>

      <div className="flex items-center gap-3">
        <div className="hidden text-right sm:block">
          <p className="text-sm font-semibold text-gray-800">
            Candidate Profile
          </p>
          <p className="text-xs text-gray-500">Personal workspace</p>
        </div>

        <div className="flex h-10 w-10 items-center justify-center rounded-full bg-indigo-100 font-semibold text-indigo-700">
          CP
        </div>
      </div>
    </header>
  );
}
