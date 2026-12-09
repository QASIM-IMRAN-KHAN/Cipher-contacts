<template>
  <div class="card small">
    <h2>Change password</h2>
    <form @submit.prevent="change">
      <label>Old password</label>
      <input v-model="oldPassword" type="password" required />

      <label>New password (at least 8 characters)</label>
      <input v-model="newPassword" type="password" minlength="8" required />

      <button type="submit">Save</button>
    </form>
    <p class="error" v-if="error">{{ error }}</p>
    <p class="success" v-if="done">Password changed</p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { api } from "../api";

const oldPassword = ref("");
const newPassword = ref("");
const error = ref("");
const done = ref(false);

async function change() {
  error.value = "";
  done.value = false;
  const res = await api("/auth/change-password", "PUT", {
    old_password: oldPassword.value,
    new_password: newPassword.value,
  });

  if (res.ok) {
    done.value = true;
    oldPassword.value = "";
    newPassword.value = "";
  } else {
    error.value = res.message;
  }
}
</script>
