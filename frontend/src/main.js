import { createApp } from "vue";
import "./style.css";
import { createRouter, createWebHistory } from "vue-router";
import "@mdi/font/css/materialdesignicons.css";

// Vuetify
import "vuetify/styles";
import { createVuetify } from "vuetify";
import * as components from "vuetify/components";
import * as directives from "vuetify/directives";

// Components
import App from "./App.vue";
import Home from "./pages/Home.vue";
import Product from "./pages/product/Product.vue";
import Category from "./pages/category/Category.vue";
import CategoryCreate from "./pages/category/CategoryCreate.vue";
import CategoryEdit from "./pages/category/CategoryEdit.vue";
import ProductCreate from "./pages/product/ProductCreate.vue";
import ProductEdit from "./pages/product/ProductEdit.vue";

const vuetify = createVuetify({
  components,
  directives,
  icons: {
    defaultSet: "mdi",
  },
});

const routes = [
  { path: "/", component: Home },
  { path: "/category", component: Category },
  { path: "/category/create", component: CategoryCreate },
  { path: "/category/:id/edit", component: CategoryEdit },
  { path: "/product", component: Product },
  { path: "/product/create", component: ProductCreate },
  { path: "/product/:id/edit", component: ProductEdit },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

const app = createApp(App);
app.use(router);
app.use(vuetify);
app.mount("#app");
