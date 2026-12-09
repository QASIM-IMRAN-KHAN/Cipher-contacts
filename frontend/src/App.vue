<template>
  <nav class="navbar">
    <span class="brand">CipherContacts</span>
    <div class="links" v-if="state.user">
      <router-link to="/contacts">Contacts</router-link>
      <router-link to="/change-password">Change password</router-link>
      <span class="who">{{ state.user.name }} ({{ state.user.role }})</span>
      <button class="link-btn" @click="logout">Logout</button>
    </div>
    <div class="links" v-else>
      <router-link to="/login">Login</router-link>
      <router-link to="/register">Register</router-link>
    </div>
  </nav>

  <main class="page">
    <router-view />
  </main>
</template>

<script setup>
import { useRouter } from "vue-router";
import { state, api } from "./api";

const router = useRouter();

async function logout() {
  await api("/auth/logout", "POST");
  state.user = null;
  router.push("/login");
}
</script>
