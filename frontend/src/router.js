import { createRouter, createWebHistory } from "vue-router";
import { state, loadUser } from "./api";
import LoginView from "./views/LoginView.vue";
import RegisterView from "./views/RegisterView.vue";
import ContactsView from "./views/ContactsView.vue";
import ChangePasswordView from "./views/ChangePasswordView.vue";

const routes = [
  { path: "/", redirect: "/contacts" },
  { path: "/login", component: LoginView },
  { path: "/register", component: RegisterView },
  { path: "/contacts", component: ContactsView, meta: { auth: true } },
  { path: "/change-password", component: ChangePasswordView, meta: { auth: true } },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach(async (to) => {
  if (!state.checked) {
    await loadUser();
  }
  if (to.meta.auth && !state.user) {
    return "/login";
  }
  if ((to.path === "/login" || to.path === "/register") && state.user) {
    return "/contacts";
  }
});

export default router;
