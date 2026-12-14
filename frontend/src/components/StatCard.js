
export default function StatCard({ title, value, description, icon }) {
  return (
    <article className="rounded-xl border border-gray-200 bg-white p-5 shadow-sm">
      <div className="flex items-center justify-between">
        <p className="text-sm font-medium text-gray-500">{title}</p>
        <span className="flex h-10 w-10 items-center justify-center rounded-lg bg-indigo-50 text-xl text-indigo-600">
          {icon}
        </span>
      </div>

      <p className="mt-5 text-3xl font-bold text-gray-900">{value}</p>

      <p className="mt-2 text-xs text-gray-500">{description}</p>
    </article>
  );
}

