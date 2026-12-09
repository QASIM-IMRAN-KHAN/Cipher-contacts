<template>
  <div class="card small">
    <h2>Create account</h2>
    <form @submit.prevent="register">
      <label>Name</label>
      <input v-model="name" required />

      <label>Email</label>
      <input v-model="email" type="email" required />

      <label>Password (at least 8 characters)</label>
      <input v-model="password" type="password" minlength="8" required />

      <button type="submit" :disabled="loading">{{ loading ? "Please wait..." : "Register" }}</button>
    </form>
    <p class="error" v-if="error">{{ error }}</p>
    <p class="success" v-if="done">Account created. <router-link to="/login">Login now</router-link></p>
    <p class="hint">Already have an account? <router-link to="/login">Login</router-link></p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { api } from "../api";

const name = ref("");
const email = ref("");
const password = ref("");
const error = ref("");
const done = ref(false);
const loading = ref(false);

async function register() {
  error.value = "";
  done.value = false;
  loading.value = true;
  const res = await api("/auth/register", "POST", {
    name: name.value,
    email: email.value,
    password: password.value,
  });
  loading.value = false;

  if (res.ok) {
    done.value = true;
    name.value = "";
    email.value = "";
    password.value = "";
  } else {
    error.value = res.message;
  }
}
</script>
