
const navigation = [
  { label: "Overview", icon: "◫", href: "/", active: true },
  { label: "Find Jobs", icon: "⌕", href: "/jobs", active: false },
  { label: "My Applications", icon: "▤", active: false },
  { label: "Saved Jobs", icon: "☆", active: false },
  { label: "My Profile", icon: "◎", active: false },
];

export default function Sidebar() {
  return (
    <aside className="flex w-full shrink-0 flex-col bg-[#111827] px-4 py-4 text-white sm:px-5 lg:min-h-screen lg:w-56 lg:px-5 lg:py-7 xl:w-64">
      <div className="mb-5 flex items-center gap-3 px-2 lg:mb-12">
        <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-indigo-500 text-lg font-bold">
          C
        </div>
        <div>
          <h1 className="text-lg font-bold tracking-wide">CareerPilot</h1>
          <p className="text-xs text-gray-400">Your career workspace</p>
        </div>
      </div>

      <p className="mb-3 hidden px-3 text-xs font-semibold uppercase tracking-widest text-gray-500 lg:block">
        Workspace
      </p>

      <nav className="flex gap-2 overflow-x-auto pb-1 lg:flex-col lg:overflow-visible">
        {navigation.map((item) => {
          const className = `flex shrink-0 items-center gap-2 rounded-lg px-3 py-2.5 text-sm transition lg:gap-3 lg:py-3 ${
            item.active
              ? "bg-indigo-500 text-white"
              : "cursor-not-allowed text-gray-400 opacity-70"
          }`;

          return item.active ? (
            <a
              key={item.label}
              href={item.href}
              aria-current="page"
              className={className}
            >
              <span className="text-lg">{item.icon}</span>
              {item.label}
            </a>
          ) : (
            <div
              key={item.label}
              aria-disabled="true"
              className={className}
            >
              <span className="text-lg">{item.icon}</span>
              {item.label}
              <span className="ml-auto hidden text-[10px] text-gray-500 lg:inline">
                Soon
              </span>
            </div>
          );
        })}
      </nav>

      <div className="mt-auto hidden rounded-xl border border-gray-700 bg-gray-800/60 p-4 lg:block">
        <p className="text-sm font-semibold">CareerPilot</p>
        <p className="mt-2 text-xs leading-5 text-gray-400">
          Your personal AI-powered job search assistant.
        </p>
        <p className="mt-4 text-[10px] text-gray-500">
          DEVELOPMENT VERSION
        </p>
      </div>
    </aside>
  );
}
