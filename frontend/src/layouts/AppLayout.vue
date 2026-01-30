<template>
  <v-card>
    <v-layout>
      <v-navigation-drawer
        v-model="drawer"
        :rail="rail"
        permanent
        @click="rail = false"
      >
        <v-list>
          <v-list-item
            prepend-avatar="https://randomuser.me/api/portraits/men/85.jpg"
            title="Wahyudi"
          >
            <template v-slot:append>
              <v-btn
                icon="mdi-chevron-left"
                variant="text"
                @click.stop="rail = !rail"
              ></v-btn>
            </template>
          </v-list-item>
        </v-list>

        <v-divider></v-divider>

        <v-list density="compact" nav>
          <v-list-item
            prepend-icon="mdi-view-dashboard"
            title="Home"
            value="home"
            to="/"
          />

          <v-list-item
            prepend-icon="mdi-shape"
            title="Category"
            value="category"
            to="/category"
          />

          <v-list-item
            prepend-icon="mdi-package-variant-closed"
            title="Product"
            value="product"
            to="/product"
          />
        </v-list>
      </v-navigation-drawer>
      <v-main style="min-height: 100dvh">
        <v-card style="margin: 1rem; padding: 1rem">
          <slot></slot>
        </v-card>
      </v-main>
    </v-layout>
  </v-card>
</template>

<script>
export default {
  data() {
    return {
      drawer: true,
      rail: false,
    };
  },
};
</script>
