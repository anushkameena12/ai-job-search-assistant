
"use client";

import { useState } from "react";
import { createJob } from "@/lib/api";

const initialForm = {
  title: "",
  company: "",
  description: "",
  location: "",
  job_url: "",
  source: "manual",
};

export default function JobForm({ onJobCreated }) {
  const [form, setForm] = useState(initialForm);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  function handleChange(event) {
    const { name, value } = event.target;

    setForm((previous) => ({
      ...previous,
      [name]: value,
    }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");
    setSuccess("");

    setLoading(true);

    try {
      const payload = {
        ...form,
        title: form.title.trim(),
        company: form.company.trim(),
        description: form.description.trim(),
        location: form.location.trim() || null,
        job_url: form.job_url.trim() || null,
      };

      const createdJob = await createJob(payload);

      setForm(initialForm);
      setSuccess("Job added successfully.");
      onJobCreated(createdJob);
    } catch (err) {
      setError(err.message || "Unable to create job.");
    } finally {
      setLoading(false);
    }
  }

  const inputClass =
    "w-full rounded-lg border border-gray-300 px-3 py-2.5 text-sm outline-none transition focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100";

  return (
    <form
      onSubmit={handleSubmit}
      className="space-y-4 rounded-xl border border-gray-200 bg-white p-5 shadow-sm sm:p-6"
    >
      <div>
        <h3 className="text-lg font-semibold text-gray-900">
          Add a job opportunity
        </h3>
        <p className="mt-1 text-sm text-gray-500">
          Save a job to your personal CareerPilot workspace.
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2">
        <div>
          <label htmlFor="title" className="mb-1.5 block text-sm font-medium text-gray-700">
            Job title *
          </label>
          <input
            id="title"
            name="title"
            value={form.title}
            onChange={handleChange}
            maxLength={200}
            required
            className={inputClass}
            placeholder="Python Developer Intern"
          />
        </div>

        <div>
          <label htmlFor="company" className="mb-1.5 block text-sm font-medium text-gray-700">
            Company *
          </label>
          <input
            id="company"
            name="company"
            value={form.company}
            onChange={handleChange}
            maxLength={200}
            required
            className={inputClass}
            placeholder="Company name"
          />
        </div>

        <div>
          <label htmlFor="location" className="mb-1.5 block text-sm font-medium text-gray-700">
            Location
          </label>
          <input
            id="location"
            name="location"
            value={form.location}
            onChange={handleChange}
            maxLength={200}
            className={inputClass}
            placeholder="Remote / Bengaluru"
          />
        </div>

        <div>
          <label htmlFor="job_url" className="mb-1.5 block text-sm font-medium text-gray-700">
            Job URL
          </label>
          <input
            id="job_url"
            name="job_url"
            type="url"
            value={form.job_url}
            onChange={handleChange}
            maxLength={2048}
            className={inputClass}
            placeholder="https://..."
          />
        </div>
      </div>

      <div>
        <label htmlFor="description" className="mb-1.5 block text-sm font-medium text-gray-700">
          Job description *
        </label>
        <textarea
          id="description"
          name="description"
          value={form.description}
          onChange={handleChange}
          required
          rows={5}
          className={inputClass}
          placeholder="Paste the job description here..."
        />
      </div>

      {error && (
        <p role="alert" className="rounded-lg bg-red-50 p-3 text-sm text-red-700">
          {error}
        </p>
      )}

      {success && (
        <p role="status" className="rounded-lg bg-green-50 p-3 text-sm text-green-700">
          {success}
        </p>
      )}

      <button
        type="submit"
        disabled={loading}
        className="rounded-lg bg-indigo-600 px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-60"
      >
        {loading ? "Adding job..." : "Add Job"}
      </button>
    </form>
  );
}
