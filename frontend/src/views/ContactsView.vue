<template>
  <div class="card">
    <h2>Add contact</h2>
    <form @submit.prevent="addContact" class="grid">
      <div>
        <label>Name</label>
        <input v-model="form.name" required />
      </div>
      <div>
        <label>Phone</label>
        <input v-model="form.phone" placeholder="0300-1234567" required />
      </div>
      <div>
        <label>Email</label>
        <input v-model="form.email" type="email" />
      </div>
      <div>
        <label>City</label>
        <input v-model="form.city" />
      </div>
      <div class="full">
        <label>Notes</label>
        <textarea v-model="form.notes" rows="2"></textarea>
      </div>
      <div class="full">
        <button type="submit">Add contact</button>
      </div>
    </form>
    <p class="error" v-if="error">{{ error }}</p>
  </div>

  <div class="card">
    <h2>My contacts ({{ contacts.length }})</h2>
    <p v-if="contacts.length === 0" class="hint">No contacts yet.</p>
    <table v-else>
      <thead>
        <tr>
          <th>Name</th>
          <th>Phone</th>
          <th>Email</th>
          <th>City</th>
          <th>Notes</th>
          <th></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="c in contacts" :key="c.id">
          <td>{{ c.name }}</td>
          <td>{{ c.phone }}</td>
          <td>{{ c.email || "-" }}</td>
          <td>{{ c.city || "-" }}</td>
          <td>{{ c.notes || "-" }}</td>
          <td><button class="danger" @click="remove(c.id)">Delete</button></td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { api } from "../api";

const contacts = ref([]);
const error = ref("");
const form = ref({ name: "", phone: "", email: "", city: "", notes: "" });

async function loadContacts() {
  const res = await api("/contacts");
  if (res.ok) {
    contacts.value = res.data;
  }
}

async function addContact() {
  error.value = "";
  const body = { ...form.value };
  if (!body.email) body.email = null;

  const res = await api("/contacts", "POST", body);
  if (res.ok) {
    form.value = { name: "", phone: "", email: "", city: "", notes: "" };
    loadContacts();
  } else if (res.message && res.message.startsWith("phone")) {
    error.value = "Phone should be 7 to 15 digits (you can use +, - and spaces)";
  } else {
    error.value = res.message;
  }
}

async function remove(id) {
  if (!confirm("Delete this contact?")) return;
  await api("/contacts/" + id, "DELETE");
  loadContacts();
}

onMounted(loadContacts);
</script>
