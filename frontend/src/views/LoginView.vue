<template>
  <div class="card small">
    <h2>Login</h2>
    <form @submit.prevent="login">
      <label>Email</label>
      <input v-model="email" type="email" required />

      <label>Password</label>
      <input v-model="password" type="password" required />

      <button type="submit" :disabled="loading">{{ loading ? "Please wait..." : "Login" }}</button>
    </form>
    <p class="error" v-if="error">{{ error }}</p>
    <p class="hint">No account? <router-link to="/register">Register here</router-link></p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { api, state } from "../api";

const router = useRouter();
const email = ref("");
const password = ref("");
const error = ref("");
const loading = ref(false);

async function login() {
  error.value = "";
  loading.value = true;
  const res = await api("/auth/login", "POST", { email: email.value, password: password.value });
  loading.value = false;

  if (res.ok) {
    state.user = res.data;
    router.push("/contacts");
  } else {
    error.value = res.message;
  }
}
</script>
