
const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL || "http://127.0.0.1:8000";

async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
    cache: "no-store",
  });

  if (!response.ok) {
    let message = `Request failed (${response.status})`;

    try {
      const errorData = await response.json();
      message = errorData.detail || message;
    } catch {
      // Keep the default error message.
    }

    throw new Error(message);
  }

  return response.json();
}

export function getJobs() {
  return apiRequest("/jobs/");
}

export function getJob(jobId) {
  return apiRequest(`/jobs/${jobId}`);
}

export function createJob(jobData) {
  return apiRequest("/jobs/", {
    method: "POST",
    body: JSON.stringify(jobData),
  });
}
