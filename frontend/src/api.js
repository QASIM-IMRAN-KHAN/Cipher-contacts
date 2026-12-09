import { reactive } from "vue";

export const state = reactive({
  user: null,
  checked: false,
});

export async function api(path, method = "GET", body = null) {
  const options = { method, headers: {} };
  if (body) {
    options.headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(body);
  }

  try {
    const res = await fetch("/api/v1" + path, options);
    const json = await res.json();
    return { ok: res.ok, status: res.status, message: json.message, data: json.data };
  } catch (e) {
    return { ok: false, status: 0, message: "Could not reach the server", data: null };
  }
}

export async function loadUser() {
  const res = await api("/auth/me");
  state.user = res.ok ? res.data : null;
  state.checked = true;
}
